# Launch drafts — post from your own accounts

## Show HN (post Tuesday–Thursday, 8–10am US Eastern)

**Title:** Show HN: resume-scan — open-source, local-first AI resume workspace whose AI can't lie to you

**Body:**

I built resume-scan because every AI resume tool I tried had the same two problems: my career data went to their cloud, and their AI could invent things with no way for me to know.

resume-scan is open source (EPL-2.0), runs entirely on your machine (works fully offline with a small local LLM), and has one architectural rule: no AI-written claim reaches your screen unless the Trust Shield verifies it first. Quoted evidence must appear verbatim in the resume. Every number must trace to real inputs. Invented skills or gaps are rejected and replaced with exact rule-based facts, honestly labeled.

It serves both sides:
- Job seekers: ATS readiness with exact fixes, 120 declarative AI editing capabilities, per-job tailoring that can't fabricate, job-board scanning, guided form fill that never auto-submits.
- Recruiters: paste a JD and the candidate pool is scored in real time with quoted evidence lines per requirement; a KPI cockpit with coverage heatmaps; AI "why" explanations verified fact-by-fact.

The part I'm most proud of: during testing, the small local model produced a confident narrative that inverted strongest/weakest coverage with technically-present numbers. The shield caught it, rejected it, and showed correct facts instead. That rejection loop is 70+ automated tests, not a marketing claim.

Validated at 2,000 candidates × 20,000 matches — sub-millisecond search. Windows/macOS/Linux installers, or docker compose up.

GitHub: https://github.com/badruprasanth8/resume-scan

Happy to answer anything — especially the trust-verification design.

---

## Reddit — r/opensource

**Title:** I open-sourced my local-first AI resume workspace — the AI is architecturally unable to fabricate, verified before anything is shown

Body: adapt the Show HN post, lead with the privacy + verification story, mention EPL-2.0, link GitHub. Redditors respond to honest limitations — include the "where competitors are better" section (i18n, onboarding polish).

## Reddit — r/recruitinghell (recruiter angle)

**Title:** Recruiters: I built a free, open-source tool that matches resumes to your JDs locally — with quoted evidence for every score, no black box

Body: focus on evidence quotes, realtime matching, the coverage heatmap ("is my pool weak or is my JD unrealistic"), offline/private candidate data. No AI hype — recruiters there are skeptical, lead with the evidence mechanics.

## LinkedIn post

🛡️ What if your AI resume tool literally could not lie to you?

After months of building, I'm open-sourcing resume-scan: a local-first AI workspace for job seekers AND recruiters where every AI-written claim is verified against evidence before it's shown.

The moment that convinced me this matters: our AI confidently described a candidate pool's weakest skill as its strongest — with real numbers attached to the wrong claim. Our Trust Shield caught it, rejected it, and showed exact facts instead. That's not a bug fix — it's the architecture.

✓ Open source (EPL-2.0), free forever
✓ Your career data never leaves your machine
✓ Realtime JD matching with quoted evidence
✓ Windows, macOS, Linux

⭐ https://github.com/badruprasanth8/resume-scan

#opensource #privacy #recruiting #jobsearch

## Product Hunt (launch after HN traction)

**Tagline:** The AI resume workspace that can't lie to you
**Topics:** Open Source, Privacy, Hiring, Career
**First comment (maker):** why you built it + the fabrication-caught-live story + what's next (hosted cloud tier)
