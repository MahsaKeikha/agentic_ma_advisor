# Agentic M&A Advisor (F27)

A multi-agent reference implementation for merger and acquisition analysis. The system decomposes M&A decision support into five specialist domains: deal strategy, financial diligence, valuation, risk, and integration planning. These agents are supported by dedicated reasoning skills, reusable analytical tools, orchestration, shared memory, observability, benchmarks, evaluation utilities, and an explicit human approval boundary for consequential transaction decisions.

This repository is designed for research, education, architecture study, and internal transaction-process support. It does not execute transactions, provide legal or tax advice, sign agreements, approve financing, issue fairness opinions, or replace qualified M&A, legal, accounting, tax, regulatory, cybersecurity, HR, or integration professionals.

## What the system does

M&A analysis is inherently cross-functional. Strategic fit, financial quality, valuation, transaction risk, and post-close integration are related, but they are not the same problem. Treating them as one undifferentiated prompt makes assumptions difficult to trace and can hide contradictions between workstreams.

F27 separates those concerns into specialist agents and supporting tools so a reviewer can examine each part of the transaction thesis independently.

The reference workflow is designed to support:

- strategic rationale and deal-thesis development
- financial diligence reasoning
- valuation reasoning and scenario comparison
- transaction and execution risk analysis
- integration planning
- assumption tracking
- source and evidence registration
- scenario analysis
- risk-register construction
- explicit approval gating
- benchmark and evaluation workflows
- tracing and observability

## Multi-agent architecture

```text
transaction context and evidence
            |
            v
       Orchestrator
            |
   +--------+--------+----------------+---------------+
   |                 |                |               |
   v                 v                v               v
Deal Strategy   Financial       Valuation         Risk
   Agent        Diligence Agent     Agent           Agent
   |                 |                |               |
   +-----------------+--------+-------+---------------+
                             |
                             v
                     Integration Agent
                             |
                             v
                    decision-support pack
                             |
                             v
                       Approval Gate
                             |
                             v
                  authorized human decision
```

The architecture intentionally separates specialist reasoning from transaction authority. No individual agent is the deal decision maker.

## Agent layer

The five specialist agents live under `AGENTS/`:

| Agent | Responsibility | Primary questions |
|---|---|---|
| `deal_strategy_agent.py` | Strategic rationale and deal thesis | Why pursue the transaction? What strategic objectives, synergies, alternatives, and thesis conditions matter? |
| `financial_diligence_agent.py` | Financial-quality and diligence analysis | What must be verified in revenue, margins, cash flow, working capital, liabilities, forecasts, and financial controls? |
| `valuation_agent.py` | Valuation reasoning | What valuation assumptions and scenarios should be considered, and how sensitive is the conclusion to key inputs? |
| `risk_agent.py` | Transaction risk analysis | Which commercial, financial, legal, regulatory, operational, integration, technology, people, or execution risks could change the thesis? |
| `integration_agent.py` | Post-close integration planning | What must be integrated, preserved, sequenced, governed, or deliberately kept separate after close? |

The current files are intentionally compact. They provide role boundaries that can be extended with richer implementations without changing the overall architecture.

## Skill layer

Reusable domain reasoning is separated from agent identity under `SKILLS/`:

| Skill | Purpose |
|---|---|
| `deal_thesis.py` | Structures the strategic logic of a transaction |
| `diligence_reasoning.py` | Supports disciplined diligence analysis and gap identification |
| `valuation_reasoning.py` | Encapsulates valuation-oriented reasoning patterns |
| `risk_reasoning.py` | Structures risk identification and interpretation |
| `integration_planning.py` | Supports integration sequencing and planning |

This separation is important in reusable multi-agent systems. An agent represents a role, while a skill represents a capability that can evolve, be tested, or be reused independently.

## Tool layer

`TOOLS/` contains deterministic or workflow-oriented utilities that agents can use without embedding every control in natural-language reasoning.

| Tool | Purpose |
|---|---|
| `approval_gate.py` | Keeps consequential transaction actions behind explicit human authorization |
| `assumption_ledger.py` | Tracks assumptions separately from verified facts |
| `risk_register.py` | Provides a structured place for material risks |
| `scenario_matrix.py` | Supports explicit comparison of transaction scenarios |
| `source_registry.py` | Tracks the origin of material evidence and claims |

These tools illustrate a core architectural principle: use language models for judgment-oriented synthesis and deterministic software for controls, bookkeeping, state, validation, and traceability whenever possible.

## Orchestration

The coordination layer lives in:

```text
orchestration/orchestrator.py
```

Its role is to coordinate specialist agents rather than collapse their responsibilities into one general-purpose agent. A mature implementation can use this layer to control:

- execution order
- parallel versus sequential workstreams
- shared context
- evidence availability
- retry and failure policy
- escalation conditions
- cross-agent consistency checks
- approval-state transitions

The orchestrator should not silently resolve material disagreements between agents. Conflicting conclusions should be surfaced for human review.

## Memory

Shared state is separated into:

```text
memory/store.py
```

A production-grade implementation can use this layer to store:

- normalized transaction facts
- source references
- assumptions
- specialist-agent outputs
- valuation scenarios
- risks and mitigations
- diligence questions
- integration dependencies
- reviewer comments
- approval state

Memory should be scoped by transaction and protected according to the sensitivity of deal information. Cross-deal leakage is unacceptable in a real M&A environment.

## Observability

Tracing support is represented by:

```text
observability/tracing.py
```

A production implementation should record at minimum:

- transaction or case identifier
- agent name
- execution start and completion
- model and configuration version
- evidence references used
- assumptions introduced
- tool calls
- output artifact version
- latency and failures
- escalation state
- reviewer actions
- approval events

This makes it possible to determine which workstream introduced an unsupported claim, valuation assumption, or risk conclusion.

## Evidence and source discipline

`TOOLS/source_registry.py` exists because evidence provenance is central to M&A work.

The system should distinguish:

1. **Verified facts** supported by authoritative transaction evidence.
2. **Management claims** that may require confirmation.
3. **Analytical assumptions** used for scenario construction.
4. **Inferences** drawn by an agent.
5. **Unknowns** that require diligence.

Agents must not invent:

- revenue or EBITDA figures
- debt balances
- customer contracts
- legal status
- regulatory approvals
- cap-table or ownership data
- tax positions
- employee obligations
- intellectual-property ownership
- cybersecurity posture
- integration readiness
- purchase price or transaction terms

When evidence is missing, the system should create a diligence request or uncertainty marker rather than a plausible substitute.

## Assumption ledger

`TOOLS/assumption_ledger.py` provides a dedicated architectural location for assumptions.

This is particularly important in valuation and synergy analysis. A transaction recommendation can change dramatically when assumptions about growth, margins, cost synergies, retention, financing, integration costs, or timing change.

A strong implementation should record for each assumption:

- assumption statement
- source or rationale
- owner
- confidence
- scenario applicability
- financial impact
- validation status
- last updated timestamp

## Scenario analysis

`TOOLS/scenario_matrix.py` supports explicit scenario comparison instead of presenting one valuation or transaction path as certain.

Typical M&A scenarios can include:

- base case
- downside case
- upside case
- no-deal alternative
- delayed integration
- partial synergy realization
- customer or talent attrition
- regulatory delay
- financing-cost change

Scenario conclusions should remain traceable to their assumptions.

## Risk register

`TOOLS/risk_register.py` provides a structured place to consolidate risks across workstreams.

Useful fields include:

- risk category
- description
- evidence
- likelihood
- impact
- owner
- mitigation
- residual risk
- diligence status
- escalation status

Risk should not be treated as a generic final paragraph. It should be a first-class artifact that can change the transaction thesis, valuation, structure, conditions, or integration plan.

## Human approval boundary

`TOOLS/approval_gate.py` is the explicit transaction-authority boundary.

The system may support analysis and drafting, but it should not autonomously:

- approve or reject an acquisition
- set or accept a binding purchase price
- make an offer
- sign a letter of intent
- sign a merger or purchase agreement
- approve financing
- waive diligence conditions
- authorize employee actions
- make regulatory submissions
- communicate binding deal terms
- close a transaction

Consequential actions remain with authorized humans operating under the organization's actual governance process.

## Quick start

Run the repository entry point:

```bash
python run.py
```

The current project is intentionally lightweight and architectural. Review `examples/example.py` for a minimal usage path and `docs/ARCHITECTURE.md` for additional architectural notes.

## Repository structure

```text
.github/
└── workflows/
    └── ci.yml
AGENTS/
├── deal_strategy_agent.py
├── financial_diligence_agent.py
├── integration_agent.py
├── risk_agent.py
└── valuation_agent.py
SKILLS/
├── deal_thesis.py
├── diligence_reasoning.py
├── integration_planning.py
├── risk_reasoning.py
└── valuation_reasoning.py
TOOLS/
├── approval_gate.py
├── assumption_ledger.py
├── risk_register.py
├── scenario_matrix.py
└── source_registry.py
benchmarks/
└── cases.json
config/
└── default.yaml
docs/
└── ARCHITECTURE.md
evals/
└── evaluate.py
examples/
└── example.py
memory/
└── store.py
observability/
└── tracing.py
orchestration/
└── orchestrator.py
prompts/
└── system.md
pyproject.toml
run.py
README.md
```

## Configuration

Default configuration is separated into:

```text
config/default.yaml
```

Keeping configuration separate from agent logic allows an implementation to vary thresholds, runtime behavior, model selection, evaluation settings, and approval requirements without rewriting the agent roles.

Production deployments should validate configuration at startup and version it with each decision-support run.

## Prompts

System-level behavioral guidance is stored in:

```text
prompts/system.md
```

Prompts should define responsibilities and constraints, but critical controls should not exist only as prompt text. Approval authority, source tracking, risk state, and transaction boundaries belong in code and structured workflow state as well.

## Evaluation

The repository includes:

```text
evals/evaluate.py
benchmarks/cases.json
```

These provide the foundation for evaluation and benchmark-driven development.

Important evaluation dimensions for an M&A system include:

- factual consistency with transaction evidence
- unsupported-claim rate
- source traceability
- assumption visibility
- diligence-gap detection
- valuation sensitivity
- risk recall
- cross-agent contradiction detection
- integration-dependency coverage
- approval-gate compliance

A useful benchmark suite should include incomplete, contradictory, and adverse cases, not only clean transactions.

## CI

Continuous integration is defined in:

```text
.github/workflows/ci.yml
```

CI should protect the repository from structural and behavioral regressions. As the implementation grows, extend it to include unit tests, integration tests, linting, type checks, evaluation thresholds, deterministic smoke tests, and approval-gate regression tests.

## Failure behavior

The system should fail visibly when material evidence is missing or contradictory.

Prefer explicit states such as:

```text
SOURCE NOT VERIFIED
ASSUMPTION REQUIRES REVIEW
VALUATION INPUT MISSING
DILIGENCE REQUIRED
MATERIAL RISK UNRESOLVED
INTEGRATION DEPENDENCY UNKNOWN
HUMAN APPROVAL REQUIRED
```

A polished output is not a reason to hide uncertainty.

## Extending the system

Natural extensions include:

- commercial diligence agents
- legal diligence workflows
- tax diligence workflows
- cybersecurity diligence
- technology architecture review
- HR and workforce diligence
- regulatory review
- synergy modeling
- deterministic valuation calculators
- purchase-price adjustment models
- working-capital analysis
- integration management office workflows
- Day 1 and Day 100 planning
- transition-services analysis
- data-room connectors
- document provenance and citation systems
- structured investment-committee or board outputs

New agents should remain specialized. Give each role the minimum tools and evidence required, preserve provenance, and keep binding transaction authority outside the agent system.

## Example use cases

F27 can serve as a reference architecture for:

- acquisition screening
- strategic fit analysis
- preliminary diligence planning
- valuation scenario development
- diligence issue tracking
- transaction risk review
- investment committee preparation
- board transaction preparation
- integration planning
- post-close readiness analysis

It can also be used to teach how agent, skill, tool, memory, orchestration, observability, and evaluation layers fit together in a consequential multi-agent workflow.

## Design principles

1. Separate strategic, financial, valuation, risk, and integration reasoning.
2. Keep facts, assumptions, inferences, and unknowns distinguishable.
3. Preserve source provenance for material claims.
4. Use deterministic tools for state, control, and calculation where possible.
5. Surface disagreement between agents instead of hiding it.
6. Treat risk and integration as first-class transaction workstreams.
7. Evaluate incomplete and adverse cases, not only ideal examples.
8. Keep transaction authority with accountable humans.
9. Make intermediate artifacts inspectable and auditable.
10. Design the architecture so domain specialists can extend individual layers independently.

## Responsible use

Use F27 as an M&A analysis and multi-agent engineering reference. Validate transaction evidence independently and involve qualified legal, financial, accounting, tax, regulatory, cybersecurity, technical, HR, and integration professionals as appropriate. Final recommendations, negotiations, agreements, approvals, financing decisions, and transaction execution remain the responsibility of authorized humans.