# Reference implementation (reconstruction)

This is **new illustrative code**, recreated from the visible Python editor and lab output. It is not the original 861-byte agent.py from AI01. The original corrected source file was not provided. It retains the core design: Python standard library, fixed local Ollama endpoint, model tag, evidence input, draft prefix and output file. The synthetic input is newly authored based on the observed test scenario; it is not an original lab export.

The program has no command execution, tool-calling, or infrastructure modification function. This is not an authorization gate or a secure sandbox by itself: the LLM can still generate unsafe content. OS access controls, policy validation and human review are separate safeguards.

## Mock verification (no model or network necessary)

From this directory:

```bash
python3 -m unittest -v
```

The tests mock Ollama and validate request configuration, draft generation, file output and rejection of an invalid response. They do not replicate the six original AI security tests.

## Optional local demonstration

Only in an authorized isolated development environment with the specified model already installed, and the local API running:

```bash
python3 agent.py
```

This creates or overwrites reports/findings.txt within the reference directory. Use only the included synthetic evidence or separately authorized, sanitized evidence. Do not execute recommendations or connect to production systems. Set OS permissions separately; the repository does not install or configure a service account or firewall.
