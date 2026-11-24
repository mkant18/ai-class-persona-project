# AI Outcomes — project process map

Evaluation artifact, 2026-11-17. Graphical representation of intent, actors, process
and current operational state. Companion to `AGENTS.md`, `docs/project-brief.md`,
`docs/chambers.md` and `docs/agent-infrastructure.md`. Diagrams are Mermaid; view in
any Mermaid renderer (VS Code, GitHub, mermaid.live).

## 1. Intent and governance

```mermaid
flowchart TB
    M["Michael — sole author<br/>owns question, synthesis, conclusions,<br/>persona adoption, all overrides"]
    Q["Research question (chamber01, frozen)<br/>2027 hiring at large U.S. firms"]
    RB["Research brief + method<br/>AI Outcomes through 2035 / 2030 checkpoint<br/>hypothesis: verification & responsibility allocation<br/>explains futures better than capability alone"]
    GB["GitBook = primary process reference<br/>Notion = required archival mirror<br/>repo process/ = GitBook source"]
    M --> Q
    M --> RB
    RB --> HD
    Q --> CS
    M -.->|"authorizes each case,<br/>adjudicates abstention,<br/>verifies every retained claim"| HD

    subgraph OUT["Research output (the point of the project)"]
        HD["Human disposition gate<br/>every retained factual/legal claim checked<br/>against source: retain / revise / reject"]
        MS["Manuscript + scenario comparisons<br/>2030/2035, methods appendix"]
        HD --> MS
    end

    subgraph GOV["Standing governance facts"]
        NINE["Nine adopted v0.1 personas<br/>panel = jury, odd count, clerks don't vote"]
        UNRES["Unresolved: writer roles, writer/jury exposure,<br/>panel additions (9→11 proposal)"]
    end
    GOV -.-> CS
```

## 2. Chamber case pipeline (per case)

```mermaid
flowchart LR
    Q0["Michael's exact question<br/>+ scope"] --> FZ["Freeze case manifest<br/>roster/order, source packet,<br/>clerk assignments, budgets,<br/>ballot & tie rules"]
    FZ --> CL["Clerk research phase<br/>2 clerks/justice (support + challenge)<br/>coordinator runs academic-research-suite<br/>common packet R01–R15, public docket"]
    CL --> IN["Independent initial submissions<br/>each justice: own chamber,<br/>sees only question + packet + own card<br/>(blind; broker-enforced)"]
    IN --> MEM["Chamber memoranda<br/>justice + own clerks' notes only"]
    MEM --> HB["Public hearing — MAIN_Chamber<br/>3 simultaneous rounds<br/>(position → rebuttal → final)<br/>frozen transcript per round"]
    HB --> CD["Immutable answer candidates<br/>sealed until all contribute"]
    CD --> RB2["Independent rubric reviews<br/>retain/revise/reject + dissent<br/>(kept separate from ballots)"]
    RB2 --> VT["Sealed ballots<br/>strict majority of full roster<br/>abstention needs Michael's ruling"]
    VT --> TALLY{"Majority?"}
    TALLY -->|"yes"| WA["Winning author selected<br/>from winning-answer voters"]
    WA --> BR["Winning brief + 8 separate<br/>concurrence/dissent briefs<br/>no bare joins"]
    TALLY -->|"no — deadlock"| DD["Deadlock recorded<br/>all ballots + briefs published<br/>case returns to Michael"]
    BR --> ARC["Archive: exact prompts, outputs,<br/>journals, ballots, receipts<br/>process/ + Notion + GitBook<br/>(3 tracked separately)"]
    DD --> ARC
    ARC --> OUT2["Human disposition gate<br/>(diagram 1)"]
```

## 3. Infrastructure stack and current state

```mermaid
flowchart TB
    subgraph TRUSTED["Trusted coordinator process (this machine)"]
        COORD["Coordinator agent<br/>(Cursor / Codex / Claude — host axis)<br/>prepares packets, runs research, files records"]
        FORUM["Broker: Forum + BrokerRuntime<br/>durable JSONL intents/outcomes, fsync,<br/>replay, exclusive lock, session capabilities<br/>enforces phases, sealing, ballots, briefs"]
        GW["Inference gateway (trusted host)<br/>native Codex/ChatGPT or Pi OAuth route<br/>frozen stage packets in, final text out"]
        COMP["Offline agent operator<br/>persona_agents + supervisor + registry<br/>135 declared stages, deterministic,<br/>no credentials/inference"]
        COORD --> FORUM
        COORD --> COMP
        COMP -.->|"adapter contract (fake routes only)"| GW
    end

    subgraph WORKER["Worker boundary (per stage)"]
        RELAY["Docker container relay<br/>UID 65534, noexec scratch, no network,<br/>packet relay only — no inference inside"]
    end
    RELAY <--> GW

    subgraph ACTORS["Participants (fresh context each stage, no tools)"]
        J["9 justices<br/>(adopted v0.1 cards)"]
        C["18 clerks<br/>(2 per justice, non-voting)"]
    end
    J & C --> RELAY

    subgraph CURRENT["Current operational state — 2026-11-17"]
        S1["✔ 227-test suite: all pass,<br/>4 Docker skips (engine off, auto-skip)"]
        S2["✔ Offline agent chamber runs end-to-end<br/>(main / abstention / deadlock scenarios)"]
        S3["✔ chamber01 completed (non-secure):<br/>4–2–2–1 deadlock, 9 briefs archived"]
        S4["✖ Docker engine currently unavailable"]
        S5["✖ Secure admission BLOCKED (fail-closed)<br/>gateway confinement + native tool-removal<br/>evidence incomplete"]
        S6["✖ No live provider execution;<br/>OpenRouter/Claude adapters unqualified"]
        S7["◌ Filing: Notion read-back / GitBook repo /<br/>live rendering tracked separately; some pending"]
        S8["◌ Human claim verification → manuscript: not started"]
    end
```

## 4. How to read this project in one line

**Michael asks a legal-futures question → a brokered, blind, nine-persona jury argues it
in staged rounds and votes → a durable, replayable Python stack enforces the protocol →
everything is archived to three destinations → but nothing becomes a manuscript finding
until Michael personally verifies every retained claim against its source.**

The project's central tension (2026-11-17): infrastructure and process discipline are
far ahead of research output — secure isolation is blocked, live model execution is
unqualified, and the human-disposition/manuscript stage has not yet begun.
