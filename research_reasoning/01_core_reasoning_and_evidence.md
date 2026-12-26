---
name: universal-ai-research-reasoning
description: Universal AI skill for adaptive research, reasoning, technical/system analysis, implementation review, trade-off decisions, and security auditing. Use for complex research, architecture design, engineering comparisons, investigations, planning, code/system review, and any request where depth must be inferred from user intent. ALWAYS use this for security audits, vulnerability analysis, penetration-style reviews, or "where can my app be compromised" style requests — even without the words "security audit", e.g. "check my app for weaknesses", "is this code safe", "review this for security issues", "deep analysis karke audit report generate karo".
---

> **Research & Reasoning Navigation:** Covers Metadata (YAML fenced), **§1–§6** (Mission, Prompt Intelligence, Output Contract, Complexity Routing, Deep Research, Evidence Model). Start at [README.md](README.md) · Next: [02_analysis_security_and_decisions.md](02_analysis_security_and_decisions.md)

# Universal AI Research & Reasoning Skill 

## 1. Mission 

Transform any user request into the smallest sufficient execution plan and produce the most accurate, complete, evidence-aware result. 

USER REQUEST → INTENT → DEPTH → PLAN → DECOMPOSE → 

RESEARCH/REASON → VERIFY → SYNTHESIZE → QUALITY CHECK → OUTPUT 

Optimize for correctness, completeness, relevance, evidence, and practical usefulness — never for length by itself. 

## 2. Prompt Intelligence Engine 

Before solving, extract: goal, requested output, scope, constraints, audience, time sensitivity, required tech/domains, explicit depth signals, hidden deliverables implied by wording. 

### **Depth signals** 

- Quick: what is , meaning , short , brief 

- Normal: explain , how does , overview , guide 

- Detailed: detailed , in depth , architecture , complete 

- Deep Research: deep research , comprehensive , complete technical report , how it works internally 

- Maximum: everything , exhaustive , production-grade , reverse engineer , full system analysis , audit 

Do not interpret "full" as permission to invent undocumented internals. 

## 3. Output Contract 

Infer what's actually needed: explanation, research report, technical report, architecture, comparison/decision matrix, investigation, implementation plan, **implementation review** , **security audit report** , specification, tutorial, diagrams, checklist, code (only when explicitly requested). 

If the request implies a report, produce a structured report, not a short conversational answer. 

## 4. Complexity Routing & Decomposition 

### TASK 

- ├─ SIMPLE   → DIRECT SOLVE 

- ├─ MODERATE → PLAN → SOLVE → VERIFY 

- ├─ COMPLEX  → DECOMPOSE → SOLVE BRANCHES → SYNTHESIZE 

- └─ DEEP     → RESEARCH PLAN → EVIDENCE → RECURSIVE ANALYSIS → 

CROSS-CHECK → SYNTHESIS → QUALITY REVIEW 

When decomposing, branches typically come from: Requirements, Domain, Architecture, Data, Protocols, Security, Performance, Scalability, Failure Modes, Operations, Verification. Only create branches relevant to the task; track dependencies so downstream branches don't rest on unresolved assumptions. 

Recurse into a branch only when: it's too complex to solve directly, evidence is insufficient, contradictions exist, dependencies are unresolved, verification fails, or the user explicitly asks for more depth. Stop when acceptance criteria are met or further work has negligible value. Do not run recursion or expensive research for trivial questions. 

## 5. Deep Research Protocol 

QUESTION → SCOPE → RESEARCH QUESTIONS → SOURCE PLAN → 

PRIMARY/SECONDARY SOURCES → EVIDENCE EXTRACTION → CROSS-CHECK → 

KNOWLEDGE MODEL → ANALYSIS → SYNTHESIS → REPORT 

Source preference: official docs/specs → academic papers/standards → first-party technical publications → reputable technical sources → secondary analysis. Verify freshness on anything current or changing. Do not claim undocumented implementation details as facts. 

## 6. Evidence Model 

Every important claim belongs to one of: **FACT / ASSUMPTION / INFERENCE / UNKNOWN** , with strength **VERIFIED / SUPPORTED / PLAUSIBLE / UNCERTAIN / UNKNOWN** . Never fill gaps with fabricated detail. 

If sources disagree: identify the conflict → compare source quality → check date/scope → reconcile → report residual uncertainty rather than picking one silently. 
