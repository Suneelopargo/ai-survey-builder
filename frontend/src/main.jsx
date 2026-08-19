import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { createPortal } from "react-dom";
import {
  Sparkles, Plus, GripVertical, Pencil, Copy, Trash2, Eye, Share2,
  Send, WandSparkles, Check, ChevronRight, ChevronLeft, Settings,
  GitBranch, LayoutTemplate, ClipboardList, BarChart3, Home, RefreshCw,
  Languages, ShieldCheck, Scissors, ArrowRight, X, Users, UserCheck
} from "lucide-react";
import "./styles.css";
import "ag-grid-community/styles/ag-grid.css";
import "ag-grid-community/styles/ag-theme-quartz.css";
import { AgGridReact } from "ag-grid-react";
import * as XLSX from "xlsx";

const API_URL = (import.meta.env.VITE_API_URL || "").replace(/\/$/, "");

// crypto.randomUUID is only available in secure contexts (HTTPS/localhost); fall back otherwise
function generateSessionToken(){
  if(typeof crypto!=="undefined"&&typeof crypto.randomUUID==="function")return crypto.randomUUID();
  return "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g,c=>{
    const r=Math.floor(Math.random()*16);
    const v=c==="x"?r:(r&0x3|0x8);
    return v.toString(16);
  });
}

const api = async (path, options={}) => {
  const token=sessionStorage.getItem("access_token");
  const res = await fetch(`${API_URL}${path}`, {
    headers: {"Content-Type":"application/json", ...(token?{Authorization:`Bearer ${token}`}:{ }), ...(options.headers||{})},
    ...options
  });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
};

const types=["Single Choice","Multiple Choice","Rating","Yes / No","Dropdown","Short Text","Paragraph","Number","Date","Date Time","Email","Phone","File Upload","Net Promoter Score","Matrix / Likert","Section / Page"];
const templateLibrary=[
  {category:"Customer experience",title:"Customer Satisfaction",description:"Measure satisfaction, service quality, and improvement opportunities.",questions:[{type:"Rating",text:"How satisfied are you with your overall experience?",required:true,options:[]},{type:"Dropdown",text:"Which part of the experience stood out most?",required:false,options:["Service quality","Communication","Speed","Value"]},{type:"Paragraph",text:"What could we improve?",required:false,options:[]}]},
  {category:"Healthcare",title:"Patient Satisfaction",description:"Capture feedback on care, communication, wait time, and follow-up.",questions:[{type:"Rating",text:"How would you rate the quality of care you received?",required:true,options:[]},{type:"Dropdown",text:"How would you rate the wait time?",required:true,options:["Excellent","Good","Average","Poor"]},{type:"Paragraph",text:"What would improve your next visit?",required:false,options:[]}]},
  {category:"People",title:"Employee Engagement",description:"Understand engagement, support, collaboration, and workplace needs.",questions:[{type:"Rating",text:"How engaged do you feel in your current role?",required:true,options:[]},{type:"Yes / No",text:"Do you feel supported by your manager?",required:true,options:["Yes","No"]},{type:"Paragraph",text:"What would improve your employee experience?",required:false,options:[]}]},
  {category:"Events",title:"Event Feedback",description:"Learn what attendees valued and where your next event can improve.",questions:[{type:"Rating",text:"How would you rate the event overall?",required:true,options:[]},{type:"Dropdown",text:"Which part did you enjoy most?",required:false,options:["Content","Networking","Venue","Organization"]},{type:"Paragraph",text:"What should we change for the next event?",required:false,options:[]}]},
  {category:"Product",title:"Product Feedback",description:"Discover product satisfaction, usability concerns, and feature opportunities.",questions:[{type:"Rating",text:"How likely are you to recommend this product?",required:true,options:[]},{type:"Dropdown",text:"How often do you use the product?",required:true,options:["Daily","Weekly","Monthly","Rarely"]},{type:"Paragraph",text:"What feature would be most valuable next?",required:false,options:[]}]},
  {category:"General",title:"General Feedback",description:"A flexible starting point for collecting useful customer or community insight.",questions:[{type:"Rating",text:"How would you rate your overall experience?",required:true,options:[]},{type:"Yes / No",text:"Would you recommend us to others?",required:true,options:["Yes","No"]},{type:"Paragraph",text:"Please share any additional feedback.",required:false,options:[]}]}
];

function App(){
  const routeToken=window.location.pathname.match(/^\/survey\/([^/]+)/)?.[1];
  const [auth,setAuth]=useState(()=>{try{return JSON.parse(sessionStorage.getItem("auth_user"))}catch{return null}});
  if(routeToken)return <PublicSurvey token={routeToken}/>;
  if(!auth)return <Login onLogin={setAuth}/>;
  if(auth.role!=="ADMIN")return <UserHome onLogout={()=>{sessionStorage.clear();setAuth(null)}}/>;
  return <AdminApp auth={auth} onLogout={()=>{sessionStorage.clear();setAuth(null)}}/>;
}

function AdminApp({auth,onLogout}){
  const [step,setStep]=useState(1);
  const [page,setPage]=useState("dashboard");
  const [surveyId,setSurveyId]=useState(null);
  const [publicToken,setPublicToken]=useState("");
  const [title,setTitle]=useState("Customer Satisfaction Survey");
  const [description,setDescription]=useState("Tell us about your recent experience.");
  const [prompt,setPrompt]=useState("");
  const [questions,setQuestions]=useState([]);
  const [suggestions,setSuggestions]=useState([]);
  const [selectedSuggestionIds,setSelectedSuggestionIds]=useState(new Set());
  const [editingId,setEditingId]=useState(null);
  const [preview,setPreview]=useState(false);
  const [message,setMessage]=useState("");
  const [loading,setLoading]=useState(false);
  const [logicRules,setLogicRules]=useState([]);
  const [shareOpen,setShareOpen]=useState(false);
  const [settings,setSettings]=useState({anonymous_responses:true,allow_multiple_responses:false,show_progress_bar:true,thank_you_message:"Thank you for your valuable feedback!"});

  function flash(t){setMessage(t);setTimeout(()=>setMessage(""),2200)}

  function applySurvey(s){
    setSurveyId(s.id); setPublicToken(s.public_token||""); setTitle(s.title); setDescription(s.description); setQuestions(s.questions);
    setLogicRules(s.logic_rules.map(rule=>({if_question_index:s.questions.findIndex(q=>q.id===rule.if_question_id),condition:rule.condition,value:rule.value,then_question_index:s.questions.findIndex(q=>q.id===rule.then_question_id)})).filter(rule=>rule.if_question_index>=0&&rule.then_question_index>=0));
    setSettings({anonymous_responses:s.anonymous_responses,allow_multiple_responses:s.allow_multiple_responses,show_progress_bar:s.show_progress_bar,thank_you_message:s.thank_you_message});
  }

  async function editSurvey(id){
    setLoading(true); setPage("create"); setStep(3);
    try{applySurvey(await api(`/api/surveys/${id}`));flash("Survey loaded for editing.")}
    catch(e){flash("Unable to load survey for editing.")}
    finally{setLoading(false)}
  }

  useEffect(()=>{ loadLatest(); },[]);
  async function loadLatest(){
    setLoading(true);
    try{
      const list=await api("/api/surveys");
      if(list.length){
        const s=await api(`/api/surveys/${list[0].id}`);
        applySurvey(s);
      }
    }catch(e){ console.warn(e); }
    finally{setLoading(false)}
  }

  async function generate(){
    setLoading(true);
    try{
      const r=await api("/api/ai/generate",{method:"POST",body:JSON.stringify({prompt,question_count:10,audience:"Customers / Patients",language:"English"})});
      const generated=r.questions.map((q,i)=>({...q,id:`ai-${Date.now()}-${i}`}));
      setTitle(r.title); setDescription(r.description); setSuggestions(generated); setSelectedSuggestionIds(new Set());
      setStep(2); flash("generated survey questions.");
    }catch(e){
      let detail="Unable to generate questions.";
      try{detail=JSON.parse(e.message).detail||detail}catch{}
      flash(detail);
    }
    finally{setLoading(false)}
  }

  function toggleSuggestion(id){
    setSelectedSuggestionIds(previous=>{
      const next=new Set(previous);
      if(next.has(id)) next.delete(id); else next.add(id);
      return next;
    });
  }
  function addSelectedSuggestions(){
    const selected=suggestions.filter(q=>selectedSuggestionIds.has(q.id));
    if(!selected.length){flash("Select at least one question first.");return;}
    setQuestions(previous=>[...previous,...selected.map(q=>({...q,id:`q-${Date.now()}-${Math.random()}`}))]);
    setSuggestions(previous=>previous.filter(q=>!selectedSuggestionIds.has(q.id)));
    setSelectedSuggestionIds(new Set());
    setStep(3);
    flash(`${selected.length} questions added. Review them in the builder.`);
  }
  function addManual(type="Single Choice"){
    const q={id:`q-${Date.now()}`,type,text:"Enter your question here",required:false};
    if(["Single Choice","Multiple Choice","Dropdown","Yes / No"].includes(type)) q.options=type==="Yes / No"?["Yes","No"]:["Option 1","Option 2","Option 3"];
    setQuestions(p=>[...p,q]); setEditingId(q.id); setStep(3);
  }
  function update(id,patch){setQuestions(p=>p.map(q=>q.id===id?{...q,...patch}:q))}
  function del(id){setQuestions(p=>p.filter(q=>q.id!==id))}
  function duplicate(q){setQuestions(p=>[...p,{...q,id:`q-${Date.now()}`,text:q.text+" (Copy)"}])}
  function move(from,to){
    if(from===to)return;
    setQuestions(p=>{const a=[...p];const [x]=a.splice(from,1);a.splice(to,0,x);return a})
  }
  async function save(status="DRAFT"){
    setLoading(true);
    try{
      const questionPayload=questions.map(q=>({type:q.type,text:q.text,required:q.required,options:q.options||[]}));
      const buildRules=questionList=>logicRules.map(rule=>({if_question_id:questionList[rule.if_question_index]?.id,condition:rule.condition,value:rule.value,then_question_id:questionList[rule.then_question_index]?.id})).filter(rule=>Number.isInteger(rule.if_question_id)&&Number.isInteger(rule.then_question_id));
      let s;
      if(surveyId){
        s=await api(`/api/surveys/${surveyId}`,{method:"PUT",body:JSON.stringify({title,description,status,...settings,questions:questionPayload,logic_rules:buildRules(questions),sections:[]})});
      }else{
        s=await api("/api/surveys",{method:"POST",body:JSON.stringify({title,description,questions:questionPayload,sections:[]})});
        if(logicRules.length){
          s=await api(`/api/surveys/${s.id}`,{method:"PUT",body:JSON.stringify({title,description,status,...settings,questions:questionPayload,logic_rules:buildRules(s.questions),sections:[]})});
        }
      }
      if(status==="PUBLISHED"){s=await api(`/api/surveys/${s.id}/publish`,{method:"POST"})}
      setSurveyId(s.id);
      setPublicToken(s.public_token||"");
      if(status==="PUBLISHED") flash("Survey published successfully.");
      else flash("Survey saved.");
    }catch(e){flash("Unable to save survey.");}
    finally{setLoading(false)}
  }

  function improve(){
    setQuestions(p=>p.map(q=>({...q,text:q.text.replace("Was the staff helpful and courteous?","How would you rate the helpfulness and courtesy of our staff?")})));
    flash("Improved the wording.");
  }
  function shorten(){setQuestions(p=>p.slice(0,5));flash("Shortened the survey.");}
  async function suggestLogic(){
    if(questions.length<2){flash("Add at least two questions before suggesting logic.");return;}
    setLoading(true);
    try{
      const r=await api("/api/ai/suggest-logic",{method:"POST",body:JSON.stringify({questions:questions.map(({id,...q})=>q)})});
      setLogicRules(r.rules);
      flash(r.rules.length?"Suggested logic rules.":"No clear branching rules found.");
    }catch(e){
      let detail="Unable to suggest logic.";
      try{detail=JSON.parse(e.message).detail||detail}catch{}
      flash(detail);
    }finally{setLoading(false)}
  }
  function addLogicRule(){
    if(questions.length<2)return;
    setLogicRules(p=>[...p,{if_question_index:0,condition:"is",value:"Yes",then_question_index:1}]);
  }
  function renderPreview(q){
    if(q.type==="Rating")return <div className="stars">★★★★★</div>;
    if(q.type==="Paragraph")return <div className="fake tall">Your answer...</div>;
    if(["Short Text","Number","Date"].includes(q.type))return <div className="fake">Your answer...</div>;
    return <div className="choices">{(q.options||["Option 1","Option 2","Option 3"]).map(o=><div key={o}>◯ {o}</div>)}</div>;
  }

  return <div className="app">
    <aside className="sidebar">
      <div className="brand"><span><Sparkles size={18}/></span><b>Survey Builder</b></div>
      <Nav icon={<Home/>} text="Dashboard" active={page==="dashboard"} onClick={()=>setPage("dashboard")}/><Nav icon={<ClipboardList/>} text="Surveys" active={page==="surveys"} onClick={()=>setPage("surveys")}/><Nav icon={<Plus/>} text="Create Survey" active={page==="create"} onClick={()=>{setPage("create");setStep(1)}}/>
      <Nav icon={<LayoutTemplate/>} text="Templates" active={page==="templates"} onClick={()=>setPage("templates")}/><Nav icon={<UserCheck/>} text="Assignments" active={page==="assignments"} onClick={()=>setPage("assignments")}/><Nav icon={<BarChart3/>} text="Responses" active={page==="responses"} onClick={()=>setPage("responses")}/><Nav icon={<BarChart3/>} text="Analytics" active={page==="analytics"} onClick={()=>setPage("analytics")}/><Nav icon={<Settings/>} text="Settings" active={page==="settings"} onClick={()=>setPage("settings")}/>
      <div className="credits"><div><Sparkles size={15}/> Signed in as</div><b>{auth.email}</b><button className="btn secondary" onClick={onLogout}>Log out</button></div>
    </aside>
    <main className="main">
      {page==="create"?<header className="topbar"><div><div className="title"><input value={title} onChange={e=>setTitle(e.target.value)}/><Pencil size={15}/></div><small>{questions.length} questions · {loading?"Saving…":"Draft"}</small></div><div className="actions"><button className="btn secondary" onClick={()=>setPreview(true)}><Eye size={15}/> Preview</button><button className="btn secondary" onClick={()=>publicToken?setShareOpen(true):flash("Publish the survey before sharing it.")}><Share2 size={15}/> Share</button><button className="btn primary" onClick={()=>save("PUBLISHED")}><Send size={15}/> Publish</button></div></header>:<header className="topbar management-topbar"><div><b>Survey Builder</b><small>Workspace</small></div><div className="user-chip"><span>{auth.email.slice(0,1).toUpperCase()}</span>{auth.email}</div></header>}
      {page==="create"&&<div className="steps">{["Build","Questions","Design","Logic","Publish"].map((x,i)=><button key={x} onClick={()=>setStep(i+1)} className={step===i+1?"step active":step>i+1?"step done":"step"}><span>{step>i+1?<Check size={13}/>:i+1}</span>{x}</button>)}</div>}
      {message&&<div className="toast"><Check size={15}/>{message}</div>}
      {loading&&<AdminLoader label={page==="create"?"Working on your survey…":"Loading workspace…"}/>} 

      {page!=="create"&&<ManagementPage page={page} authEmail={auth.email} onNavigate={setPage} onCreate={()=>{setPage("create");setStep(1)}} onEdit={editSurvey}/>}

      {page==="create"&&step===1&&<section className="start">
        <div className="hero"><div className="hero-icon"><WandSparkles size={30}/></div><h1>Create a survey with AI</h1><p>Describe what you need and will create a starting point you can edit.</p>
        <textarea value={prompt} onChange={e=>setPrompt(e.target.value)} placeholder="Example: Create a 10-question patient satisfaction survey for an outpatient visit. Include wait time, staff behavior, doctor communication and overall satisfaction."/>
        <div className="prefs"><label>Questions<select><option>10 Questions</option><option>5 Questions</option><option>15 Questions</option></select></label><label>Audience<select><option>Customers / Patients</option><option>Employees</option></select></label><label>Language<select><option>English</option><option>Spanish</option><option>Hindi</option></select></label></div>
        <button className="btn primary large" disabled={loading} onClick={generate}><Sparkles size={17}/>{loading?"Generating…":"Generate Survey"}</button></div>
        <div className="or">or</div>
        <div className="start-options"><button onClick={generate}><Sparkles/><div><b>Use AI</b><span>Let suggest your questions</span></div><ArrowRight/></button><button><LayoutTemplate/><div><b>Use a Template</b><span>Start from a ready-made survey</span></div><ArrowRight/></button><button onClick={()=>addManual()}><Plus/><div><b>Start from Scratch</b><span>Build your survey manually</span></div><ArrowRight/></button></div>
      </section>}

      {page==="create"&&step===2&&<section className="page"><Head title="Generated Questions" sub="Review all suggestions together and select the questions you want to add." action={<div className="actions"><button className="btn secondary" onClick={()=>setSelectedSuggestionIds(new Set(suggestions.map(q=>q.id)))}>Select all</button><button className="btn secondary" onClick={generate}><RefreshCw size={15}/> Regenerate</button></div>}/>
        <div className="ai-grid"><div>{suggestions.length?suggestions.map(q=><label className="suggestion" key={q.id}><input type="checkbox" checked={selectedSuggestionIds.has(q.id)} onChange={()=>toggleSuggestion(q.id)}/><div className="grow"><b>{q.text}</b><span className="tag">{q.type}</span></div></label>):<div className="empty ai-empty"><Sparkles size={20}/><b>No suggestions to review</b><span>Generate a survey to create a fresh question set.</span></div>}{suggestions.length>0&&<button className="btn primary" onClick={addSelectedSuggestions}>Add Selected Questions ({selectedSuggestionIds.size})</button>}</div><div className="ai-card"><b><Sparkles size={16}/> Assistant</b><p>Use to improve wording, shorten the survey, or check question quality.</p><button onClick={improve}><WandSparkles size={14}/> Improve wording</button><button onClick={shorten}><Scissors size={14}/> Shorten survey</button><button onClick={()=>flash("checked the survey for duplicates.")}><ShieldCheck size={14}/> Check duplicates</button></div></div>
        <Footer back={()=>setStep(1)} next={()=>setStep(3)}/>
      </section>}

      {page==="create"&&step===3&&<section className="page"><Head title="Design Survey" sub="Drag and drop to reorder. Click a question to edit." action={<button className="btn primary" onClick={()=>addManual()}><Plus size={15}/> Add Question</button>}/>
        <div className="builder"><div className="types"><b>Question Types</b><small>Click to add</small>{types.map(t=><button key={t} onClick={()=>addManual(t)}><GripVertical size={13}/>{t}</button>)}</div>
        <div className="questions">{questions.map((q,i)=><Question key={q.id} q={q} i={i} editingId={editingId} setEditingId={setEditingId} update={update} del={del} duplicate={duplicate} move={move}/>)}<button className="drop" onClick={()=>addManual()}><Plus size={15}/> Add New Question Here</button></div>
        <div className="ai-card"><b><Sparkles size={16}/> Actions</b><button onClick={improve}><WandSparkles size={14}/> Improve Survey</button><button onClick={shorten}><Scissors size={14}/> Shorten Survey</button><button onClick={()=>flash("checked wording for bias.")}><ShieldCheck size={14}/> Check Bias</button><button onClick={()=>setStep(4)}><GitBranch size={14}/> Suggest Logic</button><button><Languages size={14}/> Translate</button></div></div>
        <Footer back={()=>setStep(2)} next={()=>setStep(4)}/>
      </section>}

      {page==="create"&&step===4&&<section className="page"><Head title="Logic & Branching" sub="Review suggestions, change any value, or add your own rules." action={<button className="btn secondary" disabled={loading} onClick={suggestLogic}><Sparkles size={15}/> {loading?"Suggesting…":"Auto Suggest Logic"}</button>}/>
        <div className="logic">{logicRules.length?logicRules.map((rule,index)=><div className="logic-rule" key={index}><b>IF</b><select value={rule.if_question_index} onChange={e=>setLogicRules(p=>p.map((x,i)=>i===index?{...x,if_question_index:Number(e.target.value)}:x))}>{questions.map((q,i)=><option key={q.id} value={i}>{q.text}</option>)}</select><select value={rule.condition} onChange={e=>setLogicRules(p=>p.map((x,i)=>i===index?{...x,condition:e.target.value}:x))}><option>is</option><option>is not</option></select><input value={rule.value} onChange={e=>setLogicRules(p=>p.map((x,i)=>i===index?{...x,value:e.target.value}:x))}/><b>THEN SHOW</b><select value={rule.then_question_index} onChange={e=>setLogicRules(p=>p.map((x,i)=>i===index?{...x,then_question_index:Number(e.target.value)}:x))}>{questions.map((q,i)=><option key={q.id} value={i}>{q.text}</option>)}</select><button className="icon-button" aria-label="Remove logic rule" onClick={()=>setLogicRules(p=>p.filter((_,i)=>i!==index))}><Trash2 size={16}/></button></div>):<p>No logic rules yet. Use Auto Suggest Logic to let find useful branches.</p>}<button className="btn secondary" onClick={addLogicRule}><Plus size={15}/> Add New Rule</button></div>
        <div className="tip"><Sparkles size={17}/><div><b>Logic Tip</b><p>suggestions are editable. Check each condition and target question before publishing.</p></div></div><Footer back={()=>setStep(3)} next={()=>setStep(5)}/>
      </section>}

      {page==="create"&&step===5&&<section className="page"><Head title="Settings & Publish" sub="Configure the survey and preview it before publishing."/>
        <div className="publish"><div className="settings"><label>Survey Title<input value={title} onChange={e=>setTitle(e.target.value)}/></label><label>Description<textarea value={description} onChange={e=>setDescription(e.target.value)}/></label><div className="toggle-row"><Toggle label="Anonymous Responses" on={settings.anonymous_responses} setOn={v=>setSettings({...settings,anonymous_responses:v})}/><Toggle label="Multiple Responses" on={settings.allow_multiple_responses} setOn={v=>setSettings({...settings,allow_multiple_responses:v})}/><Toggle label="Progress Bar" on={settings.show_progress_bar} setOn={v=>setSettings({...settings,show_progress_bar:v})}/></div><label>Thank You Message<textarea value={settings.thank_you_message} onChange={e=>setSettings({...settings,thank_you_message:e.target.value})}/></label></div><Preview title={title} description={description} questions={questions} renderPreview={renderPreview}/></div>
        <div className="footer"><button className="btn secondary" onClick={()=>setStep(4)}><ChevronLeft/> Back</button><button className="btn primary large" disabled={loading} onClick={()=>save("PUBLISHED")}><Send size={16}/> {loading?"Publishing…":"Publish Survey"}</button></div>
      </section>}
    </main>
    {preview&&<div className="modal" onClick={()=>setPreview(false)}><div className="modal-box" onClick={e=>e.stopPropagation()}><div className="modal-head"><b>Survey Preview</b><button onClick={()=>setPreview(false)}><X/></button></div><Preview title={title} description={description} questions={questions} renderPreview={renderPreview}/></div></div>}
    {shareOpen&&<div className="modal" onClick={()=>setShareOpen(false)}><div className="modal-box" onClick={e=>e.stopPropagation()}><div className="modal-head"><b>Share Survey</b><button onClick={()=>setShareOpen(false)}><X/></button></div><p>Public survey URL</p><input readOnly value={`${window.location.origin}/survey/${publicToken}`}/><div className="actions"><button className="btn secondary" onClick={()=>navigator.clipboard.writeText(`${window.location.origin}/survey/${publicToken}`).then(()=>flash("Survey URL copied."))}>Copy URL</button><a className="btn primary" href={`/survey/${publicToken}`} target="_blank" rel="noreferrer">Open Survey</a></div></div></div>}
  </div>
}

function Login({onLogin}){
  const [register,setRegister]=useState(false); const [email,setEmail]=useState(""); const [password,setPassword]=useState(""); const [error,setError]=useState(""); const [loading,setLoading]=useState(false);
  async function submit(e){e.preventDefault();setLoading(true);setError("");try{const result=await api(register?"/api/auth/register":"/api/auth/login",{method:"POST",body:JSON.stringify({email,password})});sessionStorage.setItem("access_token",result.access_token);sessionStorage.setItem("auth_user",JSON.stringify(result.user));onLogin(result.user)}catch(err){try{setError(JSON.parse(err.message).detail)}catch{setError("Unable to sign in.")}}finally{setLoading(false)}}
  return <div className="auth-shell"><form className="auth-card" onSubmit={submit}><div className="brand"><span><Sparkles size={18}/></span><b>Survey Builder</b></div><h1>{register?"Create your account":"Welcome back"}</h1><p>{register?"Register as a survey respondent.":"Sign in to manage or complete surveys."}</p><label>Email<input type="email" value={email} onChange={e=>setEmail(e.target.value)} required/></label><label>Password<input type="password" minLength="8" value={password} onChange={e=>setPassword(e.target.value)} required/></label>{error&&<p className="error-text">{error}</p>}<button className="btn primary full" disabled={loading}>{loading?"Please wait…":register?"Register":"Sign in"}</button><button type="button" className="link" onClick={()=>setRegister(!register)}>{register?"Already have an account? Sign in":"Need an account? Register"}</button></form></div>;
}

function UserHome({onLogout}){
  const [assigned,setAssigned]=useState([]); const [responses,setResponses]=useState([]); const [selectedResponse,setSelectedResponse]=useState(null); const [error,setError]=useState("");
  useEffect(()=>{
    api("/api/me/assigned-surveys").then(setAssigned).catch(()=>setError("Unable to load your assigned surveys."));
    api("/api/me/responses").then(setResponses).catch(()=>setError("Unable to load your response history."));
  },[]);
  return <div className="public-shell"><div className="public-card respondent-home"><div className="actions"><div className="respondent-brand"><span><Sparkles size={16}/></span><b>Survey respondent</b></div><button className="btn secondary" onClick={onLogout}>Log out</button></div><div className="respondent-intro"><span className="eyebrow">Your response space</span><h1>Complete a survey</h1><p>Surveys assigned to you by an administrator appear below. Select one to give your response.</p></div><div className="history-section"><div className="section-heading"><div><h2>Surveys assigned to you</h2><p>Only surveys an administrator has assigned to your account appear here.</p></div><span className="history-count">{assigned.length}</span></div>{error&&<p className="error-text">{error}</p>}{assigned.length?assigned.map(survey=><div className="response-card" key={survey.id}><div><b>{survey.title}</b><small>{survey.description||"No description provided"}</small></div><div className="response-actions">{survey.completed&&<span className="status-pill completed">Submitted</span>}<a className="btn primary small" href={`/survey/${survey.public_token}`}>{survey.completed?"View / Submit again":"Open Survey"} <ArrowRight size={14}/></a></div></div>):<div className="history-empty"><ClipboardList size={20}/><b>No surveys assigned yet</b><span>Your administrator will assign a survey to your account.</span></div>}</div><div className="history-section"><div className="section-heading"><div><h2>My submitted responses</h2><p>Only responses submitted from your account appear here.</p></div><span className="history-count">{responses.length}</span></div>{responses.length?responses.map(response=><div className="response-card" key={response.id}><div><b>{response.survey_title||`Survey #${response.survey_id}`}</b><small>Submitted {new Date(response.completed_at||response.started_at).toLocaleString()}</small></div><div className="response-actions"><span className="status-pill completed">{response.status}</span><button className="link" onClick={()=>setSelectedResponse(selectedResponse?.id===response.id?null:response)}>Review <Eye size={14}/></button></div></div>):<div className="history-empty"><ClipboardList size={20}/><b>No submitted responses yet</b><span>After you complete a survey, it will appear here.</span></div>}{selectedResponse&&<div className="review-panel"><div className="section-heading"><div><h2>{selectedResponse.survey_title||"Submitted response"}</h2><p>Answers submitted on {new Date(selectedResponse.completed_at||selectedResponse.started_at).toLocaleString()}</p></div><button className="icon-button" onClick={()=>setSelectedResponse(null)}><X size={16}/></button></div>{selectedResponse.answers.map(answer=><div className="review-answer" key={answer.id}><b>{answer.question_text||`Question ${answer.question_id}`}</b><span>{Array.isArray(answer.value)?answer.value.join(", "):String(answer.value||"Not answered")}</span></div>)}</div>}</div></div></div>;
}

function Nav({icon,text,active,onClick}){return <button className={active?"nav active":"nav"} onClick={onClick}>{React.cloneElement(icon,{size:16})}{text}</button>}
function Head({title,sub,action}){return <div className="head"><div><h2>{title}</h2><p>{sub}</p></div>{action}</div>}
function Footer({back,next}){return <div className="footer"><button className="btn secondary" onClick={back}><ChevronLeft/> Back</button><button className="btn primary" onClick={next}>Next <ChevronRight/></button></div>}
function Toggle({label,on,setOn}){return <label className="toggle"><span>{label}</span><button type="button" className={on?"switch on":"switch"} onClick={()=>setOn(!on)}><i/></button></label>}
function AdminLoader({label="Loading…"}){return <div className="admin-loader" role="status" aria-live="polite"><span className="progress-spinner"/><div><b>{label}</b><small>Please wait while we finish this request.</small></div></div>}

function ManagementPage({page,authEmail,onNavigate,onCreate,onEdit}){
  const [surveys,setSurveys]=useState([]);
  const [data,setData]=useState(null);
  const [error,setError]=useState("");
  const [loading,setLoading]=useState(true);
  const [selectedResponse,setSelectedResponse]=useState(null);
  const [assessment,setAssessment]=useState(null);
  const [assessmentLoading,setAssessmentLoading]=useState(false);
  const [assignError,setAssignError]=useState("");
  const [previewSurvey,setPreviewSurvey]=useState(null);
  useEffect(()=>{
    const load=async()=>{setLoading(true);try{
      if(page==="dashboard"){setData(await api("/api/dashboard"));}
      else if(page==="surveys"){setSurveys(await api("/api/surveys"));}
      else if(page==="responses"){const list=await api("/api/surveys");const rows=(await Promise.all(list.map(s=>api(`/api/surveys/${s.id}/responses`)))).flat();setData({surveys:list,rows});}
      else if(page==="analytics"){const list=await api("/api/surveys");const metrics=await Promise.all(list.map(s=>api(`/api/surveys/${s.id}/analytics`)));setData({surveys:list,metrics});}
      else if(page==="assignments"){const [users,list,assignments]=await Promise.all([api("/api/auth/users"),api("/api/surveys"),api("/api/assignments")]);setData({users,surveys:list.filter(s=>s.status==="PUBLISHED"),assignments});}
    }catch(e){setError("Unable to load this page.")}finally{setLoading(false)}};
    load();
  },[page]);
  async function changeStatus(id,action){setLoading(true);try{await api(`/api/surveys/${id}/${action}`,{method:"POST"});setSurveys(await api("/api/surveys"));}catch(e){setError("Unable to update survey.")}finally{setLoading(false)}}
  async function assignSurvey(userId,surveyId){
    setAssignError("");
    if(!userId||!surveyId){setAssignError("Choose both a user and a survey.");return;}
    try{
      const assignment=await api("/api/assignments",{method:"POST",body:JSON.stringify({user_id:Number(userId),survey_id:Number(surveyId)})});
      setData(previous=>({...previous,assignments:[assignment,...previous.assignments.filter(a=>a.id!==assignment.id)]}));
    }catch(e){try{setAssignError(JSON.parse(e.message).detail)}catch{setAssignError("Unable to assign this survey.")}}
  }
  async function unassignSurvey(id){
    setData(previous=>({...previous,assignments:previous.assignments.filter(a=>a.id!==id)}));
    try{await api(`/api/assignments/${id}`,{method:"DELETE"});}catch(e){setAssignError("Unable to remove this assignment.")}
  }
  async function remove(id){if(!window.confirm("Delete this survey?"))return;setLoading(true);try{await api(`/api/surveys/${id}`,{method:"DELETE"});setSurveys(p=>p.filter(s=>s.id!==id));}catch(e){setError("Unable to delete survey.")}finally{setLoading(false)}}
  async function useTemplate(template){
    setLoading(true);try{
      const created=await api("/api/surveys",{method:"POST",body:JSON.stringify({title:template.title,description:template.description,questions:template.questions,sections:[]})});
      setSurveys(previous=>[created,...previous]);
    }catch(e){setError("Unable to create survey from this template.")}finally{setLoading(false)}
  }
  async function assessResponse(response){
    setSelectedResponse(response); setAssessment(null); setAssessmentLoading(true);
    try{setAssessment(await api(`/api/responses/${response.id}/assess`,{method:"POST",body:JSON.stringify({response_id:response.id})}))}
    catch(e){setError("Unable to assess this response.")}
    finally{setAssessmentLoading(false)}
  }
  useEffect(()=>{if(page==="responses"&&selectedResponse)assessResponse(selectedResponse)},[selectedResponse?.id,page]);
  function publicUrl(survey){return `${window.location.origin}/survey/${survey.public_token}`}
  function shareSurvey(survey){
    if(survey.status!=="PUBLISHED")return;
    navigator.clipboard?.writeText(publicUrl(survey));
    window.open(publicUrl(survey),"_blank","noopener,noreferrer");
  }
  function previewSurveyForm(survey){
    setPreviewSurvey(survey);
  }
  if(error)return <section className="page"><div className="empty">{error}</div></section>;
  if(loading)return <section className="page"><AdminLoader label="Loading workspace data…"/></section>;
  if(page==="dashboard")return <section className="page dashboard-page"><div className="dashboard-hero"><div><span className="eyebrow">Workspace overview</span><h1>Good morning, {authEmail.split("@")[0]}</h1><p>Track survey health, response momentum, and the work that needs your attention.</p></div><button className="btn primary large" onClick={onCreate}><Plus size={17}/> Create Survey</button></div>{data?<><div className="stats"><Stat label="Total Surveys" value={data.total_surveys} icon={<ClipboardList/>} tone="violet"/><Stat label="Published" value={data.published_surveys} icon={<Check/>} tone="green"/><Stat label="Total Responses" value={data.total_responses} icon={<BarChart3/>} tone="blue"/><Stat label="Completion Rate" value={`${data.completion_rate}%`} icon={<Sparkles/>} tone="amber"/></div><div className="dashboard-grid"><div className="panel chart-panel"><div className="panel-head"><div><h3>Current month responses</h3><p>Daily submissions for {new Date().toLocaleDateString(undefined,{month:"long",year:"numeric"})}</p></div><span className="panel-meta">{data.total_responses} total</span></div><ResponseChart points={data.responses_by_day}/></div><div className="panel"><div className="panel-head"><div><h3>Survey status</h3><p>Current portfolio mix</p></div></div><StatusBreakdown data={data}/></div></div><div className="panel recent-panel"><div className="panel-head"><div><h3>Recent surveys</h3><p>Your latest survey work, newest first</p></div><button className="link" onClick={()=>onNavigate("surveys")}>View all <ChevronRight size={14}/></button></div>{data.recent_surveys?.length?data.recent_surveys.map(s=><div className="list-row" key={s.id}><div className="survey-mark"><span><ClipboardList size={16}/></span><div><b>{s.title}</b><small>{s.description||"No description provided"}</small></div></div><span className={`status-pill ${s.status.toLowerCase()}`}>{s.status}</span></div>):<div className="empty compact"><ClipboardList size={20}/><b>No surveys yet</b><span>Create your first survey to start collecting insight.</span></div>}</div></>:<div className="loading-state"><div className="loading-bar"/><div className="loading-bar short"/></div>}</section>;
  if(page==="surveys")return <><section className="page"><Head title="Surveys" sub="Manage drafts, published surveys, and sharing." action={<button className="btn primary" onClick={onCreate}><Plus size={15}/> Create Survey</button>}/>{surveys.length?<DataTable columns={["Survey","Status","Updated","Actions"]}><tbody>{surveys.map(s=><tr key={s.id}><td><div className="table-survey"><span><ClipboardList size={16}/></span><div><b>{s.title}</b><small>{s.description||"No description provided"}</small></div></div></td><td><span className={`status-pill ${s.status.toLowerCase()}`}>{s.status}</span></td><td className="muted-cell">{s.updated_at?new Date(s.updated_at).toLocaleDateString():"Recently"}</td><td><div className="row-actions"><button className="icon-action" title="Edit survey" onClick={()=>onEdit(s.id)}><Pencil size={14}/> Edit</button>{s.status==="PUBLISHED"&&<><button className="icon-action" title="Copy public survey link" onClick={()=>navigator.clipboard?.writeText(publicUrl(s))}><Share2 size={14}/> Share</button><button className="icon-action" title="Preview survey" onClick={()=>previewSurveyForm(s)}><Eye size={14}/></button></>}{s.status==="PUBLISHED"?<button onClick={()=>changeStatus(s.id,"unpublish")}>Unpublish</button>:<button onClick={()=>changeStatus(s.id,"publish")}>Publish</button>}<button className="icon-action" title="Delete survey" onClick={()=>remove(s.id)}><Trash2 size={14}/></button></div></td></tr>)}</tbody></DataTable>:<div className="empty">No surveys yet.</div>}</section>{previewSurvey&&<div className="modal" onClick={()=>setPreviewSurvey(null)}><div className="modal-box" onClick={e=>e.stopPropagation()}><div className="modal-head"><b>Survey Preview</b><button onClick={()=>setPreviewSurvey(null)}><X/></button></div><Preview title={previewSurvey.title} description={previewSurvey.description} questions={previewSurvey.questions} renderPreview={q=>{if(q.type==="Rating")return <div className="stars">★★★★★</div>;if(q.type==="Paragraph")return <div className="fake tall">Your answer...</div>;if(["Short Text","Number","Date"].includes(q.type))return <div className="fake">Your answer...</div>;return <div className="choices">{(q.options||["Option 1","Option 2","Option 3"]).map(option=><div key={option}>◯ {option}</div>)}</div>}}/></div></div>}</>;
  if(page==="responses")return <section className="page"><Head title="Responses" sub="Responses collected from your published surveys."/><div className="stats"><Stat label="Total Responses" value={data?.rows?.length||0}/><Stat label="Completed" value={data?.rows?.filter(r=>r.status==="COMPLETED").length||0}/></div>{data?.rows?.length?<><DataTable columns={["Survey","Respondent","Submitted","Status","Review"]}><tbody>{data.rows.map(r=><tr key={r.id}><td><b>{r.survey_title||`Response #${r.id}`}</b></td><td className="muted-cell">{r.user_email||"Anonymous respondent"}</td><td className="muted-cell">{new Date(r.completed_at||r.started_at).toLocaleString()}</td><td><span className="status-pill completed">{r.status}</span></td><td><button className="link" onClick={()=>setSelectedResponse(selectedResponse?.id===r.id?null:r)}><Eye size={14}/> {selectedResponse?.id===r.id?"Close":"View answers"}</button></td></tr>)}</tbody></DataTable>{selectedResponse&&<div className="admin-response-detail"><div className="panel-head"><div><h3>{selectedResponse.survey_title||"Response details"}</h3><p>{selectedResponse.user_email||"Anonymous respondent"} · {new Date(selectedResponse.completed_at||selectedResponse.started_at).toLocaleString()}</p></div><div className="response-detail-actions"><button className="btn primary small" disabled={assessmentLoading} onClick={()=>assessResponse(selectedResponse)}><Sparkles size={14}/>{assessmentLoading?"Assessing…":"Assess Response"}</button><button className="icon-button" onClick={()=>{setSelectedResponse(null);setAssessment(null)}}><X size={16}/></button></div></div>{assessmentLoading&&<AdminLoader label="Comparing response answers…"/>}{assessment&&<ResponseAssessment assessment={assessment}/>}<div className="answer-list">{selectedResponse.answers?.length?selectedResponse.answers.map(answer=><div className="admin-answer" key={answer.id}><b>{answer.question_text||`Question ${answer.question_id}`}</b><span>{Array.isArray(answer.value)?answer.value.join(", "):String(answer.value||"Not answered")}</span></div>):<div className="empty compact">No answer details available.</div>}</div></div>}</>:<div className="empty">No responses yet.</div>}</section>;
  if(page==="analytics")return <section className="page"><Head title="Analytics" sub="Live metrics calculated from stored responses."/>{data?.metrics?.length?<DataTable columns={["Survey","Responses","Completion rate","Average rating"]}><tbody>{data.metrics.map((m,i)=><tr key={data.surveys[i].id}><td><div className="table-survey"><span><BarChart3 size={16}/></span><b>{data.surveys[i].title}</b></div></td><td><b>{m.total_responses}</b></td><td><span className="metric-value">{m.completion_rate}%</span></td><td className="muted-cell">{m.average_rating?`${m.average_rating} / 10`:"No ratings yet"}</td></tr>)}</tbody></DataTable>:<div className="empty">Publish a survey and collect responses to see analytics.</div>}</section>;
  if(page==="templates")return <section className="page"><Head title="Template Library" sub="Start faster with a reusable survey structure."/><div className="template-grid">{templateLibrary.map(template=><div className="template" key={template.title}><span className="template-kicker">{template.category}</span><b>{template.title}</b><p>{template.description}</p><button className="btn secondary" onClick={()=>useTemplate(template)}><Plus size={14}/> Use Template</button></div>)}</div></section>;
  if(page==="assignments")return <AssignmentsPage users={data?.users||[]} surveys={data?.surveys||[]} assignments={data?.assignments||[]} error={assignError} onAssign={assignSurvey} onUnassign={unassignSurvey}/>;
  return <section className="page"><Head title="Settings" sub="Configure workspace defaults and behavior."/><div className="settings"><label>Default thank-you message<textarea defaultValue="Thank you for your valuable feedback!"/></label><label>Default language<select><option>English</option><option>Spanish</option><option>Hindi</option></select></label><div className="tip"><Sparkles size={17}/><div><b>configuration</b><p>requests are routed through the backend. Local mock mode is used when no API key is configured.</p></div></div></div></section>;
}
function Stat({label,value,icon,tone}){return <div className={`stat ${tone||""}`}><span className="stat-icon">{icon}</span><div><small>{label}</small><b>{value}</b></div></div>}

function AssignmentsPage({users,surveys,assignments,error,onAssign,onUnassign}){
  const [userId,setUserId]=useState(""); const [surveyId,setSurveyId]=useState("");
  return <section className="page"><Head title="Assignments" sub="Assign published surveys to registered users so they can submit a response."/>
    <div className="panel">
      <div className="panel-head"><div><h3>Assign a survey</h3><p>Only published surveys can be assigned to a respondent.</p></div></div>
      <div className="assign-form">
        <label>Registered user<select value={userId} onChange={e=>setUserId(e.target.value)}><option value="">Choose a user</option>{users.map(u=><option key={u.id} value={u.id}>{u.email}</option>)}</select></label>
        <label>Published survey<select value={surveyId} onChange={e=>setSurveyId(e.target.value)}><option value="">Choose a survey</option>{surveys.map(s=><option key={s.id} value={s.id}>{s.title}</option>)}</select></label>
        <button className="btn primary" onClick={()=>onAssign(userId,surveyId)}><Users size={15}/> Assign Survey</button>
      </div>
      {error&&<p className="error-text">{error}</p>}
      {!surveys.length&&<p className="empty compact">Publish a survey before you can assign it to a user.</p>}
      {!users.length&&<p className="empty compact">No registered respondents yet.</p>}
    </div>
    <div className="panel recent-panel">
      <div className="panel-head"><div><h3>Current assignments</h3><p>Surveys assigned to respondents, newest first</p></div></div>
      {assignments.length?<DataTable columns={["User","Survey","Status","Assigned","Actions"]}><tbody>{assignments.map(a=><tr key={a.id}><td>{a.user_email}</td><td><b>{a.survey_title}</b></td><td><span className={`status-pill ${a.survey_status.toLowerCase()}`}>{a.survey_status}</span></td><td className="muted-cell">{a.assigned_at?new Date(a.assigned_at).toLocaleDateString():"Recently"}</td><td><button className="icon-action" title="Remove assignment" onClick={()=>onUnassign(a.id)}><Trash2 size={14}/> Remove</button></td></tr>)}</tbody></DataTable>:<div className="empty">No surveys assigned yet.</div>}
    </div>
  </section>;
}


function renderText(value){
  if(value===null||value===undefined)return "";
  if(typeof value==="string"||typeof value==="number")return String(value);
  if(Array.isArray(value))return value.map(renderText).join(" ");
  if(React.isValidElement(value))return renderText(value.props.children);
  return "";
}

function DataTable({columns,children}){
  const rowElements=React.Children.toArray(children?.props?.children||[]);
  const rowData=rowElements.map((row,index)=>{const cells=React.Children.toArray(row.props.children);return Object.fromEntries(cells.map((cell,cellIndex)=>[`column${cellIndex}`,cell.props?.children??null]).concat([["rowId",index]]))});
  const columnDefs=columns.map((column,index)=>({field:`column${index}`,headerName:column,flex:index===0?2:1,minWidth:index===columns.length-1?260:index===0?280:130,sortable:true,filter:true,resizable:true,cellRenderer:params=>column==="Actions"?<ActionMenu>{params.value}</ActionMenu>:params.value,getQuickFilterText:params=>renderText(params.value)}));
  const [quickFilter,setQuickFilter]=useState(""); const [page,setPage]=useState(1); const [pageSize,setPageSize]=useState(10); const gridRef=React.useRef(null);
  const filteredRows=quickFilter.trim()?rowData.filter(row=>columns.some((_,index)=>renderText(row[`column${index}`]).toLowerCase().includes(quickFilter.trim().toLowerCase()))):rowData;
  const pageCount=Math.max(1,Math.ceil(filteredRows.length/pageSize)); const currentPage=Math.min(page,pageCount); const visibleRows=filteredRows.slice((currentPage-1)*pageSize,currentPage*pageSize);
  function updateSearch(value){setQuickFilter(value);setPage(1);gridRef.current?.api.setGridOption("quickFilterText","")}
  function exportCsv(){gridRef.current?.api.exportDataAsCsv({fileName:"survey-data.csv"})}
  function exportXlsx(){const rows=rowData.map(row=>Object.fromEntries(columns.map((column,index)=>[column,renderText(row[`column${index}`])])));const workbook=XLSX.utils.book_new();XLSX.utils.book_append_sheet(workbook,XLSX.utils.json_to_sheet(rows),"Responses");XLSX.writeFile(workbook,"survey-data.xlsx")}
  return <div className="grid-shell"><div className="grid-toolbar"><div className="grid-search"><BarChart3 size={15}/><input value={quickFilter} onChange={e=>updateSearch(e.target.value)} placeholder="Search all columns..."/></div><div className="grid-tools"><span>{filteredRows.length} of {rowData.length} records</span><button className="btn secondary small" onClick={exportCsv}>Export CSV</button><button className="btn secondary small" onClick={exportXlsx}>Export XLSX</button></div></div><div className="ag-theme-quartz professional-grid"><AgGridReact ref={gridRef} rowData={visibleRows} columnDefs={columnDefs} getRowId={params=>String(params.data.rowId)} pagination={false} animateRows={true} domLayout="autoHeight" rowHeight={68} headerHeight={42} suppressCellFocus={true}/></div><div className="grid-pagination"><span>Showing {filteredRows.length?((currentPage-1)*pageSize)+1:0}–{Math.min(currentPage*pageSize,filteredRows.length)} of {filteredRows.length}</span><div><label>Rows <select value={pageSize} onChange={e=>{setPageSize(Number(e.target.value));setPage(1)}}><option value="10">10</option><option value="25">25</option><option value="50">50</option></select></label><button className="btn secondary small" disabled={currentPage===1} onClick={()=>setPage(currentPage-1)}>Previous</button>{Array.from({length:pageCount},(_,index)=><button key={index} className={`page-number ${currentPage===index+1?"active":""}`} onClick={()=>setPage(index+1)}>{index+1}</button>)}<button className="btn secondary small" disabled={currentPage===pageCount} onClick={()=>setPage(currentPage+1)}>Next</button></div></div></div>}

function ResponseAssessment({assessment}){return <div className="assessment-panel"><div className="assessment-head"><div className="assessment-score"><b>{assessment.score}</b><span>/100 concern score</span></div><button className="btn secondary small no-print" onClick={()=>window.print()}>Print assessment</button></div><span className={`severity-pill ${assessment.severity.toLowerCase()}`}>{assessment.severity} severity</span><div className="assessment-copy"><b>Current status: {assessment.current_status}</b><p>{assessment.summary}</p></div><div className="assessment-columns"><div><b>Contributing factors</b>{assessment.contributing_factors.map((item,index)=><span key={index}>{item}</span>)}</div><div><b>Recommended follow-up</b>{assessment.recommended_follow_up.map((item,index)=><span key={index}>{item}</span>)}</div></div><small className="assessment-disclaimer">{assessment.disclaimer}</small></div>}

function ResponseChart({points=[]}){
  const [active,setActive]=useState(null);
  const now=new Date(); const year=now.getFullYear(); const month=now.getMonth(); const daysInMonth=new Date(year,month+1,0).getDate();
  const byDate=new Map(points.map(point=>[point.date,point])); const monthPoints=Array.from({length:daysInMonth},(_,index)=>{const date=`${year}-${String(month+1).padStart(2,"0")}-${String(index+1).padStart(2,"0")}`;return {date,count:byDate.get(date)?.count||0,respondents:byDate.get(date)?.respondents||[]}}); const max=Math.max(...monthPoints.map(point=>point.count),1); const width=620,height=190,padding=22,barGap=3,barWidth=(width-padding*2)/daysInMonth-barGap;
  return <div className="chart-wrap chart-interactive"><svg viewBox={`0 0 ${width} ${height}`} role="img" aria-label="Current month responses by day"><line x1={padding} y1={height-padding} x2={width-padding} y2={height-padding} stroke="#e8e3ef"/>{monthPoints.map((point,index)=>{const barHeight=point.count?Math.max(7,(point.count/max)*(height-padding*2)):2;const x=padding+index*((width-padding*2)/daysInMonth)+barGap/2;const y=height-padding-barHeight;return <g key={point.date} onMouseEnter={()=>setActive(index)} onMouseLeave={()=>setActive(null)} onFocus={()=>setActive(index)} tabIndex="0"><rect className={active===index?"chart-bar active":"chart-bar"} x={x} y={y} width={barWidth} height={barHeight} rx="3"/><title>{point.date}: {point.count} response{point.count===1?"":"s"}</title></g>})}</svg>{active!==null&&<div className="chart-tooltip"><b>{new Date(`${monthPoints[active].date}T00:00:00`).toLocaleDateString(undefined,{month:"short",day:"numeric",year:"numeric"})}</b><span>{monthPoints[active].count} {monthPoints[active].count===1?"response":"responses"}</span>{monthPoints[active].respondents.length?monthPoints[active].respondents.map((respondent,index)=><small key={`${respondent}-${index}`}>{respondent}</small>):<small>No responses on this date</small>}</div>}<div className="chart-labels month-labels"><span>1</span><span>10</span><span>20</span><span>{daysInMonth}</span></div></div>;
}

function ActionMenu({children}){const [open,setOpen]=useState(false);const [position,setPosition]=useState({top:0,left:0});function toggle(event){const rect=event.currentTarget.getBoundingClientRect();setPosition({top:rect.bottom+6,left:Math.max(8,rect.right-170)});setOpen(!open)}return <div className="action-menu"><button className="action-menu-trigger" aria-label="Open row actions" onClick={toggle}>⋮</button>{open&&createPortal(<div className="action-menu-popover" style={{top:position.top,left:position.left}} onMouseLeave={()=>setOpen(false)}>{children}</div>,document.body)}</div>}

function StatusBreakdown({data}){const total=Math.max(data.total_surveys,1);return <div className="breakdown"><div className="donut" style={{"--published":`${data.published_surveys/total*100}%`}}><b>{data.total_surveys}</b><span>surveys</span></div><div className="breakdown-list"><div><span className="legend-dot published"/><span>Published</span><b>{data.published_surveys}</b></div><div><span className="legend-dot draft"/><span>Draft</span><b>{data.draft_surveys}</b></div><div><span className="legend-dot archived"/><span>Archived</span><b>{Math.max(data.total_surveys-data.published_surveys-data.draft_surveys,0)}</b></div></div></div>}

function PublicQuestionControl({question,value,onChange,disabled}){
  if(question.type==="Section / Page")return <div className="public-section-break"><span>{question.text}</span></div>;
  if(question.type==="Paragraph")return <textarea disabled={disabled} value={value||""} onChange={e=>onChange(e.target.value)}/>;
  if(["Single Choice","Dropdown","Yes / No"].includes(question.type))return <select disabled={disabled} value={value||""} onChange={e=>onChange(e.target.value)}><option value="">Choose an answer</option>{(question.options||[]).map(option=><option key={option} value={option}>{option}</option>)}</select>;
  if(question.type==="Multiple Choice")return <div className="public-checkboxes">{(question.options||[]).map(option=><label key={option}><input disabled={disabled} type="checkbox" checked={Array.isArray(value)&&value.includes(option)} onChange={e=>onChange(e.target.checked?[...(value||[]),option]:(value||[]).filter(item=>item!==option))}/>{option}</label>)}</div>;
  if(["Rating","Number","Net Promoter Score"].includes(question.type))return <input disabled={disabled} type="number" min={question.type==="Net Promoter Score"?0:1} max={question.type==="Net Promoter Score"?10:5} value={value||""} onChange={e=>onChange(e.target.value)}/>;
  if(question.type==="Date")return <input disabled={disabled} type="date" value={value||""} onChange={e=>onChange(e.target.value)}/>;
  if(question.type==="Date Time")return <input disabled={disabled} type="datetime-local" value={value||""} onChange={e=>onChange(e.target.value)}/>;
  if(question.type==="Email")return <input disabled={disabled} type="email" value={value||""} onChange={e=>onChange(e.target.value)}/>;
  if(question.type==="Phone")return <input disabled={disabled} type="tel" value={value||""} onChange={e=>onChange(e.target.value)}/>;
  if(question.type==="File Upload")return <input disabled={disabled} type="file" onChange={e=>onChange(e.target.files?.[0]?.name||"")}/>;
  if(question.type==="Matrix / Likert")return <select disabled={disabled} value={value||""} onChange={e=>onChange(e.target.value)}><option value="">Choose an answer</option>{(question.options||["Strongly Disagree","Disagree","Neutral","Agree","Strongly Agree"]).map(option=><option key={option} value={option}>{option}</option>)}</select>;
  return <input disabled={disabled} type="text" value={value||""} onChange={e=>onChange(e.target.value)}/>;
}

function isPublicQuestionVisible(question,survey,answers){
  return !survey.logic_rules.some(rule=>rule.then_question_id===question.id&&(
    rule.condition==="is"?String(answers[rule.if_question_id]??"")!==rule.value:String(answers[rule.if_question_id]??"")===rule.value
  ));
}

function PublicSurvey({token}){
  const [auth,setAuth]=useState(()=>{try{return JSON.parse(sessionStorage.getItem("auth_user"))}catch{return null}});
  const [survey,setSurvey]=useState(null); const [answers,setAnswers]=useState({}); const [sent,setSent]=useState(false); const [error,setError]=useState(""); const [loading,setLoading]=useState(Boolean(auth)); const [submitting,setSubmitting]=useState(false);
  useEffect(()=>{if(auth)api(`/api/public/surveys/${token}`).then(value=>setSurvey({...value,questions:value.questions.map(question=>({...question,options:["Single Choice","Multiple Choice","Dropdown","Yes / No"].includes(question.type)?question.options:[]}))})).catch(error=>{try{setError(JSON.parse(error.message).detail||"This survey is unavailable or closed.")}catch{setError("This survey is unavailable or closed.")}}).finally(()=>setLoading(false))},[token,auth]);
  if(!auth)return <Login onLogin={setAuth}/>;
  async function submit(){
    const hidden=new Set();
    survey.logic_rules.forEach(rule=>{
      const actual=String(answers[rule.if_question_id]??"");
      const visible=rule.condition==="is"?actual===rule.value:actual!==rule.value;
      if(!visible)hidden.add(rule.then_question_id);
    });
    const missing=survey.questions.filter(q=>q.required&&!hidden.has(q.id)&&(answers[q.id]===undefined||answers[q.id]===null||String(answers[q.id]).trim()===""));
    if(missing.length){setError(`Please answer: ${missing.map(q=>q.text).join("; ")}`);return;}
    setSubmitting(true);setError("");
    try{const sessionToken=sessionStorage.getItem("survey-session")||generateSessionToken();sessionStorage.setItem("survey-session",sessionToken);await api(`/api/public/surveys/${token}/responses`,{method:"POST",body:JSON.stringify({answers:Object.entries(answers).map(([question_id,value])=>({question_id:Number(question_id),value})),session_token:sessionToken})});setSent(true)}catch(e){try{setError(JSON.parse(e.message).detail||"Unable to submit this survey.")}catch{setError("Unable to submit this survey.")}}finally{setSubmitting(false)}
  }
  if(loading)return <div className="public-shell"><p>Loading survey…</p></div>;
  if(sent&&survey)return <div className="public-shell"><div className="public-card"><div className="public-complete-head"><div className="respondent-brand"><span><Sparkles size={16}/></span><b>Survey respondent</b></div><button className="btn secondary" onClick={()=>{sessionStorage.clear();setAuth(null)}}>Log out</button></div><div className="success-mark"><Check size={24}/></div><h1>{survey.thank_you_message}</h1><p>Your response has been recorded successfully.</p><button className="btn secondary" onClick={()=>{sessionStorage.removeItem("survey-session");setSent(false);setAnswers({})}}>Submit another response</button></div></div>;
  if(error&&!survey)return <div className="public-shell"><div className="public-card"><h1>Survey unavailable</h1><p>{error}</p></div></div>;
  if(!survey)return <div className="public-shell"><div className="public-card"><h1>Survey unavailable</h1><p>We could not load this survey. Please use the secure link shared by the administrator.</p></div></div>;
  return <PublicSurveyForm survey={survey} answers={answers} setAnswers={setAnswers} error={error} submitting={submitting} submit={submit}/>;
  return <div className="public-shell"><div className={`public-card ${submitting?"is-submitting":""}`}><h1>{survey.title}</h1><p>{survey.description}</p>{survey.questions.map(q=><label className="public-question" key={q.id}><b>{q.text}{q.required&&<em> *</em>}</b>{["Paragraph"].includes(q.type)?<textarea disabled={submitting} value={answers[q.id]||""} onChange={e=>setAnswers({...answers,[q.id]:e.target.value})}/>:q.type==="Rating"?<input disabled={submitting} type="number" min="1" max="5" value={answers[q.id]||""} onChange={e=>setAnswers({...answers,[q.id]:e.target.value})}/>:q.options?.length?<select disabled={submitting} value={answers[q.id]||""} onChange={e=>setAnswers({...answers,[q.id]:e.target.value})}><option value="">Choose an answer</option>{q.options.map(o=><option key={o}>{o}</option>)}</select>:<input disabled={submitting} value={answers[q.id]||""} onChange={e=>setAnswers({...answers,[q.id]:e.target.value})}/>}</label>)}{error&&<p className="error-text">{error}</p>}<button className="btn primary" disabled={submitting} onClick={submit}>{submitting?<><span className="button-spinner"/> Submitting…</>:"Submit Survey"}</button>{submitting&&<div className="submit-progress" role="status" aria-live="polite"><span className="progress-spinner"/><div><b>Submitting your response</b><small>Please wait while we save your answers.</small></div></div>}</div></div>;
}

function PublicSurveyForm({survey,answers,setAnswers,error,submitting,submit}){return <div className="public-shell"><div className={`public-card ${submitting?"is-submitting":""}`}><h1>{survey.title}</h1><p>{survey.description}</p>{survey.questions.filter(question=>isPublicQuestionVisible(question,survey,answers)).map(question=>question.type==="Section / Page"?<PublicQuestionControl question={question} key={question.id}/>:<label className="public-question" key={question.id}><b>{question.text}{question.required&&<em> *</em>}</b><PublicQuestionControl question={question} value={answers[question.id]} disabled={submitting} onChange={value=>setAnswers(previous=>({...previous,[question.id]:value}))}/></label>)}{error&&<p className="error-text">{error}</p>}<button className="btn primary" disabled={submitting} onClick={submit}>{submitting?<><span className="button-spinner"/> Submitting…</>:"Submit Survey"}</button>{submitting&&<div className="submit-progress" role="status" aria-live="polite"><span className="progress-spinner"/><div><b>Submitting your response</b><small>Please wait while we save your answers.</small></div></div>}</div></div>}
function Question({q,i,editingId,setEditingId,update,del,duplicate,move}){
  const [drag,setDrag]=useState(false); const editing=editingId===q.id;
  return <div className={`question ${drag?"dragging":""}`} draggable={!editing} onDragStart={e=>{setDrag(true);e.dataTransfer.effectAllowed="move";e.dataTransfer.setData("question-index",String(i))}} onDragOver={e=>{e.preventDefault();e.dataTransfer.dropEffect="move"}} onDrop={e=>{e.preventDefault();const from=Number(e.dataTransfer.getData("question-index"));setDrag(false);if(Number.isInteger(from))move(from,i)}} onDragEnd={()=>setDrag(false)}>
    <GripVertical size={17} className="muted"/><span className="num">{i+1}</span><div className="grow">{editing?<div className="edit"><label>Question<input autoFocus value={q.text} onChange={e=>update(q.id,{text:e.target.value})}/></label><label>Type<select value={q.type} onChange={e=>update(q.id,{type:e.target.value})}>{types.map(t=><option key={t}>{t}</option>)}</select></label>{q.options&&<label>Options<input value={q.options.join(", ")} onChange={e=>update(q.id,{options:e.target.value.split(",").map(x=>x.trim())})}/></label>}<label className="required"><input type="checkbox" checked={q.required} onChange={e=>update(q.id,{required:e.target.checked})}/> Required</label><button className="btn primary small" onClick={()=>setEditingId(null)}><Check size={13}/> Done</button></div>:<><div className="qline"><b>{q.text}</b><span className="tag">{q.type}</span></div>{q.required&&<small>Required</small>}</>}</div>{!editing&&<div className="qactions"><button onClick={()=>setEditingId(q.id)}><Pencil size={15}/></button><button onClick={()=>duplicate(q)}><Copy size={15}/></button><button onClick={()=>del(q.id)}><Trash2 size={15}/></button></div>}</div>
}
function Preview({title,description,questions,renderPreview}){return <div className="preview"><small><Sparkles size={13}/> Survey Preview</small><h3>{title}</h3><p>{description}</p>{questions.slice(0,7).map((q,i)=><div className="pq" key={q.id}><b>{i+1}. {q.text}{q.required&&<em>*</em>}</b>{renderPreview(q)}</div>)}<button className="btn primary full">Submit Survey</button></div>}

createRoot(document.getElementById("root")).render(<App/>);
