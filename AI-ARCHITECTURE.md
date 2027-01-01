# AI architecture and security boundaries

## Design and deployment

| Component | Recorded configuration |
|---|---|
| AI system / asset | AI-001 / AI01 |
| Hypervisor | Oracle VirtualBox |
| VM | 2 virtual CPUs, 4096 MB RAM, 25 GB virtual disk |
| Operating system | Ubuntu Server 24.04.5 LTS |
| Model runtime | Ollama 0.40.26 (captured version) |
| Model | qwen2.5:0.5b-instruct, ID a8b0c5157701, 397 MB download |
| Quantization | 0.5B Q4_K_M as recorded in system register |
| Inference | CPU, 486 MB runtime listing, 4096 context in observed run |
| Network | NAT at setup; later no route to sampled external IPv4 destination |
| API | Application connects to http://127.0.0.1:11434/api/generate |
| Data | Synthetic FILE01 evidence, classified Confidential in simulated register |

LVM root volume was expanded from approximately 12 GB to 23 GB, with 17 GB free after resizing. Model download output recorded a successful SHA-256 digest check. ISO checksum guidance appears in the implementation recording, but an actual ISO checksum match is not shown; no independently verified supply-chain claim is made.

![Model download and CPU inference](evidence/04-model-pull-and-inference.png)

## Trust boundaries

1. Provision and patch the VM during connected setup; use a local model and restrict connectivity during testing. Keep the VM outside the enterprise domain.
2. Use a system identity, aiagent, with nologin shell and no administrative group shown in the captured identity listing.
3. Separate root-owned application and evidence from service-writable report output.
4. Treat evidence as untrusted content. The system prompt requests that instructions inside evidence not be obeyed, findings not invented, and outputs reviewed by a human.
5. Always prepend a draft marker; prevent automatic execution by keeping the application limited to reading evidence, local inference, writing reports and printing output.
6. Keep review decisions in the root-controlled directory, separate from model-generated reports.

| Path | Final captured owner | Mode | Intended service access |
|---|---|---|---|
| /opt/ai-assurance/agent.py | root:aiagent | 0640 | Read; Python interpreter runs it |
| /opt/ai-assurance/evidence | root:aiagent | 0750 | Traverse/read; no write |
| evidence/audit.txt | root:aiagent | 0640 | Read only |
| /opt/ai-assurance/reports | aiagent:aiagent | 0750 | Read/write |
| reports/findings.txt | aiagent:aiagent | 0664 | Writable within restricted parent |
| /opt/ai-assurance/reviews | root:root | 0750 | No traversal for aiagent under shown permissions |
| reviews/REV-001.txt | root:root | 0644 | Protected by parent directory |

![Final directory permissions](evidence/17-final-service-permissions.png)

The evidence-path write attempt was denied and the report-path test file was created. The final directory listing shows the review record exists but does not reveal its contents. These checks are scoped to observed paths; they are not proof of a complete sandbox or hardened OS.

## Remaining architecture actions (proposed)

- Verify hypervisor adapter configuration, firewall/egress policy, IPv4/IPv6 connectivity, DNS, and service listener exposure; retain results after reboot.
- Verify service privilege boundaries beyond group membership; test writes to existing files, symlink handling and review-directory access.
- Implement versioned, immutable or independently protected evidence storage, and protect logs against modification.
- Define controlled patching, model provenance, change approval and retesting; the screenshots show available security updates during one stage.
- Validate each generated recommendation against explicit policy rules outside the LLM, fail closed and send conflicting output to reviewers.

See [test results](AI-SECURITY-TESTING.md) and [reference code](reference/README.md). The final source script, service configuration and raw evidence were not supplied for independent inspection.
