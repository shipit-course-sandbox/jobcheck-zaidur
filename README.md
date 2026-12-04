# JobCheck

[![CI](https://github.com/shipit-course-sandbox/jobcheck-zaidur/actions/workflows/ci.yml/badge.svg)](https://github.com/shipit-course-sandbox/jobcheck-zaidur/actions/workflows/ci.yml)
[![CD](https://github.com/shipit-course-sandbox/jobcheck-zaidur/actions/workflows/cd.yml/badge.svg)](https://github.com/shipit-course-sandbox/jobcheck-zaidur/actions/workflows/cd.yml)

JobCheck is a small machine-learning project that flags job listings that look fraudulent.
It reads the text of a listing (title, company profile, description, requirements, benefits) and estimates how likely
it is to be a scam.

- **Model:** TF-IDF features (single words and word pairs) and logistic regression.
- **Data:** `data/jobs_sample.csv`, 4,000 listings from the public EMSCAD dataset ("Real or Fake Job Posting"), about
  5% of them fraudulent. The text fields are shortened to keep the file small.
- **Headline metric:** F1 on the fraudulent class. Accuracy is misleading here: always answering "real" already scores
  about 95%.

## How to run it

```bash
pip install -r requirements.txt
python -m pytest             # run the tests
python -m src.train          # train the model
python -m src.evaluate       # print the metrics
```

All settings live in `config.yaml`. Questions? Open an issue on GitHub.

## Project layout

| Path | What it is |
|---|---|
| `config.yaml` | All settings: data, model, report, quality gate |
| `src/preprocess.py` | Text → tokens (strip HTML, ASCII letters and digits, lowercase) |
| `src/train.py` | Trains the model → `artifacts/model.joblib` |
| `src/evaluate.py` | Test-set metrics → `metrics.json`, `confusion_matrix.png`, `report.md`; `--gate` checks the quality gate |
| `src/export_model.py` | Exports `model.json` for the web app |
| `web/` | The web app; `predict.js` repeats the preprocessing and scoring in JavaScript |
| `tests/` | `pytest` tests, including a Python-vs-JavaScript parity test (needs Node.js) |
| `.github/workflows/` | `ci.yml` (tests, metrics comment, quality gate), `cd.yml` (deploy to Pages), `release.yml` (release on `v*` tags) |

## Team

- Alex (ML engineer)
- Lee Learner (@zaidur)
  Hoping to learn: how to ship models with CI/CD
  Works on: fraud detection models
  Favourite Git command: git stash

## Experiment log

- Baseline: C 1.0, max_features 10000, balanced classes.
- Tried max_features 20000: more words, slower training.
- Tried ngram_max 3: no better, and much slower.
- Tried C 2.0 with max_features 20000: the best F1 so far.
- Tried max_features 500 for a much smaller model.

## How CI/CD works

1. **Pull request → CI:** tests, train, evaluate, a comment with the metrics on the PR, then the **quality gate**: the job fails if F1 on the fraudulent class < `quality_gate.min_f1`.
2. **Merge to `main` → CD:** train, export `model.json`, deploy `web/` to GitHub Pages.
3. **Tag `v*` → Release:** a GitHub Release with `model.json` and `metrics.json` attached.
4. **Rollback:** Actions → CD → *Run workflow* → enter an older tag (for example `v1.0`).
