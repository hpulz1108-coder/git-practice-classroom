"""Student helpers for HW08. Development analysis never uses held-out labels."""
import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (average_precision_score, brier_score_loss,
                             confusion_matrix, log_loss, roc_auc_score)
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

FEATURES = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg',
            'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
NUMERIC = ['age', 'trestbps', 'chol', 'thalach', 'oldpeak']
CATEGORICAL = [c for c in FEATURES if c not in NUMERIC]
CV_SEEDS = (2026, 2027, 2028)
THRESHOLDS = (.1, .2, .3, .4, .5, .6, .7, .8, .9)
MODELS = ('prevalence_baseline', 'gaussian_nb', 'lda', 'logistic')


def make_pipeline(name, extra_numeric=()):
    """Dense reference coding avoids sparse NB errors and dummy redundancy."""
    pre = ColumnTransformer([
        ('num', Pipeline([
            ('impute', SimpleImputer(strategy='median')),
            ('scale', StandardScaler()),
        ]), NUMERIC + list(extra_numeric)),
        ('cat', Pipeline([
            ('impute', SimpleImputer(strategy='most_frequent')),
            ('onehot', OneHotEncoder(drop='first', handle_unknown='ignore',
                                     sparse_output=False)),
        ]), CATEGORICAL),
    ], sparse_threshold=0)
    estimators = {
        'prevalence_baseline': DummyClassifier(strategy='prior'),
        'gaussian_nb': GaussianNB(),
        'lda': LinearDiscriminantAnalysis(solver='svd'),
        'logistic': LogisticRegression(C=1.0, penalty='l2', max_iter=3000),
    }
    if name not in estimators:
        raise ValueError(f'Unknown model: {name}')
    return Pipeline([('pre', pre), ('model', estimators[name])])


def metric_row(name, y, p, threshold=.5):
    y, p = np.asarray(y), np.asarray(p)
    tn, fp, fn, tp = confusion_matrix(y, p >= threshold, labels=[0, 1]).ravel()
    ratio = lambda a, b: float(a / b) if b else np.nan
    return dict(model=name, threshold=float(threshold), n=len(y),
                TN=int(tn), FP=int(fp), FN=int(fn), TP=int(tp),
                accuracy=ratio(tp + tn, len(y)),
                sensitivity=ratio(tp, tp + fn), specificity=ratio(tn, tn + fp),
                precision=ratio(tp, tp + fp),
                roc_auc=float(roc_auc_score(y, p)),
                average_precision=float(average_precision_score(y, p)),
                brier=float(brier_score_loss(y, p)),
                log_loss=float(log_loss(y, p, labels=[0, 1])),
                cost_5FN_FP=int(5 * fn + fp))


def oof_predictions(name, X, y, seeds=CV_SEEDS, extra_numeric=()):
    """Each row is predicted only by models that did not train on that row.

    Average three five-fold OOF probabilities. These are development evidence,
    not an unbiased post-selection evaluation or independent repeated samples.
    """
    probabilities = []
    for seed in seeds:
        cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)
        pipe = make_pipeline(name, extra_numeric)
        probabilities.append(cross_val_predict(
            pipe, X, y, cv=cv, method='predict_proba')[:, 1])
    return np.mean(probabilities, axis=0)


def threshold_table(name, y, p):
    table = pd.DataFrame([metric_row(name, y, p, t) for t in THRESHOLDS])
    # Tie rule is fixed before seeing the test set.
    return table.sort_values(['cost_5FN_FP', 'threshold']).reset_index(drop=True)


def calibration_table(y, p):
    frame = pd.DataFrame({'y': np.asarray(y), 'p': p})
    frame['bin'] = pd.cut(frame.p, np.linspace(0, 1, 6), include_lowest=True)
    return frame.groupby('bin', observed=False).agg(
        n=('y', 'size'), mean_probability=('p', 'mean'),
        observed_fraction=('y', 'mean')).reset_index()


def coefficient_table(pipe):
    names = pipe.named_steps['pre'].get_feature_names_out()
    beta = pipe.named_steps['model'].coef_[0]
    return pd.DataFrame({'feature': names, 'beta': beta, 'OR': np.exp(beta)})


def coefficient_bootstrap(X, y, repeats=100, seed=2026, extra_numeric=()):
    """Fixed development preprocessing keeps coefficient units comparable.

    Resample within each class and refit only logistic on transformed rows.
    Percentiles are descriptive stability ranges conditional on preprocessing
    and class counts, not selection-adjusted inferential confidence intervals.
    """
    pipe = make_pipeline('logistic', extra_numeric).fit(X, y)
    z = pipe.named_steps['pre'].transform(X)
    yy = np.asarray(y)
    groups = [np.flatnonzero(yy == k) for k in (0, 1)]
    rng = np.random.default_rng(seed)
    draws = []
    for _ in range(repeats):
        index = np.concatenate([rng.choice(g, len(g), replace=True) for g in groups])
        estimator = clone(pipe.named_steps['model']).fit(z[index], yy[index])
        draws.append(estimator.coef_[0])
    draws = np.asarray(draws)
    table = coefficient_table(pipe)
    table['bootstrap_sd'] = draws.std(axis=0, ddof=1)
    table['beta_p025'] = np.quantile(draws, .025, axis=0)
    table['beta_p975'] = np.quantile(draws, .975, axis=0)
    return pipe, table


def assumption_summary(X, y):
    """Development-only descriptive diagnostics, not accept/reject tests."""
    numeric = X[NUMERIC]
    rows = []
    for k in (0, 1):
        part = numeric.loc[np.asarray(y) == k]
        for name in NUMERIC:
            rows.append(dict(label=k, feature=name, observed_n=part[name].count(),
                             skewness=part[name].skew()))
    z = SimpleImputer(strategy='median').fit_transform(numeric)
    z = StandardScaler().fit_transform(z)
    cov0 = np.cov(z[np.asarray(y) == 0], rowvar=False)
    cov1 = np.cov(z[np.asarray(y) == 1], rowvar=False)
    relative_gap = np.linalg.norm(cov1-cov0) / max(np.linalg.norm(cov0), 1e-12)
    return pd.DataFrame(rows), relative_gap


def test_bootstrap(y, p, threshold, repeats=1000, seed=2026):
    """Fixed-model stratified resampling, conditional on test class counts.

    Does not refit or reselect a model; ignores model-selection uncertainty and
    cannot support external or causal conclusions.
    """
    yy, pp = np.asarray(y), np.asarray(p)
    groups = [np.flatnonzero(yy == k) for k in (0, 1)]
    rng = np.random.default_rng(seed)
    rows = []
    for _ in range(repeats):
        index = np.concatenate([rng.choice(g, len(g), replace=True) for g in groups])
        rows.append(metric_row('bootstrap', yy[index], pp[index], threshold))
    frame = pd.DataFrame(rows)
    columns = ['roc_auc', 'average_precision', 'brier', 'log_loss',
               'sensitivity', 'specificity', 'cost_5FN_FP']
    return frame[columns].quantile([.025, .975]).T.rename(
        columns={.025: 'conditional_p025', .975: 'conditional_p975'})
