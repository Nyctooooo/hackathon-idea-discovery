# Hackathon Idea Discovery Skill (v2)

A research-driven, **adversarial** agentic skill for **discovering, stress-testing, and validating one winning hackathon project idea**—grounded in real-world problems, scientific papers, prior art, technical feasibility, and unit economics—without implementing the app.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## Why This Beats Generic Brainstorms (and Single-Mode Tools)

- **Dual-Mode Execution:**
  - **Fast Mode (1 prompt):** Deep single-shot discovery, validation, and 17-section report.
  - **Campaign Mode (multi-wave):** Full state-saved pipeline for a real hackathon link (`01-recon/` → `02-discovery/` → `03-judge-sim/` → `04-refined/` → `05-decision/` → `retro.md`).
- **Adversarial Judge Simulation (Critique ≠ Fix):** Independent *Theme-Calibrated Judge*, *Busy 3-Minute Judge*, and *Red-Team Skeptic* personas score candidates blind and actively try to kill weak ideas before refinement.
- **Scientific & *Why Now?* Research Gate:** Grounds ideas in primary papers (arXiv, benchmarks, breakthroughs), not just brainstorming or Devpost scraping.
- **4-Tier Reality & Unit Economics Matrix:** Separates **Prototype (hard gate)** from **Pilot**, **Production**, and **Long-Term Scale**—with operating cost math and bottleneck analysis.
- **Stage-Proof Demo & Plan B Fallback:** Requires a measurable baseline comparison, a 2–3 min demo script, and an offline/cached fallback.
- **Self-Improving Playbook:** Reuses `_playbook/builder-profile.md`, `lessons.md`, and `judge-calibration.md` across hackathons.
- **Strict Epistemic Integrity:** Every key claim is tagged `[Verified]`, `[Inferred]`, `[Unknown]`, or `[Speculative]`.

---

## Repository Structure

```text
hackathon-idea-discovery/
├── SKILL.md                          # Dual-mode workflow, rules & kill/pivot gates
├── references/
│   ├── judge-rubric.md               # Personas, theme playbook & scoring matrix
│   └── report-template.md            # 17-section final deliverable template
├── LICENSE                           # MIT License
└── README.md
```

---

## Installation

### Project-Level (recommended for teams)
```bash
git clone https://github.com/Nyctooooo/hackathon-idea-discovery.git .agents/skills/hackathon-idea-discovery
```

### Global (all projects)

**Windows (PowerShell):**
```powershell
git clone https://github.com/Nyctooooo/hackathon-idea-discovery.git "$env:USERPROFILE\.gemini\config\skills\hackathon-idea-discovery"
```

**macOS / Linux:**
```bash
git clone https://github.com/Nyctooooo/hackathon-idea-discovery.git ~/.gemini/config/skills/hackathon-idea-discovery
```

---

## How to Use

**Fast Mode (single shot):**
> "Find and validate one strong hackathon idea for a 36-hour AI hackathon. Team of 3 (frontend, backend, ML), no custom hardware, \$20 API budget."

**Campaign Mode (specific hackathon link):**
> "Use hackathon-idea-discovery in Campaign Mode for this hackathon: https://example.devpost.com"

**Stress-test your own idea:**
> "Use hackathon-idea-discovery to validate and red-team my idea: [describe your idea]."

---

## License

MIT — see [LICENSE](LICENSE).
