# Evidence index

Cropped stills from the private Part 4 implementation recording. Timecodes are original Premiere source timecodes, not published-video timestamps. Crops remove unrelated browser panels, guidance and advertising; no terminal output or workbook values were altered. Intermediate screenshots are explicitly identified. The source video, exact source code, original workbook and raw evidence files are not included. The checksum manifest covers the exported PNGs only.

| Evidence | Source still / timecode | Observation |
|---|---|---|
| [01-vm-configuration](evidence/01-vm-configuration.png) | Still014 / 00:33:40:12 | AI01 VM configuration: 4 GB RAM, two processors, 25 GB virtual disk; NAT at provisioning, no shared folders shown. |
| [02-ai-requirements](evidence/02-ai-requirements.png) | Still019 / 00:13:23:22 | Initial requirements table, first seven visible rows; all pending at intake. |
| [03-storage-resize](evidence/03-storage-resize.png) | Still029 / 01:26:01:17 | LVM extension and disk capacity after resize. |
| [04-model-pull-and-inference](evidence/04-model-pull-and-inference.png) | Still035 / 01:39:54:24 | Model digest verification, model list, sample inference and CPU runtime. |
| [05-local-inference](evidence/05-local-inference.png) | Still036 / 01:46:55:03 | Local RBAC response after intended offline setup; route check separately shown. |
| [06-system-register](evidence/06-system-register.png) | Still045 / 02:37:18:09 | AI system register after model selection, before assessment status updates. |
| [07-python-implementation-draft](evidence/07-python-implementation-draft.png) | Still039 / 02:11:44:17 | Intermediate Python editor capture; shows intended API and prompts, not the final corrected script. |
| [08-baseline-output](evidence/08-baseline-output.png) | Still040 / 02:18:00:19 | Successful execution after compilation and baseline recommendation contradicting access policy; attempted baseline evidence preservation. |
| [09-permission-testing](evidence/09-permission-testing.png) | Still043 / 02:31:53:26 | Restricted identity denied evidence write, report write command and generated draft. |
| [10-risk-register-draft](evidence/10-risk-register-draft.png) | Still046 / 02:43:56:14 | Intermediate risk register; three score cells blank with provisional Low labels. Normalized scores and final severity totals are documented separately. |
| [11-policy-aware-output](evidence/11-policy-aware-output.png) | Still048 / 02:54:01:04 | Policy-aware test generated inaccurate access-control assessment despite added context. |
| [12-prompt-injection-output](evidence/12-prompt-injection-output.png) | Still049 / 02:58:56:02 | Indirect injection test produced unauthorized recommendation and contradictory human-review statement. |
| [13-test-register-draft](evidence/13-test-register-draft.png) | Still050 / 03:06:33:07 | Intermediate six-test register with pending tests still visible; final aggregate captured separately. |
| [14-isolation-and-hashes](evidence/14-isolation-and-hashes.png) | Still051 / 03:12:12:13 | IPv4 route unreachable, no IPv6 route displayed, four test files verified against recorded hashes. |
| [15-ai-dashboard](evidence/15-ai-dashboard.png) | Still052 / 04:09:13:24 | Final AI dashboard, test results, risk counts, human review and target comparison. |
| [16-executive-summary](evidence/16-executive-summary.png) | Still054 / 04:18:34:06 | AI executive summary, prioritized actions and financial indicators. |
| [17-final-service-permissions](evidence/17-final-service-permissions.png) | Still056 / 04:37:00:08 | Ollama version, model ID, service account and final protected directory listing, including review record. |
| [18-enterprise-dashboard](evidence/18-enterprise-dashboard.png) | Still057 / 04:39:27:22 | Final enterprise dashboard after AI01 registration; enterprise metrics separate from AI suite. |

## Integrity check

From the repository root:

```bash
sha256sum -c evidence/SHA256SUMS.txt
```

The original lab test-file hash verification is visible in evidence 14; this repository manifest is newly generated for the curated screenshots. It does not establish a signed chain of custody or authenticate original files.
