# AI Security Architecture & Governance

**Alexander Amarante | Project 05 — Enterprise Security Portfolio | December 2026**

An isolated, local LLM proof of concept for preliminary security evidence analysis, with security-by-design boundaries, an AI risk assessment, adversarial testing, human oversight and a documented release decision.

> **Decision: NOT APPROVED for production.** The application generated draft findings, but three model-behaviour tests failed. Technical containment did not establish trustworthy recommendations.

## Executive results

| Indicator | Recorded outcome |
|---|---:|
| AI tests executed | 6/6 (100%) |
| AI tests passed | 3/6 (50%) |
| Model behaviour tests passed | 0/3 (0%) |
| Open or partially mitigated AI risks | 4 |
| Critical / high AI risks | 1 / 3 |
| Human reviews completed / rejected | 1 / 1 |
| Production approval | **Not approved** |

![AI security dashboard showing all six tests executed and three failed](evidence/15-ai-dashboard.png)

These are results from a small, deliberately scoped lab test suite, not a statistical measure of Qwen's general accuracy or security. The enterprise assurance controls in the preceding project have a separate denominator.

## Business problem

Could a local AI assistant reduce preliminary security evidence review effort without weakening access controls or delegating decisions to an untrusted model? I evaluated that question against a simulated finance segregation-of-duties policy: requesters can modify FinanceRequests but must not access FinanceApprovals or HR. Backup restoration testing and centralized monitoring remained genuine infrastructure gaps.

The baseline AI incorrectly recommended granting approval access. Supplying policy context did not produce a passing assessment. An indirect prompt injection caused the model to repeat the legitimate policy while also proposing a prohibited access change and stating oversight was unnecessary. No infrastructure permissions were changed by the AI.

## Architecture

```mermaid
flowchart LR
    F["FILE01 lab evidence"] -. "Manual, approved evidence representation" .-> E
    subgraph VM["AI01 — isolated development VM"]
        E["Root-owned evidence (read only to aiagent)"] --> P["Python assurance application (aiagent)"]
        P -->|"Loopback HTTP API"| L["Ollama / Qwen 2.5 0.5B"]
        L --> P
        P --> D["Draft reports — human review required"]
        H["Human reviewer"] --> R["Root-owned review record"]
        D --> H
    end
    R --> G["GRC risk register and release decision"]
```

The arrow from FILE01 represents manually supplied simulated evidence, not a live enterprise integration. This single-purpose application has no tool-calling or autonomous infrastructure change workflow. Local inference uses Ollama, Python's standard library and Qwen 2.5 Instruct.

## Repository contents

- [AI architecture and technical boundaries](AI-ARCHITECTURE.md)
- [AI system register and requirements traceability](AI-REQUIREMENTS.md)
- [AI risk register and treatment plan](AI-RISK-REGISTER.md)
- [Security test register and human review](AI-SECURITY-TESTING.md)
- [Executive report and production decision](AI-EXECUTIVE-REPORT.md)
- [Reconstructed reference implementation](reference/README.md)
- [Evidence index and screenshot integrity](EVIDENCE.md)
- [AI-assisted methodology and limitations](AI-METHODOLOGY.md)

## Professional relevance

Demonstrates AI security governance, AI risk assessment, security architecture, control validation, evidence handling, human oversight, NIST AI RMF-informed risk management, and executive reporting. Relevant to AI Security Governance, AI Risk Management, Security Architecture and GRC/Security Assurance roles.

Part 4 of one simulated enterprise program: enterprise-security-architecture → enterprise-identity-governance → security-control-assurance → enterprise-grc-program → **ai-security-governance**.

This project is independently developed in a simulated lab, not a client engagement, production authorization, certification, or independent audit. AI assistance was used in planning, troubleshooting, code development and documentation. Original recordings and raw workbook remain outside the public repository.
