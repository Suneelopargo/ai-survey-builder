export const TEMPLATE_LIBRARY = [
  {
    category: "Customer experience",
    title: "Customer Satisfaction",
    description: "Measure satisfaction, service quality, and improvement opportunities.",
    questions: [
      { type: "Rating", text: "How satisfied are you with your overall experience?", required: true, options: [] },
      { type: "Dropdown", text: "Which part of the experience stood out most?", required: false, options: ["Service quality", "Communication", "Speed", "Value"] },
      { type: "Paragraph", text: "What could we improve?", required: false, options: [] },
    ],
  },
  {
    category: "Healthcare",
    title: "Patient Satisfaction",
    description: "Capture feedback on care, communication, wait time, and follow-up.",
    questions: [
      { type: "Rating", text: "How would you rate the quality of care you received?", required: true, options: [] },
      { type: "Dropdown", text: "How would you rate the wait time?", required: true, options: ["Excellent", "Good", "Average", "Poor"] },
      { type: "Paragraph", text: "What would improve your next visit?", required: false, options: [] },
    ],
  },
  {
    category: "People",
    title: "Employee Engagement",
    description: "Understand engagement, support, collaboration, and workplace needs.",
    questions: [
      { type: "Rating", text: "How engaged do you feel in your current role?", required: true, options: [] },
      { type: "Yes / No", text: "Do you feel supported by your manager?", required: true, options: ["Yes", "No"] },
      { type: "Paragraph", text: "What would improve your employee experience?", required: false, options: [] },
    ],
  },
  {
    category: "Events",
    title: "Event Feedback",
    description: "Learn what attendees valued and where your next event can improve.",
    questions: [
      { type: "Rating", text: "How would you rate the event overall?", required: true, options: [] },
      { type: "Dropdown", text: "Which part did you enjoy most?", required: false, options: ["Content", "Networking", "Venue", "Organization"] },
      { type: "Paragraph", text: "What should we change for the next event?", required: false, options: [] },
    ],
  },
  {
    category: "Product",
    title: "Product Feedback",
    description: "Discover product satisfaction, usability concerns, and feature opportunities.",
    questions: [
      { type: "Rating", text: "How likely are you to recommend this product?", required: true, options: [] },
      { type: "Dropdown", text: "How often do you use the product?", required: true, options: ["Daily", "Weekly", "Monthly", "Rarely"] },
      { type: "Paragraph", text: "What feature would be most valuable next?", required: false, options: [] },
    ],
  },
  {
    category: "General",
    title: "General Feedback",
    description: "A flexible starting point for collecting useful customer or community insight.",
    questions: [
      { type: "Rating", text: "How would you rate your overall experience?", required: true, options: [] },
      { type: "Yes / No", text: "Would you recommend us to others?", required: true, options: ["Yes", "No"] },
      { type: "Paragraph", text: "Please share any additional feedback.", required: false, options: [] },
    ],
  },
];
