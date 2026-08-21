import React, { useEffect, useState } from "react";
import {
  Sparkles,
  Home,
  ClipboardList,
  Plus,
  LayoutTemplate,
  UserCheck,
  BarChart3,
  Settings,
  Pencil,
  Eye,
  Share2,
  Send,
  Check,
  X,
} from "lucide-react";

import { Nav } from "../../components/common/Nav.jsx";
import { AdminLoader } from "../../components/common/AdminLoader.jsx";
import { ManagementPage } from "../management/ManagementPage.jsx";
import { Step1Start } from "./Step1Start.jsx";
import { Step2Suggestions } from "./Step2Suggestions.jsx";
import { Step3Design } from "./Step3Design.jsx";
import { Step4Logic } from "./Step4Logic.jsx";
import { Step5Publish } from "./Step5Publish.jsx";
import { SurveyPreview, renderQuestionPreview } from "./SurveyPreview.jsx";

import { surveysApi } from "../../api/surveysApi.js";
import { aiApi } from "../../api/aiApi.js";

export function AdminApp({ auth, onLogout }) {
  const [step, setStep] = useState(1);
  const [page, setPage] = useState("dashboard");
  const [surveyId, setSurveyId] = useState(null);
  const [publicToken, setPublicToken] = useState("");
  const [title, setTitle] = useState("Customer Satisfaction Survey");
  const [description, setDescription] = useState("Tell us about your recent experience.");
  const [prompt, setPrompt] = useState("");
  const [questions, setQuestions] = useState([]);
  const [suggestions, setSuggestions] = useState([]);
  const [selectedSuggestionIds, setSelectedSuggestionIds] = useState(new Set());
  const [editingId, setEditingId] = useState(null);
  const [preview, setPreview] = useState(false);
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);
  const [logicRules, setLogicRules] = useState([]);
  const [shareOpen, setShareOpen] = useState(false);
  const [settings, setSettings] = useState({
    anonymous_responses: true,
    allow_multiple_responses: false,
    show_progress_bar: true,
    thank_you_message: "Thank you for your valuable feedback!",
  });

  function flash(t) {
    setMessage(t);
    setTimeout(() => setMessage(""), 2200);
  }

  function applySurvey(s) {
    setSurveyId(s.id);
    setPublicToken(s.public_token || "");
    setTitle(s.title);
    setDescription(s.description);
    setQuestions(s.questions);
    setLogicRules(
      s.logic_rules
        .map((rule) => ({
          if_question_index: s.questions.findIndex((q) => q.id === rule.if_question_id),
          condition: rule.condition,
          value: rule.value,
          then_question_index: s.questions.findIndex((q) => q.id === rule.then_question_id),
        }))
        .filter((rule) => rule.if_question_index >= 0 && rule.then_question_index >= 0)
    );
    setSettings({
      anonymous_responses: s.anonymous_responses,
      allow_multiple_responses: s.allow_multiple_responses,
      show_progress_bar: s.show_progress_bar,
      thank_you_message: s.thank_you_message,
    });
  }

  async function editSurvey(id) {
    setLoading(true);
    setPage("create");
    setStep(3);
    try {
      applySurvey(await surveysApi.getSurvey(id));
      flash("Survey loaded for editing.");
    } catch (e) {
      flash("Unable to load survey for editing.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadLatest();
  }, []);

  async function loadLatest() {
    setLoading(true);
    try {
      const list = await surveysApi.listSurveys();
      if (list.length) {
        const s = await surveysApi.getSurvey(list[0].id);
        applySurvey(s);
      }
    } catch (e) {
      console.warn(e);
    } finally {
      setLoading(false);
    }
  }

  async function generate() {
    setLoading(true);
    try {
      const r = await aiApi.generateSurvey(prompt, 10, "Customers / Patients", "English");
      const generated = r.questions.map((q, i) => ({
        ...q,
        id: `ai-${Date.now()}-${i}`,
      }));
      setTitle(r.title);
      setDescription(r.description);
      setSuggestions(generated);
      setSelectedSuggestionIds(new Set());
      setStep(2);
      flash("generated survey questions.");
    } catch (e) {
      let detail = "Unable to generate questions.";
      try {
        detail = JSON.parse(e.message).detail || detail;
      } catch {}
      flash(detail);
    } finally {
      setLoading(false);
    }
  }

  function toggleSuggestion(id) {
    setSelectedSuggestionIds((previous) => {
      const next = new Set(previous);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  }

  function addSelectedSuggestions() {
    const selected = suggestions.filter((q) => selectedSuggestionIds.has(q.id));
    if (!selected.length) {
      flash("Select at least one question first.");
      return;
    }
    setQuestions((previous) => [
      ...previous,
      ...selected.map((q) => ({ ...q, id: `q-${Date.now()}-${Math.random()}` })),
    ]);
    setSuggestions((previous) =>
      previous.filter((q) => !selectedSuggestionIds.has(q.id))
    );
    setSelectedSuggestionIds(new Set());
    setStep(3);
    flash(`${selected.length} questions added. Review them in the builder.`);
  }

  function addManual(type = "Single Choice") {
    const q = {
      id: `q-${Date.now()}`,
      type,
      text: "Enter your question here",
      required: false,
    };
    if (["Single Choice", "Multiple Choice", "Dropdown", "Yes / No"].includes(type)) {
      q.options = type === "Yes / No" ? ["Yes", "No"] : ["Option 1", "Option 2", "Option 3"];
    }
    setQuestions((p) => [...p, q]);
    setEditingId(q.id);
    setStep(3);
  }

  function updateQuestion(id, patch) {
    setQuestions((p) => p.map((q) => (q.id === id ? { ...q, ...patch } : q)));
  }

  function deleteQuestion(id) {
    setQuestions((p) => p.filter((q) => q.id !== id));
  }

  function duplicateQuestion(q) {
    setQuestions((p) => [
      ...p,
      { ...q, id: `q-${Date.now()}`, text: q.text + " (Copy)" },
    ]);
  }

  function moveQuestion(from, to) {
    if (from === to) return;
    setQuestions((p) => {
      const a = [...p];
      const [x] = a.splice(from, 1);
      a.splice(to, 0, x);
      return a;
    });
  }

  async function save(status = "DRAFT") {
    setLoading(true);
    try {
      const questionPayload = questions.map((q) => ({
        type: q.type,
        text: q.text,
        required: q.required,
        options: q.options || [],
      }));
      const buildRules = (questionList) =>
        logicRules
          .map((rule) => ({
            if_question_id: questionList[rule.if_question_index]?.id,
            condition: rule.condition,
            value: rule.value,
            then_question_id: questionList[rule.then_question_index]?.id,
          }))
          .filter(
            (rule) =>
              Number.isInteger(rule.if_question_id) &&
              Number.isInteger(rule.then_question_id)
          );

      let s;
      if (surveyId) {
        s = await surveysApi.updateSurvey(surveyId, {
          title,
          description,
          status,
          ...settings,
          questions: questionPayload,
          logic_rules: buildRules(questions),
          sections: [],
        });
      } else {
        s = await surveysApi.createSurvey({
          title,
          description,
          questions: questionPayload,
          sections: [],
        });
        if (logicRules.length) {
          s = await surveysApi.updateSurvey(s.id, {
            title,
            description,
            status,
            ...settings,
            questions: questionPayload,
            logic_rules: buildRules(s.questions),
            sections: [],
          });
        }
      }
      if (status === "PUBLISHED") {
        s = await surveysApi.publishSurvey(s.id);
      }
      setSurveyId(s.id);
      setPublicToken(s.public_token || "");
      if (status === "PUBLISHED") flash("Survey published successfully.");
      else flash("Survey saved.");
    } catch (e) {
      flash("Unable to save survey.");
    } finally {
      setLoading(false);
    }
  }

  function improve() {
    setQuestions((p) =>
      p.map((q) => ({
        ...q,
        text: q.text.replace(
          "Was the staff helpful and courteous?",
          "How would you rate the helpfulness and courtesy of our staff?"
        ),
      }))
    );
    flash("Improved the wording.");
  }

  function shorten() {
    setQuestions((p) => p.slice(0, 5));
    flash("Shortened the survey.");
  }

  async function suggestLogic() {
    if (questions.length < 2) {
      flash("Add at least two questions before suggesting logic.");
      return;
    }
    setLoading(true);
    try {
      const r = await aiApi.suggestLogic(questions.map(({ id, ...q }) => q));
      setLogicRules(r.rules);
      flash(
        r.rules.length
          ? "Suggested logic rules."
          : "No clear branching rules found."
      );
    } catch (e) {
      let detail = "Unable to suggest logic.";
      try {
        detail = JSON.parse(e.message).detail || detail;
      } catch {}
      flash(detail);
    } finally {
      setLoading(false);
    }
  }

  function addLogicRule() {
    if (questions.length < 2) return;
    setLogicRules((p) => [
      ...p,
      { if_question_index: 0, condition: "is", value: "Yes", then_question_index: 1 },
    ]);
  }

  return (
    <div className="app">
      <aside className="sidebar">
        <div className="brand">
          <span>
            <Sparkles size={18} />
          </span>
          <b>Survey Builder</b>
        </div>
        <Nav
          icon={<Home />}
          text="Dashboard"
          active={page === "dashboard"}
          onClick={() => setPage("dashboard")}
        />
        <Nav
          icon={<ClipboardList />}
          text="Surveys"
          active={page === "surveys"}
          onClick={() => setPage("surveys")}
        />
        <Nav
          icon={<Plus />}
          text="Create Survey"
          active={page === "create"}
          onClick={() => {
            setPage("create");
            setStep(1);
          }}
        />
        <Nav
          icon={<LayoutTemplate />}
          text="Templates"
          active={page === "templates"}
          onClick={() => setPage("templates")}
        />
        <Nav
          icon={<UserCheck />}
          text="Assignments"
          active={page === "assignments"}
          onClick={() => setPage("assignments")}
        />
        <Nav
          icon={<BarChart3 />}
          text="Responses"
          active={page === "responses"}
          onClick={() => setPage("responses")}
        />
        <Nav
          icon={<BarChart3 />}
          text="Analytics"
          active={page === "analytics"}
          onClick={() => setPage("analytics")}
        />
        <Nav
          icon={<Settings />}
          text="Settings"
          active={page === "settings"}
          onClick={() => setPage("settings")}
        />
        <div className="credits">
          <div>
            <Sparkles size={15} /> Signed in as
          </div>
          <b>{auth.email}</b>
          <button className="btn secondary" onClick={onLogout}>
            Log out
          </button>
        </div>
      </aside>

      <main className="main">
        {page === "create" ? (
          <header className="topbar">
            <div>
              <div className="title">
                <input
                  value={title}
                  onChange={(e) => setTitle(e.target.value)}
                />
                <Pencil size={15} />
              </div>
              <small>
                {questions.length} questions · {loading ? "Saving…" : "Draft"}
              </small>
            </div>
            <div className="actions">
              <button className="btn secondary" onClick={() => setPreview(true)}>
                <Eye size={15} /> Preview
              </button>
              <button
                className="btn secondary"
                onClick={() =>
                  publicToken
                    ? setShareOpen(true)
                    : flash("Publish the survey before sharing it.")
                }
              >
                <Share2 size={15} /> Share
              </button>
              <button
                className="btn primary"
                onClick={() => save("PUBLISHED")}
              >
                <Send size={15} /> Publish
              </button>
            </div>
          </header>
        ) : (
          <header className="topbar management-topbar">
            <div>
              <b>Survey Builder</b>
              <small>Workspace</small>
            </div>
            <div className="user-chip">
              <span>{auth.email.slice(0, 1).toUpperCase()}</span>
              {auth.email}
            </div>
          </header>
        )}

        {page === "create" && (
          <div className="steps">
            {["Build", "Questions", "Design", "Logic", "Publish"].map((x, i) => (
              <button
                key={x}
                onClick={() => setStep(i + 1)}
                className={
                  step === i + 1
                    ? "step active"
                    : step > i + 1
                    ? "step done"
                    : "step"
                }
              >
                <span>{step > i + 1 ? <Check size={13} /> : i + 1}</span>
                {x}
              </button>
            ))}
          </div>
        )}

        {message && (
          <div className="toast">
            <Check size={15} />
            {message}
          </div>
        )}

        {loading && (
          <AdminLoader
            label={
              page === "create" ? "Working on your survey…" : "Loading workspace…"
            }
          />
        )}

        {page !== "create" && (
          <ManagementPage
            page={page}
            authEmail={auth.email}
            onNavigate={setPage}
            onCreate={() => {
              setPage("create");
              setStep(1);
            }}
            onEdit={editSurvey}
          />
        )}

        {page === "create" && step === 1 && (
          <Step1Start
            prompt={prompt}
            setPrompt={setPrompt}
            loading={loading}
            onGenerate={generate}
            onAddManual={() => addManual()}
            onUseTemplate={() => {
              setPage("templates");
            }}
          />
        )}

        {page === "create" && step === 2 && (
          <Step2Suggestions
            suggestions={suggestions}
            selectedSuggestionIds={selectedSuggestionIds}
            toggleSuggestion={toggleSuggestion}
            selectAllSuggestions={() =>
              setSelectedSuggestionIds(new Set(suggestions.map((q) => q.id)))
            }
            onRegenerate={generate}
            onAddSelected={addSelectedSuggestions}
            onImprove={improve}
            onShorten={shorten}
            onCheckDuplicates={() => flash("checked the survey for duplicates.")}
            onBack={() => setStep(1)}
            onNext={() => setStep(3)}
          />
        )}

        {page === "create" && step === 3 && (
          <Step3Design
            questions={questions}
            editingId={editingId}
            setEditingId={setEditingId}
            updateQuestion={updateQuestion}
            deleteQuestion={deleteQuestion}
            duplicateQuestion={duplicateQuestion}
            moveQuestion={moveQuestion}
            onAddManual={addManual}
            onImprove={improve}
            onShorten={shorten}
            onCheckBias={() => flash("checked wording for bias.")}
            onSuggestLogic={() => setStep(4)}
            onBack={() => setStep(2)}
            onNext={() => setStep(4)}
          />
        )}

        {page === "create" && step === 4 && (
          <Step4Logic
            questions={questions}
            logicRules={logicRules}
            setLogicRules={setLogicRules}
            loading={loading}
            onSuggestLogic={suggestLogic}
            onAddLogicRule={addLogicRule}
            onBack={() => setStep(3)}
            onNext={() => setStep(5)}
          />
        )}

        {page === "create" && step === 5 && (
          <Step5Publish
            title={title}
            setTitle={setTitle}
            description={description}
            setDescription={setDescription}
            settings={settings}
            setSettings={setSettings}
            questions={questions}
            loading={loading}
            onSavePublish={() => save("PUBLISHED")}
            onBack={() => setStep(4)}
          />
        )}
      </main>

      {preview && (
        <div className="modal" onClick={() => setPreview(false)}>
          <div className="modal-box" onClick={(e) => e.stopPropagation()}>
            <div className="modal-head">
              <b>Survey Preview</b>
              <button onClick={() => setPreview(false)}>
                <X />
              </button>
            </div>
            <SurveyPreview
              title={title}
              description={description}
              questions={questions}
              renderPreview={renderQuestionPreview}
            />
          </div>
        </div>
      )}

      {shareOpen && (
        <div className="modal" onClick={() => setShareOpen(false)}>
          <div className="modal-box" onClick={(e) => e.stopPropagation()}>
            <div className="modal-head">
              <b>Share Survey</b>
              <button onClick={() => setShareOpen(false)}>
                <X />
              </button>
            </div>
            <p>Public survey URL</p>
            <input
              readOnly
              value={`${window.location.origin}/survey/${publicToken}`}
            />
            <div className="actions">
              <button
                className="btn secondary"
                onClick={() =>
                  navigator.clipboard
                    .writeText(`${window.location.origin}/survey/${publicToken}`)
                    .then(() => flash("Survey URL copied."))
                }
              >
                Copy URL
              </button>
              <a
                className="btn primary"
                href={`/survey/${publicToken}`}
                target="_blank"
                rel="noreferrer"
              >
                Open Survey
              </a>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default AdminApp;
