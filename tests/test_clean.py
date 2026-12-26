import unittest
import pandas as pd

from ml.clean import clean


class TestCleaning(unittest.TestCase):

    def setUp(self):

        self.raw = pd.DataFrame({
            'Transaction Type': ['Rent'] * 30,
            'Property Type': ['Apartment'] * 30,
            'Title': ['2 BHK for Rent in Andheri West'] * 30,
            'Area': ['750 12800'] * 30,
            'BHK': [2] * 30,
            'Bathrooms': [2] * 30,
            'Floor': ['Ground'] * 30,
            'Furnished': ['Furnished'] * 30,
            'Price': [f'{30000 + i}' for i in range(30)]
        })

    def test_floor_conversion(self):

        result = clean(self.raw)

        self.assertEqual(result['floor'].iloc[0], 0)

    def test_locality_extraction(self):

        result = clean(self.raw)

        self.assertEqual(
            result['locality_from_title'].iloc[0],
            'Andheri West'
        )

    def test_area_extraction(self):

        result = clean(self.raw)

        self.assertEqual(
            result['area_sqft_assumed'].iloc[0],
            750
        )

    def test_duplicate_removal(self):

        duplicated = pd.concat(
            [self.raw, self.raw],
            ignore_index=True
        )

        result = clean(duplicated)

        self.assertEqual(len(result), 30)

    def test_lac_conversion(self):

        self.raw.loc[0, 'Price'] = '1.5 Lac'

        result = clean(self.raw)

        self.assertEqual(
            result['monthly_rent_inr'].iloc[0],
            150000
        )


if __name__ == '__main__':
    unittest.main()