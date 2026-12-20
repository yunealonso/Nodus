"""Exploratory patient-level analysis of inguinofemoral nodal metastasis."""
import argparse
import base64
import csv
import io
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib.figure import Figure
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score, roc_curve
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

SEED = 417
FEATURES = ['age_years', 'diameter_mm', 'invasion_mm', 'lvsi', 'multifocal', 'grade']
TARGET = 'node_positive'
COLUMNS = ['patient_id', *FEATURES, TARGET]
TERMS = ['Age per 10 years', 'Diameter per 10 mm', 'Invasion per mm',
         'LVSI present', 'Multifocal disease', 'Grade per level']


def simulate(n=500):
    rng = np.random.default_rng(SEED)
    age = rng.integers(30, 95, n)
    size = rng.gamma(3, 8, n).round(1)
    depth = rng.gamma(2, 2, n).round(1).clip(.1)
    lvsi = rng.binomial(1, .2, n)
    multi = rng.binomial(1, .15, n)
    grade = rng.choice([1, 2, 3], n)
    logit = -3 + .025*size + .2*depth + lvsi + .25*grade
    nodes = rng.binomial(1, 1/(1+np.exp(-logit)))
    df = pd.DataFrame(dict(zip(COLUMNS, [np.arange(n), age, size, depth,
                                         lvsi, multi, grade, nodes])))
    for col in FEATURES:
        df.loc[rng.random(n) < .04, col] = np.nan
    return df


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        header = next(csv.reader(stream), [])
        if sorted(header) != sorted(COLUMNS):
            raise ValueError('Expected exactly the template.csv columns')
    return pd.read_csv(path, dtype=str, keep_default_na=False, encoding='utf-8-sig')


def validate(df):
    ids = df.patient_id.astype('string').str.strip()
    if ids.isna().any() or ids.eq('').any() or ids.duplicated().any():
        raise ValueError('Require a unique nonblank patient_id per patient')
    data = df[FEATURES + [TARGET]].replace(r'^\s*$', np.nan, regex=True)
    for col in data:
        values = pd.to_numeric(data[col], errors='coerce')
        if (values.isna() & data[col].notna()).any():
            raise ValueError(f'Invalid numeric entry in {col}')
        obs = values.dropna()
        if not np.isfinite(obs).all():
            raise ValueError(f'Nonfinite {col}')
        if col in ['lvsi', 'multifocal', TARGET] and not obs.isin([0, 1]).all():
            raise ValueError(f'Expected binary {col}')
        if col == 'grade' and not obs.isin([1, 2, 3]).all():
            raise ValueError('Expected grade 1–3')
        if col == 'age_years' and not obs.between(18, 120).all():
            raise ValueError('Expected adult age 18–120')
        if col.endswith('_mm') and (obs <= 0).any():
            raise ValueError(f'Expected positive {col}')
        data[col] = values
    y = data.pop(TARGET)
    if y.isna().any() or min(y.eq(0).sum(), y.eq(1).sum()) < 5:
        raise ValueError('Require known outcomes and at least five of each class')
    if (data.nunique() < 2).any():
        raise ValueError('Each predictor needs at least two distinct observed values')
    return data, y.astype(int)


def logistic():
    return make_pipeline(SimpleImputer(strategy='median'), StandardScaler(),
                         LogisticRegression(max_iter=2000))


def evaluate(x, y):
    models = {
        'Prevalence': DummyClassifier(strategy='prior'),
        'Ridge logistic': logistic(),
        'Random forest': make_pipeline(SimpleImputer(strategy='median'),
            RandomForestClassifier(n_estimators=200, min_samples_leaf=5, random_state=SEED))
    }
    folds = list(StratifiedKFold(5, shuffle=True, random_state=SEED).split(x, y))
    for train, _ in folds:
        if x.iloc[train].isna().all().any():
            raise ValueError('Training fold lacks observations for a predictor')
    scores, calibration = [], []
    fig = Figure(figsize=(10, 4), layout='constrained')
    roc, cal = fig.subplots(1, 2)
    for ax in (roc, cal):
        ax.plot([0, 1], [0, 1], '--', color='#abbaba')
        ax.set(xlim=(-.02, 1.02), ylim=(-.02, 1.02))
    for (name, model), color in zip(models.items(), ['#788390', '#00796c', '#a04725']):
        p = cross_val_predict(model, x, y, cv=folds, method='predict_proba')[:, 1]
        scores.append([name, roc_auc_score(y, p), average_precision_score(y, p),
                       brier_score_loss(y, p)])
        fpr, tpr, _ = roc_curve(y, p)
        roc.plot(fpr, tpr, color=color, label=name)
        groups = pd.DataFrame({'p': p, 'y': y.to_numpy()}).groupby(
            pd.cut(p, np.linspace(0, 1, 6), include_lowest=True), observed=True)
        for interval, group in groups:
            calibration.append([name, str(interval), len(group), group.p.mean(), group.y.mean()])
        cal.plot(groups.p.mean(), groups.y.mean(), 'o-', color=color)
    roc.legend(frameon=False)
    roc.set(xlabel='False positive rate', ylabel='True positive rate', title='ROC')
    cal.set(xlabel='Mean predicted probability', ylabel='Observed fraction', title='Calibration')
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=130)
    return (pd.DataFrame(scores, columns=['Model', 'ROC AUC', 'Average precision', 'Brier']),
            pd.DataFrame(calibration, columns=['Model', 'Bin', 'Count', 'Predicted', 'Observed']),
            base64.b64encode(buf.getvalue()).decode())


def associations(x, y, reps=500, terms=TERMS, units=(10, 10, 1, 1, 1, 1)):
    def fit(a, b):
        model = logistic().fit(a, b)
        beta = model[-1].coef_[0] / model[1].scale_
        return np.exp(beta * units)

    rng = np.random.default_rng(SEED)
    samples = []
    for _ in range(reps):
        idx = rng.integers(len(y), size=len(y))
        a, b = x.iloc[idx], y.iloc[idx]
        if b.nunique() == 2 and a.nunique().min() >= 2:
            samples.append(fit(a, b))
    bounds = (np.percentile(samples, [2.5, 97.5], axis=0) if len(samples) >= .9*reps
              else np.full((2, len(terms)), np.nan))
    return pd.DataFrame({'Contrast': terms, 'Adjusted OR': fit(x, y),
                         'P2.5': bounds[0], 'P97.5': bounds[1]}), len(samples)


def run(path, out):
    demo = path is None
    x, y = validate(simulate() if demo else read(path))
    report(x, y, out, demo)


def report(x, y, out, demo=False, public=False):
    summary = pd.DataFrame({'Factor': list(x), 'Missing': x.isna().sum().values})
    for code, label in enumerate(['Node negative', 'Node positive']):
        group = x[y == code]
        summary[label] = [
            f'{s.sum():.0f}/{s.count()}' if public or col in ['lvsi', 'multifocal']
            else f'{s.median():.1f} ({s.quantile(.25):.1f}–{s.quantile(.75):.1f})'
            for col, s in group.items()]
    metrics, bins, picture = evaluate(x, y)
    odds, valid = associations(x, y, terms=list(x), units=np.ones(x.shape[1])) if public else associations(x, y)
    out.mkdir(parents=True, exist_ok=False)
    label = 'SYNTHETIC DEMO · No clinical evidence' if demo else 'USER CSV · Exploratory research'
    if public:
        label = 'PUBLIC COHORT · Vulvar squamous cell carcinoma'
    context = """<p>Peñuelas, Sisuashvili et al. · <a href="https://doi.org/10.3389/fimmu.2026.1922286">Study</a>
    · <a href="https://doi.org/10.5281/zenodo.23954483">Data</a> · CC BY 4.0, recoded for Nodus.</p>
    <p>Recorded nodal involvement after inguinal lymphadenectomy or sentinel biopsy.
    Deposit lacks side, deposit size and individual procedure details.
    Reference groups are size ≤25 mm, depth ≤5 mm, HPV-associated and normal p53.
    Age, grade, LVSI and multifocality are unavailable. This small, selected molecular cohort
    cannot establish performance in the wider population.</p>""" if public else ''
    def table(name, frame):
        frame.to_csv(out / (name+'.csv'), index=False)
        return frame.to_html(index=False, float_format=lambda v: f'{v:.3f}', border=0)
    html = f"""<!doctype html><meta charset="utf-8"><title>Nodus | {label}</title>
<style>body{{margin:5% auto;padding:0 4%;max-width:920px;color:#19354a;font:17px/1.55 system-ui}}
b,h2{{color:#006e63}}h1{{line-height:1.15}}table{{font-size:15px;width:100%;border-collapse:collapse}}
td,th{{text-align:right;padding:8px;border-bottom:1px solid #d5e4e6}}
td:first-child,th:first-child{{text-align:left}}th{{background:#edf6f5}}img{{width:100%}}
section{{overflow:auto}}@media print{{table,img{{break-inside:avoid}}}}</style>
<b>NODUS &nbsp; / &nbsp; {label}</b>
<h1>Inguinofemoral lymph node metastasis in vulvar cancer</h1>
<p>{len(y)} patients · {y.sum()} node positive ({y.mean():.1%}) · {len(y)-y.sum()} node negative</p>
{context}<h2>Cohort by nodal status</h2>Median (Q1–Q3) or present / observed. Missing counts cover both groups.
<section>{table('cohort', summary)}</section>
<h2>Adjusted associations</h2>Full-cohort ridge logistic regression. Odds ratios above 1 indicate
higher fitted odds holding the other factors fixed. Binary contrasts compare presence with absence.
<section>{table('associations', odds)}</section>
<p>Bootstrap percentiles across {valid}/500 usable patient resamples describe stability under
resampling. Bounds are hidden below 90% usable. Penalization and simple imputation can bias estimates.
These ranges do not establish significance or causality.</p>
<h2>Internal validation</h2>Five stratified folds with pooled held-out predictions.
Higher ROC AUC and average precision and lower Brier scores are better.
<section>{table('metrics', metrics)}</section>
<img alt="ROC and calibration by model" src="data:image/png;base64,{picture}">
<details><summary>Inspect calibration bin sizes</summary>{table('calibration', bins)}</details>
<p>Small groups can give unstable estimates. Selection for nodal assessment may bias associations.
No external validation. Unsuitable for individual treatment decisions.</p>"""
    (out/'report.html').write_text(html, encoding='utf-8')
    print(label, out/'report.html')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--demo', action='store_true')
    source.add_argument('--csv', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    run(args.csv, args.out)
