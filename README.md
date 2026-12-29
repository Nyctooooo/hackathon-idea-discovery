# Hackathon Idea Discovery Skill

A research-driven agentic skill for **discovering, validating, and pitching one exceptional hackathon project idea** grounded in real-world problems, scientific research, open-source projects, and verified technical feasibility—without writing or implementing the application.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## Why This Exists

Most AI brainstorms give you a shallow list of 20 generic "AI wrappers" with zero proof that the technology works or that nobody already built it.

This skill replaces brainstorming with a **structured, evidence-backed discovery workflow**: it explores broadly, kills weak ideas early, verifies prior art and APIs, separates *Prototype* feasibility from *Production* reality, and delivers **one thoroughly justified concept** your team can build independently.

---

## What It Can Do

- **Discover real-world problems** affecting people, businesses, industries, or society.
- **Ground ideas in evidence** using scientific papers, recent technical breakthroughs (*Why Now?*), GitHub repositories, and existing products.
- **Verify technical feasibility** across APIs, documentation, model access, pricing, rate limits, licenses, hardware, and demo data availability.
- **Separate facts from assumptions** by tagging key claims as `[Verified]`, `[Inferred]`, `[Unknown]`, or `[Speculative]`.
- **Evaluate four levels separately:**
  - **Prototype feasibility** *(hard gate)* — Can you demo the core innovation during the hackathon?
  - **Pilot feasibility** *(honesty check)* — Can it help a small group of real users?
  - **Production feasibility** *(honesty check)* — Can it run reliably, securely, and economically?
  - **Long-term scalability** *(honesty check)* — Can it grow without unacceptable cost or failure rates?
- **Prepare you to win** with a minimum convincing prototype scope, baseline comparison, measurable success criteria, memorable demo scenario, and a **Plan B / fallback demo**.

### What It Will NOT Do
- Generate long lists of shallow ideas instead of one strong concept.
- Invent citations, papers, benchmarks, pricing, or API capabilities.
- Claim novelty without checking prior art.
- Treat a convincing demo as proof of production readiness.
- Write the application code, create repositories, or implement the project for you.

---

## How It Works (5-Stage Workflow)

```text
1. Intake & Constraints
   └─ Duration, team size & skills, theme/tracks, sponsor APIs, hardware limits

2. Wide Discovery
   └─ Real-world problems + papers + "Why Now?" tech + GitHub & existing products

3. Selection & Kill Gate
   └─ Compare 3–5 internal candidates → eliminate down to 1 winner

4. Deep Validation & Pivot Rule
   └─ Prior art, APIs, demo data, costs, bottlenecks, risks, Plan B demo
   └─ Fatal flaw found? Discard and pivot back to Stage 3

5. Final Deliverable
   └─ One 17-section, evidence-labeled Hackathon Idea Report
```

---

## Repository Structure

```text
hackathon-idea-discovery/
├── SKILL.md                          # Core instructions, rules & 5-stage workflow
├── references/
│   └── report-template.md            # 17-section final deliverable template
├── LICENSE                           # MIT License
└── README.md
```

---

## Installation

### Option 1: Project-Level (recommended for teams)
Clone or copy the skill into your project's `.agents/skills/` folder:

```bash
git clone https://github.com/Nyctooooo/hackathon-idea-discovery.git .agents/skills/hackathon-idea-discovery
```

### Option 2: Global (available in all projects)

**Windows (PowerShell):**
```powershell
git clone https://github.com/Nyctooooo/hackathon-idea-discovery.git "$env:USERPROFILE\.gemini\config\skills\hackathon-idea-discovery"
```

**macOS / Linux:**
```bash
git clone https://github.com/Nyctooooo/hackathon-idea-discovery.git ~/.gemini/config/skills/hackathon-idea-discovery
```

### Option 3: Manual Download
1. Click **Code → Download ZIP** on this repo and unzip it.
2. Rename the folder to `hackathon-idea-discovery`.
3. Place it inside `.agents/skills/` (project-level) or `~/.gemini/config/skills/` (global).

---

## How to Use

Once installed, prompt your agent naturally. The more constraints you give, the sharper the result:

**Basic:**
> "Find and validate one strong hackathon idea for a 48-hour AI hackathon."

**With team & track constraints:**
> "Use the hackathon-idea-discovery skill. We have a 36-hour hackathon, a team of 3 (frontend, backend, ML), focus on healthcare accessibility, no custom hardware, and a \$20 API budget. Give me one deeply validated idea."

**Stress-test an idea you already have:**
> "Use the hackathon-idea-discovery skill to validate and stress-test my idea: [describe your idea]."

---

## Final Deliverable Overview

At the end of Stage 5, the skill outputs a **17-section report** covering:
1. Executive Summary, Project Name & *Why Now?*
2. Real-World Problem & Target Users
3. Research Foundation & Supporting Papers
4. Existing Products, GitHub Projects & Competitive Landscape
5. Precise Innovation & Differentiation
6. Technical Explanation & Proposed Architecture
7. Required Technologies, APIs, Datasets & Cold-Start Data
8. Four-Tier Feasibility Assessment (Prototype → Pilot → Production → Scale)
9. Critical Assumptions & Validation Experiments
10. Scalability, Infrastructure, Performance & Cost Analysis
11. Privacy, Security, Legal, Ethics & Adoption
12. Hackathon Scope & Minimum Convincing Prototype
13. Demonstration Scenario & Plan B Fallback
14. Measurable Success Criteria
15. Limitations, Risks & Unresolved Questions
16. Verified Citations & Source Links
17. Final Verdict

---

## License

MIT — see [LICENSE](LICENSE).
