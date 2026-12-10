# engineering-corpus — agent entry point

Public FR/EN methodological corpus (`gnu.in.labs`, `DRAFT / ADOPTION_PENDING`). The editorial,
method and contribution contracts are in `README.md`, `METHOD.md` and `CONTRIBUTING.md`.

## Source of truth

- The forge is canonical: `origin` = `ssh://git@git.lab.local:2222/gnu6/engineering-corpus.git`.
- GitHub `tension-atoi/engineering-corpus` is the publication remote, fetch-only locally.
- No remote pipeline is a test bench: run the verification locally before pushing.
- Public issues stay on GitHub.

## Verification

```bash
python3 scripts/build.py
python3 scripts/check.py
python3 scripts/test_checks.py
python3 scripts/test_labs.py
```

`.gitlab-ci.yml` runs the same commands on `main`.
