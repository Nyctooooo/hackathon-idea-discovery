# Judge Simulation & Theme Playbook

Use this rubric in **Stage 3** to evaluate candidates blind and independently.
Separate **critique** from **refinement**—never soften a score to justify a
favorite idea.

---

## 1. Required Panel Personas

Run all three perspectives on every finalist (use parallel sub-agents when
available; otherwise run sequentially with explicit role separation):

1. **Theme-Calibrated Judge**
   - Grounded in real judge profiles/rubrics when available (tag persona as
     `[Real-Sourced]` or `[Synthetic]`).
   - Enforces the core question for the hackathon's theme (see below).

2. **Busy 3-Minute Judge**
   - Assumes 100 submissions and 3 minutes per demo.
   - Only asks: *"Do I get the problem in 10 seconds? Is the live moment
     unforgettable? Why isn't this just another wrapper?"*

3. **Adversarial Red-Team Skeptic**
   - Actively tries to **kill** the idea.
   - Hunts for: existing startups/GitHub repos that already solved it, hidden
     API paywalls or rate limits, cold-start data gaps, latency/timeout issues,
     privacy/security risks, legal blockers, and unrealistic hackathon scope.

---

## 2. Theme Playbook (Core Judging Questions)

Pick the matching theme(s) and weight Stage 3 scores accordingly:

| Theme | Core Question | Automatic Red Flag |
|---|---|---|
| **AI / ML / Agents** | *Is the AI/model mechanism essential, verified, and graded—not just a prompt wrapper?* | Generic chatbot / RAG-over-PDFs with no feedback loop or ground truth. |
| **Developer Tools** | *Does this remove a real, painful dev bottleneck with deterministic proof?* | Pretty dashboard over existing CLI output with no verified fix. |
| **Games / 3D / XR** | *Is it genuinely fun or magical within 30 seconds?* | Complex tutorial before anything interesting happens. |
| **Hardware / Robotics** | *Does the physical demo survive stage conditions reliably?* | Unproven sensors, fragile wiring, or unavailable parts. |
| **Social Good / Health** | *Is the problem severe, accessible, and ethically safe to demo?* | Unverified medical claims or ignoring privacy/consent. |
| **Crypto / Web3** | *Why does this actually require decentralization/on-chain state?* | Token or chain bolted onto a problem better solved by Postgres. |
| **Sponsor / Track Prize** | *Is the sponsor API central to the core value (not bolted on)?* | Superficial API call added only to qualify for a prize. |

---

## 3. Scoring Matrix (1–10 per dimension)

| Dimension | What It Measures |
|---|---|
| **Problem Severity & Clarity** | Real pain, clear user, understood in 10 seconds |
| **Innovation & "Why Now?"** | Backed by recent research/tech shift; passes prior-art check |
| **Technical Rigor & Feasibility** | Hard-gate Prototype fit for team, stack, budget, and window |
| **Demo Hook & Stage Safety** | Unforgettable 2–3 min live moment + working Plan B fallback |
| **Sponsor / Rubric Fit** | Alignment with official rubric & prize-stacking opportunities |

**Kill Rule:** Any candidate scoring **< 6 on Technical Feasibility** or **< 5 on
Demo Hook** is eliminated immediately—regardless of how clever it sounds.

---

## 4. Calibration & Learning (Campaign Mode)

When past winners are available (Stage 1) or results arrive (Stage 6):
- Test whether the panel ranks real past winners above weak cliché ideas.
- After the event, save miscalibration notes to
  `_playbook/judge-calibration.md` so future panels weight criteria more
  accurately.
