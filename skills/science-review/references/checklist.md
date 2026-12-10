# Science review checklist

Work through the areas that apply. Each check names what to look for.

## Data

- Source and period. Does the data cover the period and population the claim talks about?
- Survivorship. Are delisted stocks, churned users or failed runs missing?
- Duplicates. Do the same rows or entities appear in train and test?
- Labels. Is the label defined as the claim says? Is it measured after the features?
- Adjustments. Are prices split and dividend adjusted? Are currencies and units consistent?
- Missing values. How are they filled, and with what information?
- Class balance and sampling. Does the sample match the population the model will meet?

## Leakage

- Target leakage. A feature is computed from the label or from something only known after it.
- Time leakage. A feature uses data from after the prediction time. Watch for centered rolling windows, backward fill, resampling and joins on dates.
- Preprocessing leakage. A scaler, imputer, PCA, feature selection or oversampling is fit before the split.
- Group leakage. The same customer, patient, stock or session sits in train and test.
- Overlapping labels. Forward returns over N days overlap between neighboring samples. Purge and embargo the folds.
- Test set reuse. The test set guided tuning, early stopping, feature choice or model choice.

## Evaluation design

- The split matches how the model will be used. Time series need walk-forward splits. Grouped data needs group splits.
- Hyperparameters are tuned in an inner loop or on a validation set, never on the test set.
- The test set is used once, at the end.
- Thresholds and decision rules are chosen on training or validation data only.
- Baselines exist and are strong enough: majority class, last value, buy and hold, a linear model.
- The metric fits the question. Accuracy misleads on imbalanced classes. MAPE breaks near zero. R squared on time series can hide a lagged copy of the input. Check that Sharpe ratios are annualized the same way.

## Statistics

- Uncertainty. Are there confidence intervals, bootstraps or several seeds?
- Effective sample size. Overlapping windows and autocorrelation mean fewer independent samples than rows.
- Multiple testing. How many models, features, strategies or parameters were tried? More tries raise the chance of a lucky result. Consider a deflated Sharpe ratio or a fresh holdout.
- Effect size. Is the effect large enough to matter, not only significant?
- Assumptions. Independence, stationarity, normality where a test needs them.
- Collinearity. With near-collinear features, single coefficients mean little. Check the condition number.
- Simpson's paradox and confounders. Does the effect hold within subgroups?

## Backtests and trading

- Look-ahead. A signal from the close cannot trade at that same close. Check which price the order fills at.
- Costs. Commission, spread, slippage and borrow costs are included.
- Execution. Order types fill the way the backtest assumes. Volume can absorb the trades.
- Sizing. Position sizes use only past volatility.
- Regimes. The test period covers crashes and calm years, such as 2008, 2020 and 2022.
- Benchmark. Buy and hold of the same assets, compared on risk-adjusted terms.
- Stability. Small parameter changes do not flip the result.
- Turnover and capacity. The strategy survives realistic trading volume.

## Claims

- The wording matches the evidence. "Predicts", "causes" and "outperforms" each need their own kind of evidence.
- Causal language needs a causal design.
- The claim does not reach beyond the data's period or population.
- Periods, examples and figures are not cherry-picked. Axes are not cut to exaggerate.
- The reported numbers come out again when you rerun the code.

## Reproducibility

- Seeds are fixed and reported.
- Package versions and the data snapshot are recorded.
- One command reproduces the main table or figure.
