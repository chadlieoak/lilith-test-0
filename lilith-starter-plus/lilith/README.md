# Lilith Starter PLUS
Version: 0.1.0-alpha-plus.1756841301

This pack includes a **working First Flight** path:
- AutoShaper (free text → `plan`/`gap`)
- Planner (validates & writes plan)
- Quantum Mirror (dry-run sandbox writes to .lilith/tmp/mirror_sandbox/)
- Diff preview tool
- Example task/observation
- Selftest exercising the full loop
- One-liner scripts + GitHub Actions workflow

## Quickstart
```bash
python3 -m venv .venv && source .venv/bin/activate  # optional
python tests/selftest.py
./lilith.sh   # macOS/Linux
# or
./LilithSetup.ps1  # Windows PowerShell
```
