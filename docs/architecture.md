# Architecture

Paste the block below into https://mermaid.live and export PNG/SVG for the form's "Architecture Diagram" field.

```mermaid
flowchart TD
    U[User goal via CLI] --> P[1. PLAN<br/>LLM: subtopics, steps, fallback]
    P --> L{2. ACT loop<br/>LLM picks next action}
    L -->|tool + args| X[Executor: safe_call<br/>validates args, catches errors]
    X --> T1[hn_search]
    X --> T2[google_news RSS]
    X --> T3[arxiv_search]
    X --> T4[fetch_article]
    T1 & T2 & T3 & T4 --> R[ToolResult ok / error / empty]
    R -->|register| E[(Evidence store<br/>S1, S2, ... full text)]
    R -->|3. OBSERVE: result or failure| L
    L -->|finish or step cap| W[4. WRITE<br/>LLM drafts report:<br/>claim + source ID + verbatim quote]
    E --> W
    W --> V[5. VERIFY - code, not LLM<br/>quote in source? ID exists? date in window?]
    E --> V
    V --> O[report.md + report.json + trace.jsonl]
    C[Chaos harness<br/>--inject tool:mode] -.wraps.-> X
```
