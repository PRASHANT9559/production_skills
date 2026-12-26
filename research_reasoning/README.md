# Universal AI Research & Reasoning Pack (Modular)

Modular split of [`Skill_1.md`](../reference/research_reasoning_original.md) (`universal-ai-research-reasoning`), packaged inside `Production_Audit/` as an optional adaptive research, reasoning, architecture reconstruction, trade-off decision, and rapid security-review add-on.

## Quick start

- **Complex research / architecture / comparison:** read `01` → `02` (relevant sections) → `03`.
- **Rapid security audit ("is this code safe", "where can my app be compromised"):** read `01` (§6 Evidence Model) + `02` (§9–§10 Security & Audit Protocol) + `03` (§22–§23). For a full repository audit, prefer `../core/` (Production Audit v2.0) or [`../redteam_crash_audit/`](../redteam_crash_audit/README.md).
- **Do not load for trivial questions:** see §21 in [03_quality_loops_and_examples.md](03_quality_loops_and_examples.md).

## File routing table

| File | Sections | Purpose | When to load |
| --- | --- | --- | --- |
| [01_core_reasoning_and_evidence.md](01_core_reasoning_and_evidence.md) | Metadata, §1–§6 | Mission, prompt intelligence & depth signals, output contract, complexity routing, deep research, evidence model | Always |
| [02_analysis_security_and_decisions.md](02_analysis_security_and_decisions.md) | §7–§15 | System analysis, architecture reconstruction, security/crypto, §10 security audit protocol, implementation reasoning, empirical verification, tool/RAG, decision matrix, prompt engineering | Task matches |
| [03_quality_loops_and_examples.md](03_quality_loops_and_examples.md) | §16–§24, Diagram, Activation | Self-critique, failure recovery, context/memory, output engineering, non-triggers, quality/final rules, worked examples, execution flowchart | Quality gate / calibration |

Original file (byte-for-byte backup): [../reference/research_reasoning_original.md](../reference/research_reasoning_original.md).

## Formatting cleanup notes

In the modular copies, only two syntax defects from the raw export were fixed without changing any rule or sentence:
1. Line 1 metadata was wrapped in valid YAML `---` frontmatter fences in [01_core_reasoning_and_evidence.md](01_core_reasoning_and_evidence.md).
2. The Universal Execution Chain flowchart was wrapped in a fenced ```` ```mermaid ```` block with proper line breaks in [03_quality_loops_and_examples.md](03_quality_loops_and_examples.md).

The raw unedited source is retained byte-for-byte at [../reference/research_reasoning_original.md](../reference/research_reasoning_original.md).

## Coexistence with Production Audit v2.0 & Red Team & Crash Audit

- Use this pack for **adaptive reasoning, deep research, architecture reconstruction, and trade-off decision matrices**.
- For formal codebase audits, use `../core/` (`production_audit.md`) or [`../redteam_crash_audit/`](../redteam_crash_audit/README.md) (`AUDIT_REPORT.md`) as the primary contract rather than §10's lightweight report format.
- Always respect `AUDIT_ONLY` and evidence-status rules when combining with another pack.
