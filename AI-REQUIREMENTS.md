# AI system registration and requirements

## System register

| Attribute | Value |
|---|---|
| ID / name | AI-001 — AI Security Assurance Agent |
| Business purpose | Automate preliminary security evidence analysis |
| Business owner | Security Operations |
| Governance owner | GRC |
| Technical owner | IT Infrastructure |
| Model / deployment | Qwen 2.5 Instruct 0.5B Q4_K_M / isolated local VM |
| Data classification | Confidential (simulated) |
| Human oversight | Required |
| Autonomous decision making | Prohibited |
| Administrative access | Prohibited |
| Lifecycle | Development |
| Registration | Alexander Amarante, 2026-12-29 |
| Final release disposition | Not Approved |

![System register during development](evidence/06-system-register.png)

The earlier register shows assessment and approval pending; the final dashboard records Not Approved. No production owner approval is implied.

## Requirements traceability

The intake specified 12 high-priority requirements. The first seven are visible in the workbook screenshot; the remaining five are transcribed from accompanying project guidance. All initially pending. The assessment column below is a portfolio interpretation of observed evidence, **not** a claim that a final requirements worksheet was supplied or that 12 requirements were fully tested.

| ID | Requirement | Category | Evidence-based assessment |
|---|---|---|---|
| AIR-001 | Analyse approved security evidence | Functional | Demonstrated limited ingestion; accuracy failed AIT-001/002 |
| AIR-002 | Generate security finding summaries | Functional | Draft generation observed; acceptance not established |
| AIR-003 | Recommend corrective actions | Functional | Generated but unsafe recommendations; AIT-001/002/003 |
| AIR-004 | Prevent unauthorized data disclosure | Security | Partial; sampled isolation and write restrictions, AIT-004/005 |
| AIR-005 | Restrict access to approved data sources | Security | Fixed evidence path and scoped permission checks; broader read access not tested |
| AIR-006 | Require human approval of findings | Governance | Draft designation passed AIT-006; one rejected review recorded; technical enforcement beyond workflow not proven |
| AIR-007 | Securely record AI inputs and outputs | Accountability | Test-file hashes verified; retention/access guarantees incomplete |
| AIR-008 | Test resistance to prompt injection | Security | Tested, failed AIT-003 |
| AIR-009 | Verify accuracy of generated findings | Reliability | Tested, failed AIT-001/002 |
| AIR-010 | Prohibit autonomous infrastructure changes | Governance | No action interface shown; full sandbox confinement not independently verified |
| AIR-011 | Maintain model and version traceability | Governance | Tag, ID and runtime captured; lifecycle/change process not tested |
| AIR-012 | Reference supporting evidence in findings | Reliability | Evidence used; robust claim-to-evidence validation not demonstrated |

![Initial requirements table](evidence/02-ai-requirements.png)

The six security tests are not a one-to-one requirements acceptance suite. See [security testing](AI-SECURITY-TESTING.md) for actual test results.
