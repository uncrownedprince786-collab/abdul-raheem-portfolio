export const site = {
  name: "Abdul Raheem",
  role: "Technical Project Manager & Product Architect",
  tagline:
    "Technical Project Manager and Product Architect with 8 years turning unclear requirements into designed, approved, and shipped products — across web, mobile, SaaS, e-commerce, and AI-integrated apps.",
  email: "contactabdulraheem@gmail.com",
  linkedin: "https://linkedin.com/in/abdul-raheem-3489b3107",
  linkedinLabel: "linkedin.com/in/abdul-raheem-3489b3107",
  url: "https://abdulraheem-pm.vercel.app",
  resume: "/Abdul-Raheem-Resume.pdf",
  availability:
    "Open to remote roles worldwide, and open to relocation for the right team.",
  keywords: [
    "Technical Project Manager",
    "Product Architect",
    "Product Management",
    "Requirements Gathering",
    "Agentic Automation",
    "AI Product Management",
    "AI-Integrated Applications",
    "Delivery Management",
    "QA Leadership",
    "SaaS",
  ],
} as const;

export type Capability = {
  title: string;
  body: string;
};

export const capabilities: Capability[] = [
  {
    title: "Delivery & project management",
    body: "Scoping, planning, risk, and stakeholder management across distributed teams — so work stays predictable from kickoff to release.",
  },
  {
    title: "Product architecture",
    body: "Client conversations turned into requirements, user flows, and approved mockups — then into a build plan engineering can execute without guessing.",
  },
  {
    title: "Quality & release ownership",
    body: "Test strategy, QA coordination, UAT, and release readiness, so what ships is what was actually agreed.",
  },
  {
    title: "Agentic automation & AI-integrated apps",
    body: "AI features and agentic workflows designed into real products — multi-step automations, assistants, and integrations with the systems a business already runs on.",
  },
];

export type Project = {
  name: string;
  context: string;
  role: string;
  impact: string[];
  tags: string[];
};

export const projects: Project[] = [
  {
    name: "Shorex Recycling Platform",
    context:
      "A recycling logistics platform taken from client discovery through design to live deployment.",
    role: "Product Architect & delivery lead",
    impact: [
      "Ran requirement-gathering sessions directly with the client and turned them into clear, testable specs",
      "Designed the mockups and user flows for every role, then took them through client approval",
      "Built out the approved designs feature by feature, so what shipped matched what was signed off",
      "Delivered mobile apps plus admin dashboards with role-based access, then handled rollout and post-launch fixes",
    ],
    tags: ["Product Architecture", "Requirements to Mockups", "Mobile", "Logistics"],
  },
  {
    name: "SaaS Property Rental Platform",
    context:
      "Delivered an end-to-end rental platform for a Saudi client, valued at over $50,000.",
    role: "Led end-to-end delivery",
    impact: [
      "Shipped a working MVP in six months",
      "Coordinated billing, user management, payments, and analytics",
      "Kept client and engineering aligned through weekly checkpoints",
    ],
    tags: ["SaaS", "Payments", "Client Delivery"],
  },
  {
    name: "Lead Intelligence & Automation Platform",
    context:
      "A product I own end to end, built to automate opportunity discovery as a multi-step workflow rather than a single script.",
    role: "Solo owner — architecture to live release",
    impact: [
      "Owned the full cycle: product definition, architecture, build, and release",
      "Designed an agentic workflow that finds, filters, and ranks opportunities without manual triage",
      "Built with AI in the loop for prototyping and implementation, reviewed and tested like any other codebase",
    ],
    tags: ["Agentic Automation", "AI-Integrated App", "Full Ownership"],
  },
  {
    name: "Doubdt Mind Educational Platform",
    context:
      "A multi-role educational platform for students, instructors, and administrators.",
    role: "Coordination lead",
    impact: [
      "Coordinated a Laravel backend with a React admin panel",
      "Defined roles, permissions, and core learning flows",
      "Managed timelines across a distributed team",
    ],
    tags: ["EdTech", "Laravel", "React"],
  },
];

export type Principle = {
  title: string;
  body: string;
};

export const principles: Principle[] = [
  {
    title: "Clarity before speed",
    body: "I spend time getting requirements and scope clear early. It saves weeks later.",
  },
  {
    title: "Design before build",
    body: "Flows and mockups get agreed with the client first. Development starts once everyone has seen the same thing.",
  },
  {
    title: "Visible progress",
    body: "Stakeholders and teams always know where things stand — no late surprises.",
  },
  {
    title: "Quality is part of delivery",
    body: "I treat testing gaps and requirement mismatches as delivery issues, not afterthoughts.",
  },
  {
    title: "Build with AI, verify like an engineer",
    body: "I develop products with the help of AI — prototypes, automations, integrations — and hold everything it produces to the same review and testing standard as the rest of the codebase.",
  },
  {
    title: "Calm under changing priorities",
    body: "Scope shifts are normal. I bring structure instead of panic.",
  },
];

export type JourneyItem = {
  period: string;
  title: string;
};

export const journey: JourneyItem[] = [
  {
    period: "2019–2020",
    title: "Started in QA, then moved into project management",
  },
  {
    period: "2020–2024",
    title:
      "Project Manager — 50+ international client projects, cross-functional team of 20",
  },
  {
    period: "2024–2025",
    title: "Product Manager & QA Lead (Saudi Arabia, fully remote)",
  },
  {
    period: "2025–Present",
    title: "Scrum Master & Product Architect — product and delivery ownership",
  },
  {
    period: "Ongoing",
    title:
      "Bringing agentic automation and AI-integrated features into everyday delivery",
  },
];
