<div align="center">

# Hackathon Idea Discovery Skill

**From zero (or a hackathon link) to one research-backed, red-teamed, winning project idea — without wasting hours on generic AI wrappers.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Validate Skill](https://github.com/Nyctooooo/hackathon-idea-discovery/actions/workflows/validate.yml/badge.svg)](https://github.com/Nyctooooo/hackathon-idea-discovery/actions/workflows/validate.yml)
[![Agent Skills](https://img.shields.io/badge/Format-Agent%20Skills%20(SKILL.md)-blue)](https://agentskills.io/)
[![Mode](https://img.shields.io/badge/Modes-Fast%20%7C%20Campaign-purple)](#execution-modes)

*Built on the open `SKILL.md` standard — works in Antigravity, Claude Code, Cursor, Codex, and Gemini CLI.*

</div>

---

## Why This Exists

Most AI brainstorming tools give you a **shallow list of 20 generic ideas** with no proof that the tech works, no check on prior art, and no idea if it can actually be demoed on stage.

**Hackathon Idea Discovery (v2)** replaces shallow brainstorming with a **research-driven, adversarial discovery engine**:

- Explores real-world problems, **primary scientific papers** (arXiv, benchmarks), GitHub repos, and existing products.
- **Tries to kill its own ideas** using three blind judge personas (*Theme-Calibrated Judge*, *Busy 3-Minute Judge*, and *Adversarial Red-Team Skeptic*).
- Separates **Prototype feasibility (hard gate)** from **Pilot**, **Production**, and **Long-Term Scale** with real unit economics.
- Delivers **one deeply validated concept** + a **Plan B stage-proof fallback** — your team keeps 100% control of implementation.

---

## Head-to-Head Comparison

| Feature | Generic AI Prompt | Single-Mode Tools | **Hackathon Idea Discovery v2** |
|---|:---:|:---:|:---:|
| One deep idea (not a shallow list) | ❌ | ⚠️ | ✅ |
| **Dual Mode** (1-shot Fast + Multi-wave Campaign) | ❌ | ❌ | ✅ |
| Primary scientific papers & *Why Now?* gate | ❌ | ❌ | ✅ |
| Blind Judge Simulation (*Critique ≠ Fix*) | ❌ | ✅ | ✅ |
| **Adversarial Red-Team Skeptic** | ❌ | ❌ | ✅ |
| 4-Tier Reality Matrix (Prototype → Scale) | ❌ | ❌ | ✅ |
| Operating costs & unit economics math | ❌ | ❌ | ✅ |
| Cold-start demo data + **Plan B fallback** | ❌ | ❌ | ✅ |
| Strict `[Verified]` / `[Inferred]` / `[Unknown]` tags | ❌ | ⚠️ | ✅ |
| Self-improving `_playbook/` + Retro loop | ❌ | ✅ | ✅ |
| Zero-bloat single `SKILL.md` + CI validation | ❌ | ⚠️ | ✅ |

---

## Execution Modes

| Mode | When to Use | What Happens |
|---|---|---|
| **⚡ Fast Mode** *(default)* | You want one sharp, verified idea in **one prompt** | Runs all stages in a single session and outputs the 17-section report. |
| **🎯 Campaign Mode** | You have a **specific hackathon URL** (Devpost, etc.) | Saves artifacts per wave (`01-recon/` → `05-decision/` → `retro.md`) and learns across events in `_playbook/`. |

---

## How It Works

```mermaid
flowchart LR
    A["1. Intake & Recon<br/>(Constraints, URL, Clichés)"] --> B["2. Wide Discovery<br/>(Papers, Why Now?, Prior Art)"]
    B --> C["3. Blind Judge Sim<br/>(Theme + 3-Min + Red-Team)"]
    C --> D["4. Deep Validation<br/>(APIs, Data, Costs, Plan B)"]
    D -->|Fatal flaw?| C
    D -->|PASS| E["5. 17-Section Report<br/>(Verified & Build-Ready)"]
    E -.-> F["6. Retro Loop<br/>(Updates _playbook/)"]
```

| Stage | Focus | What It Does | Output |
|:---:|---|---|---|
| **1** | **Intake & Recon** | Loads `_playbook/` profile, captures team/time/budget constraints; if a hackathon URL is given, sources rules, judges, past winners & cliché blacklist. | `01-recon/` |
| **2** | **Wide Discovery** | Researches real-world pain, primary **scientific papers** (arXiv), *Why Now?* triggers, GitHub repos & existing products → generates internal candidates. | `02-discovery/` |
| **3** | **Blind Judge Sim** | Scores candidates blind with 3 independent personas (**Theme-Calibrated**, **Busy 3-Minute**, **Adversarial Red-Team Skeptic**). Critique ≠ Fix; kills weak ideas early. | `03-judge-sim/` |
| **4** | **Deep Validation** | Checks APIs, pricing, rate limits, **cold-start demo data**, **4-tier feasibility**, unit economics, privacy/security & **Plan B fallback**. Pivots if fatal flaw found. | `04-refined/` |
| **5** | **Final Report** | Delivers one complete, evidence-labeled (`[Verified]`/`[Inferred]`/`[Unknown]`) **17-section concept report** ready for the team to build. | `05-decision/` |
| **6** | **Retro Loop** *(optional)* | After judging, compares predictions to real winners and updates `lessons.md` + `judge-calibration.md` so every future run gets sharper. | `retro.md`, `_playbook/` |

---

## Quick Start

### Install (Project-Level — recommended for teams)
```bash
git clone https://github.com/Nyctooooo/hackathon-idea-discovery.git .agents/skills/hackathon-idea-discovery
```

### Install (Global — all projects)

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

**Fast Mode (single shot):**
> "Find and validate one strong hackathon idea for a 36-hour AI hackathon. Team of 3 (frontend, backend, ML), no custom hardware, \$20 API budget."

**Campaign Mode (specific hackathon link):**
> "Use hackathon-idea-discovery in Campaign Mode for this hackathon: https://example.devpost.com"

**Red-Team your own idea:**
> "Use hackathon-idea-discovery to validate and red-team my idea: [describe your idea]."

---

<details>
<summary><strong>📄 What's inside the 17-section Final Report?</strong> (click to expand)</summary>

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
17. Final Verdict & #1 Pivot Trigger

</details>

<details>
<summary><strong>🗂️ Repository Structure</strong> (click to expand)</summary>

```text
hackathon-idea-discovery/
├── .github/workflows/validate.yml    # Automated CI validator
├── references/
│   ├── judge-rubric.md               # Personas, theme playbook & kill matrix
│   └── report-template.md            # 17-section deliverable template
├── scripts/
│   └── validate.py                   # Checks frontmatter, refs & links
├── CONTRIBUTING.md
├── LICENSE                           # MIT
├── README.md
└── SKILL.md                          # Core dual-mode instructions
```

</details>

---

## Contributing

PRs for sharper theme playbooks, validation checks, and example reports are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md).

```bash
python scripts/validate.py
```

## License

MIT — see [LICENSE](LICENSE).
