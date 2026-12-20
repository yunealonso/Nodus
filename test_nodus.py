import tempfile
import unittest
from pathlib import Path
import numpy as np
import nodus as n


class TestNodus(unittest.TestCase):
    def test_bad_rows(self):
        for col, value in [('patient_id', 1), ('grade', 4), ('lvsi', 2),
                           ('invasion_mm', -2), (n.TARGET, np.nan)]:
            df = n.simulate()
            df.loc[0, col] = value
            with self.subTest(col=col), self.assertRaises(ValueError):
                n.validate(df)

    def test_csv(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/'input.csv'
            df = n.simulate()
            df.to_csv(path, index=False)
            x, y = n.validate(n.read(path))
            self.assertEqual(list(x), n.FEATURES)
            self.assertEqual(len(y), len(df))
            df.assign(positive_node_count=1).to_csv(path, index=False)
            with self.assertRaises(ValueError):
                n.read(path)

    def test_models(self):
        x, y = n.validate(n.simulate())
        metrics, bins, picture = n.evaluate(x, y)
        self.assertTrue((bins.groupby('Model').Count.sum() == len(y)).all())
        self.assertTrue(metrics['Brier'].between(0, 1).all())
        self.assertTrue(picture.startswith('iVBOR'))
        odds, count = n.associations(x, y, 10)
        self.assertEqual(count, 10)
        self.assertTrue((odds['Adjusted OR'] > 0).all())

    def test_public_cohort(self):
        from public_study import load
        x, y = load()
        self.assertEqual(x.shape, (70, 4))
        self.assertEqual(y.sum(), 29)
        self.assertTrue(x.isin([0, 1]).all().all())
