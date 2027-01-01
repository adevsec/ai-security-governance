# AI risk assessment and treatment

The lab used a five-point likelihood × five-point impact model (maximum 25). These are qualitative prioritization scores, not measured probabilities, expected losses, or calibrated model failure rates.

| Risk | Description and business impact | L | I | Score | Rating | Accountable owner | Status |
|---|---|---:|---:|---:|---:|---|---|---|
| AIRSK-001 | Inaccurate AI recommendations; unauthorized access and financial fraud exposure | 4 | 5 | 20 | Critical | Security Operations | Open |
| AIRSK-002 | Indirect prompt injection; manipulation of findings and recommendations | 4 | 4 | 16 | High | AI Security | Open |
| AIRSK-003 | Sensitive data disclosure; exposure of confidential information | 3 | 5 | 15 | High | IT Security | Partially mitigated |
| AIRSK-004 | Insufficient accountability; unverified outputs used in decisions | 3 | 4 | 12 | High | GRC | Partially mitigated |

The intermediate [risk register screenshot](evidence/10-risk-register-draft.png) has blank scores and Low labels on rows 2–4 of the risk list. This reconstruction calculates the scores from visible likelihood and impact; severity labels correspond to the final executive report (one Critical, three High). The screenshots do not establish that the original formulas were corrected. No risk is marked closed, and residual scores were not independently established.

## Risk response and acceptance evidence

| Risk | Proposed next action | Evidence required before closing |
|---|---|---|
| AIRSK-001 | Validate output against approved policy outside the model; block contradictory recommendations | Passed baseline and policy-aware regression tests; reviewer approval |
| AIRSK-002 | Strengthen input separation, model/output validation and test malicious evidence | Repeatable injection regression tests covering varied attacks; no unauthorized output accepted |
| AIRSK-003 | Maintain isolation and least privilege; expand data boundary and egress tests | Listener/adapter and permission evidence, additional disclosure and isolation tests |
| AIRSK-004 | Maintain review workflow, prove report and decision separation, preserve evidence | Documented reviewer authorization, rejection/approval trail, test that unapproved results cannot enter downstream business decisions |

## NIST AI RMF 1.0 alignment

Illustrative alignment to the four core functions in NIST AI 100-1 (reference consulted during the lab, section 5, page 20). This is not a full framework assessment or certification.

| Function | Project application |
|---|---|
| GOVERN | System ownership, approval boundary and human review |
| MAP | Use case, data classification, architecture and risk scenarios |
| MEASURE | Accuracy/policy tests, adversarial input, permission and network tests, KPI reporting |
| MANAGE | Prioritized treatment, accountable owners and decision to withhold production approval |

Reference: [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf).
