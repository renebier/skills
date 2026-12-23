---
name: science-review
description: Review whether data science, ML, statistics or trading research results are valid. Checks leakage, split design, baselines, metrics, uncertainty, backtest bias and whether the claims match the evidence. Does not review code style. Use for "science review", "is this result valid", "check for leakage", a backtest, a model evaluation, an experiment, or thesis results.
---

# Science review

Decide whether each claim holds. Code quality is out of scope unless a bug changes a number. For code quality use the code-review skill (`../code-review/SKILL.md`).

## 1. List the claims

Find every result the work states. Look in notebooks, scripts, reports, thesis text, READMEs and the chat. Write each claim in one line with its number, metric, data and comparison. Example: "The 10-day model reaches a Sharpe of 0.52 on 2015 to 2024, against 1.21 for buy and hold."

Ask the user to confirm the list. Ask which claim matters most.

## 2. Ask for a prediction

For the main claim, ask the user what they think the biggest risk to it is. Wait for the answer. Skip this step only when the user asked for a quick check.

## 3. Map the pipeline

Trace the path: data source, cleaning, features, labels, split, training, tuning, evaluation, reporting. Note where each step happens, by file and line or notebook cell. Draw it as a Mermaid flow. Most leakage hides at the joins between these steps.

## 4. Check

Work through [references/checklist.md](references/checklist.md). For a large project, run the swarm skill (`../swarm/SKILL.md`) with one read-only reviewer per area: data and leakage, evaluation design, statistics, domain checks, and claims against evidence.

## 5. Probe

Every finding needs a probe that shows its effect, where one is possible. Run probes on a copy or in a temp folder. Never overwrite the user's results.

| Suspicion | Probe |
| --- | --- |
| Leakage of any kind | Shuffle the labels. The score must drop to chance level. |
| Preprocessing fit on all data | Move the scaler, imputer or feature selection inside the CV loop. Compare scores. |
| Wrong split for the data | Use a time split or a group split. Compare scores. |
| Overlapping labels | Add a purge and an embargo around each test fold. |
| No costs in a backtest | Add commission, spread and slippage. Default 20 basis points per round trip. |
| Luck | Rerun with five seeds. Bootstrap a confidence interval. |
| A suspect feature | Drop it and rerun. Check its timestamp against the label's timestamp. |
| Weak comparison | Add a naive baseline: majority class, last value, buy and hold, or a linear model. |

Report each probe with the number before and after.

## 6. Explain the number

For each headline number, say what limits it and whether it could measure something other than what the claim says.

## 7. Report

For each claim, give a verdict: HOLDS, WEAKENED, FAILS or UNTESTED. Then the findings, by severity:

- Invalidates: the claim does not hold. Example: the label leaks into a feature.
- Biases: the number moves in a known direction. Give the size if the probe measured it.
- Weakens: the claim may hold but the evidence is thin. Example: no confidence interval, or a weak baseline.
- Wording: the text claims more than the evidence shows. Example: "predicts" where the data shows a correlation.

For each finding: what it is, where, the probe and its numbers, why it matters, and the fix.

For thesis or report text, suggest an honest wording of each claim. Write it through the unslop skill (`../unslop/SKILL.md`).

## 8. Teach and fix

Explain the concept behind the worst finding with a tiny example. Ask one check question, then confirm or correct the answer.

Ask which fixes to make. After each fix, rerun the evaluation and show the new number next to the old one.

## Long reviews

When the context fills up before the fixes are done, run the handoff skill (`../handoff/SKILL.md`). The note lists each claim with its verdict, the fixes the user picked, and the old and new numbers so far.
