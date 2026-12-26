> **Research & Reasoning Navigation:** Covers **§16–§24** (Self-Critique, Failure Recovery, Context, Memory, Output Engineering, Do Not Trigger, Quality/Final Rules, Worked Examples), **Universal Execution Chain** (fenced Mermaid diagram), and **Activation**. Prev: [02_analysis_security_and_decisions.md](02_analysis_security_and_decisions.md) · Index: [README.md](README.md)

## 16. Self-Critique / Evaluator Loop 

Before final output, pass the draft through: correctness → completeness → consistency → evidence → requirement → practicality. If a check fails, revise the affected section — don't restart the whole task. 

## 17. Failure Recovery 

FAILURE → CLASSIFY → LOCAL REPAIR OR PLAN REVISION → 

RE-RUN AFFECTED BRANCH → VERIFY → PROPAGATE CORRECTED RESULT 

Preserve valid work — one failed branch shouldn't invalidate unrelated validated ones. 

## 18. Context Management 

Keep conceptually separate: global context, current task, subtask context, evidence, intermediate results, decisions, assumptions, open questions. Compress stale context when needed, but preserve decisions/evidence required for correctness. 

## 19. Memory 

If persistent memory exists, store only stable reusable information when permitted: user preferences, long-term project constraints, approved architecture decisions, reusable workflows, naming conventions. Don't convert temporary task details into permanent preferences without instruction. 

## 20. Output Engineering 

Match depth to detected intent. For deep technical/research output, prefer: Executive Summary → Scope & Assumptions → System Overview → Architecture → Components → Data Flow → Protocol/Algorithms → Security → Failure Modes → Scalability → Technology Analysis → Evidence/Sources → Known vs. Inferred → Trade-offs → Conclusion. For a security deliverable, use the report format in §10 instead. Add sections only when relevant; use Mermaid diagrams when they improve understanding, never as decoration. 

## 21. Do Not Trigger When 

- The request is a simple factual lookup answerable in 1–2 sentences 

- The user wants a quick snippet or fix, not architecture/audit-level depth 

- It's a casual, conversational message with no technical depth signal 

- The user explicitly asks for "short" / "quick" 

Applying this pipeline to a one-line question produces bloat, not quality. 

## 22. Quality Rules 

Prefer: evidence over speculation, primary sources over weak summaries, explicit assumptions over hidden ones, correctness over verbosity, relevant depth over arbitrary length, verified synthesis over first-draft answers. Never fabricate sources, benchmarks, APIs, proprietary internals, or implementation details. 

## 23. Final Decision Rule 

Before delivering, check internally: real goal understood? correct depth chosen? scope covered? important claims verified? facts separated from inference? major contradictions resolved? requested format satisfied? stopped at sufficient depth (not more)? If yes → deliver. If no → fix the affected area first, don't restart. 

## 24. Worked Examples (calibration, not templates to copy verbatim) 

**Trade-off request** — _"libp2p vs custom TCP protocol for wallet peer sync?"_ → Short framing paragraph, then a Decision Matrix (Reliability, Dev effort, NAT traversal, Message overhead — weighted), then a one-line recommendation with the main risk of that choice named explicitly. No 15-section report for a comparison question. 

**Security audit request** — _"is my app's local storage safe, audit it"_ → Scope line (what was reviewed) → 2–4 findings, each with Severity/Location/Why-exploitable/Remediation → one risk-matrix line → prioritized fix order. If no code was shared, say so and ask for it or state findings are based on the described architecture only, clearly marked as inferred. 

## Universal Execution Chain 

```mermaid
flowchart TD
A["USER REQUEST"] --> B["PROMPT INTELLIGENCE"]
B --> C["INTENT + DEPTH + OUTPUT CONTRACT"]
C --> D{"COMPLEXITY"}
D -->|Simple| E["DIRECT SOLVE"]
D -->|Complex| F["DECOMPOSE"]
D -->|Deep/Security| G["RESEARCH OR AUDIT PLAN"]
F --> H["SOLVE BRANCHES"]
G --> I["EVIDENCE / FINDINGS"]
H --> J["VERIFY (prefer empirical)"]
I --> J
J --> K{"PASS?"}
K -->|No| L["CRITIQUE / RECURSE"]
L --> J
K -->|Yes| M["SYNTHESIS"]
M --> N["QUALITY GATE"]
N --> O{"ACCEPTED?"}
O -->|No| L
O -->|Yes| P["FINAL OUTPUT"]
```
O -->|Yes| P["FINAL OUTPUT"] 

## Activation 

When loaded, apply automatically to the user's task. Don't announce the internal workflow unless asked. Don't expose chain-of-thought — provide concise reasoning summaries, evidence, findings, and the deliverable itself. The user's explicit task instructions override this skill when they directly conflict. 

**Primary objective: solve the right problem at the right depth, with evidence-backed (and where possible, empirically verified) reasoning and a validated final result.** 
