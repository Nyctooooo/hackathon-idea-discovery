# Hackathon Idea Discovery

A research-driven, adversarial agentic skill that finds, stress-tests, and validates **one winning hackathon project idea** — grounded in real-world problems, primary scientific research, prior art, verified technical feasibility, and unit economics.

Built on the open [Agent Skills](https://agentskills.io/) format (`SKILL.md`). Compatible with Antigravity, Claude Code, Cursor, OpenAI Codex, and Gemini CLI.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Format](https://img.shields.io/badge/Format-SKILL.md-blue)](https://agentskills.io/)
[![Modes](https://img.shields.io/badge/Modes-Fast%20%7C%20Campaign-lightgrey)](#execution-modes)

---

## What This Skill Does

Most AI brainstorming prompts return a shallow list of generic ideas with no proof that the underlying technology works, no verification against existing products, and no plan for how to survive a live judging demo.

**Hackathon Idea Discovery** replaces open-ended brainstorming with a disciplined, evidence-backed engineering workflow. It explores broadly in the background, eliminates weak candidates using independent judge personas, verifies technical and economic reality against primary sources, and produces **one thoroughly justified concept** that your team can implement independently.

**What it will not do:**
- Return long lists of shallow ideas instead of developing one strong concept.
- Invent papers, benchmarks, pricing, citations, or technical capabilities.
- Claim novelty without checking prior art and existing products.
- Confuse a convincing demo with production readiness.
- Write application code, scaffold repositories, or execute the team's build work.

---

## Core Operating Principles

Every stage of the skill is governed by six strict rules:

1. **One Deep Concept** — Explore 3–5 candidates internally (10+ in Campaign Mode), then commit to and deeply validate only the single strongest winner.
2. **Verify or Drop** — Only cite papers, URLs, repositories, products, APIs, prices, and benchmarks actually retrieved and checked during the session. Anything that cannot be confirmed is marked `Unverified — could not confirm`.
3. **Explicit Epistemic Labeling** — Key claims are tagged throughout the report so readers can separate facts from assumptions:
   - `[Verified]` — Directly confirmed from primary or official sources.
   - `[Inferred]` — Logical deduction from verified facts.
   - `[Unknown]` — Could not be confirmed; requires validation.
   - `[Speculative]` — Unproven hypothesis; never relied upon for the core demo.
4. **Critique and Refinement Are Separate** — Judging runs in an independent pass from refinement so the agent never defends or softens criticism of its own idea.
5. **Hard Gate vs. Honesty Checks** — Only *Prototype feasibility* is a hard kill gate. Pilot, Production, and Long-Term Scalability are honest disclosures, not excuses to reject strong hackathon concepts.
6. **Non-Implementation Boundary** — The skill researches, validates, and explains the architecture and handoff; the human team owns all implementation.

---

## Execution Modes

The skill automatically adapts based on your prompt:

| Mode | Trigger | How It Works |
|---|---|---|
| **Fast Mode** *(default)* | Plain request with no hackathon URL | Runs all stages in a single session and delivers the complete 17-section report immediately. |
| **Campaign Mode** | Provide a hackathon URL or request multi-wave mode | Persists state to disk per wave (`01-recon/` through `05-decision/` and `retro.md`) and reuses `_playbook/` across events so simulated judges improve over time. |

---

## How It Works

```mermaid
flowchart LR
    A["1. Intake & Recon"] --> B["2. Wide Discovery"]
    B --> C["3. Blind Judge Sim"]
    C --> D["4. Deep Validation"]
    D -->|Fatal flaw| C
    D -->|Pass| E["5. 17-Section Report"]
    E -.-> F["6. Retro Loop"]
```

| Stage | Name | Responsibility | Output (Campaign Mode) |
|:---:|---|---|---|
| **1** | **Intake & Recon** | Loads saved `_playbook/` files if present. Captures duration, team size, skills, hardware, and budget. When a hackathon URL is provided, researches rules, deadlines, prizes, judges (with confidence tags), past winners, and overused clichés. | `01-recon/` |
| **2** | **Wide Discovery** | Investigates four lenses: real-world problems, primary scientific papers (arXiv, conferences, benchmarks), the *Why Now?* trigger (what became possible in the last 12–18 months), and existing products/GitHub repos. | `02-discovery/` |
| **3** | **Blind Judge Simulation** | Scores internal candidates blind with three independent personas (see below). Applies the Theme Playbook and kill rules. In Campaign Mode, runs a separate refinement pass (max 2 rounds, no feature creep) and re-scores. | `03-judge-sim/`, `04-refined/` |
| **4** | **Deep Validation & Pivot** | Verifies prior art, APIs, pricing, rate limits, licenses, cold-start demo data, core mechanism risks, Hour 0–6 validation experiments, unit economics, privacy/security/legal constraints, and a Plan B fallback demo. If a fatal flaw is found, discards the candidate and returns to Stage 3. | `04-refined/` |
| **5** | **Final Deliverable** | Compiles one structured, evidence-labeled 17-section report with enough technical and conceptual clarity for the team to plan implementation independently. | `05-decision/` |
| **6** | **Post-Event Retro** *(optional)* | After judging concludes, compares predictions and simulated scores against actual winners. Saves concrete lessons to `_playbook/lessons.md` and persona adjustments to `_playbook/judge-calibration.md`. | `retro.md`, `_playbook/` |

---

## Judge Simulation Panel & Theme Playbook

In Stage 3, candidates are evaluated from three distinct perspectives:

| Persona | Evaluation Focus |
|---|---|
| **Theme-Calibrated Judge** | Grounded in real judge profiles and official rubrics when available. Applies the core question for the event's theme (AI/ML, Agents, Developer Tools, Games/XR, Hardware, Social Good, Crypto/Web3, or Sponsor Prizes). |
| **Busy 3-Minute Judge** | Assumes 100 entries and 3 minutes per demo. Rewards instant problem clarity (within 10 seconds), a memorable live moment, and a clear reason the project is not just a wrapper. |
| **Adversarial Red-Team Skeptic** | Actively attempts to invalidate the idea on prior art, existing competitors, API paywalls, cold-start data gaps, latency, privacy, security, and unrealistic hackathon scope. |

Any candidate scoring below **6/10 on Technical Feasibility** or below **5/10 on Demo Hook** is eliminated immediately.

---

## Four-Tier Feasibility Framework

Every selected concept is evaluated separately at four levels so strong hackathon ideas are neither over-hyped nor prematurely rejected:

| Level | Core Question | Role |
|---|---|---|
| **Prototype Feasibility** | Can the team demonstrate the core innovation inside the hackathon window? | **Hard Gate** — Must pass. |
| **Pilot Feasibility** | Can it solve a real problem for a small group of actual users? | Honesty Check |
| **Production Feasibility** | Can it operate reliably, securely, and economically in a real deployment? | Honesty Check |
| **Long-Term Scalability** | Can it grow in users, workload, complexity, and cost without failing? | Honesty Check |

---

## Comparison

| Capability | Generic AI Prompt | Single-Mode Tools | Hackathon Idea Discovery |
|---|:---:|:---:|:---:|
| One deeply validated idea (no shallow list) | No | Partial | Yes |
| Dual mode (single-shot Fast + multi-wave Campaign) | No | No | Yes |
| Primary scientific papers & *Why Now?* check | No | No | Yes |
| Blind judge simulation (critique separate from fix) | No | Yes | Yes |
| Adversarial Red-Team Skeptic persona | No | No | Yes |
| Four-tier feasibility (Prototype to Scale) | No | No | Yes |
| Operating cost & unit economics analysis | No | No | Yes |
| Cold-start demo data & Plan B fallback | No | No | Yes |
| Explicit `[Verified]` / `[Inferred]` / `[Unknown]` tags | No | Partial | Yes |
| Persistent `_playbook/` & post-event retro loop | No | Yes | Yes |

---

## Installation

### Project-Level (recommended for teams)
```bash
git clone https://github.com/Nyctooooo/hackathon-idea-discovery.git .agents/skills/hackathon-idea-discovery
```

### Global (all projects on your machine)

**Windows (PowerShell):**
```powershell
git clone https://github.com/Nyctooooo/hackathon-idea-discovery.git "$env:USERPROFILE\.gemini\config\skills\hackathon-idea-discovery"
```

**macOS / Linux:**
```bash
git clone https://github.com/Nyctooooo/hackathon-idea-discovery.git ~/.gemini/config/skills/hackathon-idea-discovery
```

---

## Usage Examples

**Fast Mode (single prompt):**
```text
Find and validate one strong hackathon idea for a 36-hour AI hackathon.
Team of 3 (frontend, backend, ML), no custom hardware, $20 API budget.
```

**Campaign Mode (hackathon link):**
```text
Use hackathon-idea-discovery in Campaign Mode for this hackathon:
https://example.devpost.com
```

**Validate and red-team an existing idea:**
```text
Use hackathon-idea-discovery to validate and red-team my idea: [describe your idea].
```

---

## Final Deliverable Structure

The Stage 5 report contains 17 sections defined in `references/report-template.md`:

1. Executive Summary, Project Name & *Why Now?*
2. Real-World Problem & Target Users
3. Research Foundation & Supporting Papers
4. Existing Products, GitHub Projects & Competitive Landscape
5. Precise Innovation & Differentiation
6. Technical Explanation & Proposed Architecture
7. Required Technologies, APIs, Datasets & Cold-Start Data
8. Four-Tier Feasibility Assessment (Prototype, Pilot, Production, Scale)
9. Critical Assumptions & Validation Experiments
10. Scalability, Infrastructure, Performance & Cost Analysis
11. Privacy, Security, Legal, Ethics & Adoption Considerations
12. Hackathon Scope & Minimum Convincing Prototype
13. Demonstration Scenario & Plan B Fallback
14. Measurable Success Criteria
15. Limitations, Risks & Unresolved Questions
16. Verified Citations & Source Links
17. Final Verdict & Primary Pivot Trigger

---

## Repository Structure

```text
hackathon-idea-discovery/
├── .github/workflows/validate.yml    # Automated CI validation
├── references/
│   ├── judge-rubric.md               # Personas, theme playbook & kill matrix
│   └── report-template.md            # 17-section report template
├── scripts/
│   └── validate.py                   # Validates frontmatter, files & links
├── CONTRIBUTING.md
├── LICENSE                           # MIT
├── README.md
└── SKILL.md                          # Core dual-mode skill specification
```

---

## Contributing

Contributions to the theme playbook, validation checks, and example reports are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

Run the validator before opening a pull request:

```bash
python scripts/validate.py
```

## License

MIT — see [LICENSE](LICENSE).
