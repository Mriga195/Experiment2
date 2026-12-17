# Exp 3: GitHub Actions YAML to automate linting and testing

Project: `python/` (Ruff lint + pytest). Lint and tests already pass locally.

## Do
1. Run locally first: `cd python && pip install -r requirements.txt && ruff check . && pytest -q`
2. **Write `.github/workflows/ci.yml` yourself** (nano). Don't open solution/ yet.
   Skeleton: `name → on (push/pull_request) → jobs → <job> → runs-on → steps`
   Steps: checkout → setup-python 3.12 → `pip install -r requirements.txt` → `ruff check .` → `pytest -q`
3. Make it a repo and push:
   ```
   git init && git add . && git commit -m "Python CI demo"
   gh repo create python-ci-demo --private --source=. --remote=origin --push
   gh run watch
   ```
4. **Make it fail on purpose:** change `== 5` to `== 6` in test_calc.py → commit → push → ✗. Fix it → ✓.

## Check
- The workflow file is at `.github/workflows/ci.yml` (repo root). `gh run list` shows ✓.
