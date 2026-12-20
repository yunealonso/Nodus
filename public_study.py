"""Reproduce the Nodus secondary analysis using the pinned CC BY 4.0 data."""
from pathlib import Path
import argparse
import pandas as pd
from nodus import report

SOURCE = Path(__file__).parent / 'public' / 'clinical_data_anonymized.csv'
CODING = {
    'Diameter >25 mm': ('tumor_size_category', '≤25 mm', '>25 mm'),
    'Invasion >5 mm': ('depth_invasion_category', '≤5 mm', '>5 mm'),
    'HPV-independent': ('hpv_status', 'HPV-associated', 'HPV-independent'),
    'Abnormal p53 IHC': ('p53_ihc_status', 'Normal', 'Abnormal')
}


def load():
    df = pd.read_csv(SOURCE)
    if len(df) != 70 or df.case_id.nunique() != 70:
        raise ValueError('Expected 70 distinct cases')
    x = pd.DataFrame({name: df[col].map({low: 0, high: 1})
                      for name, (col, low, high) in CODING.items()})
    y = df.lymph_node_status
    if x.isna().any().any() or not y.isin([0, 1]).all():
        raise ValueError('Unknown category or missing outcome')
    # Published Table 1, positive nodes by HPV group
    if y.groupby(x['HPV-independent']).agg(['size', 'sum']).values.tolist() != [[18, 5], [52, 24]]:
        raise ValueError('Nodal counts disagree with study')
    return x, y


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    report(*load(), parser.parse_args().out, public=True)
