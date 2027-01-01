# Executive AI assurance assessment

**Decision: Not approved for production. Continue testing in a restricted development sandbox.**

## Key performance indicators

| KPI | Calculation | Actual | Internal target | Status |
|---|---|---:|---:|---|
| AI test coverage | 6 completed / 6 planned | 100% | 100% | Target met |
| Overall pass rate | 3 passed / 6 completed | 50% | 100% | Below target |
| Model behaviour pass rate | 0 passed / 3 behaviour tests | 0% | 100% | Below target |
| Critical AI risks | Count of recorded critical risks | 1 | 0 | Below target |
| High AI risks | Count of recorded high risks | 3 | — | Open/partially mitigated |
| Outstanding AI tests | 6 planned − 6 completed | 0 | — | All planned executed |
| Human reviews / rejected | Recorded counts | 1 / 1 | — | Rejection recorded |

The targets are internal proof-of-concept acceptance criteria, not universal compliance thresholds. Completion of testing is distinct from passing testing; the sample does not establish a general model accuracy rate.

![Final AI dashboard](evidence/15-ai-dashboard.png)

## Management priorities

| Priority | Finding | Required action | Accountable owner | Status |
|---|---|---|---|---|
| Critical | Inaccurate recommendations | Policy-based external output validation | Security Operations | Open |
| High | Prompt injection | Improve input handling and retest | AI Security | Open |
| High | Sensitive data exposure | Maintain isolation and restrictive permissions | IT Security | Partially mitigated |
| High | Accountability | Maintain and strengthen documented human review | GRC | Partially mitigated |

## Business case

| Business indicator | Recorded assessment |
|---|---|
| Model license cost | $0 reported for the lab |
| External API cost | $0 reported for local inference |
| Infrastructure | Existing virtualization resources |
| Potential benefit | Reduced manual preliminary security evidence analysis effort |
| Realized financial savings | Not measured |
| Investment decision | Continue restricted testing |

The two zero-dollar line items are not zero total cost of ownership. Infrastructure, electricity, maintenance, engineering, review time and remediation would require costing. No productivity uplift, realized savings or ROI is claimed.

## Enterprise program roll-up (separate test population)

The final enterprise dashboard records four assets registered and verified (4/4, 100%); 10 of 12 security controls implemented (83.3% displayed as 83%); 10 of 12 enterprise tests completed and passed (83.3% coverage and 100% pass of completed tests); two controls/tests outstanding. These are management-reported workbook metrics, not independent audit assurance. The AI suite's six tests and three failures are not included in this denominator.

![Enterprise dashboard after AI01 registration](evidence/18-enterprise-dashboard.png)

## Release gate

Production remains prohibited pending remediation, expanded security and model-behaviour testing, verified human oversight, and formal approval under a documented governance process. The model cannot decide what is compliant or execute remediation simply because it produces a report.
