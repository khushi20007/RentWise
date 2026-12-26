"""Recreate the cleaned CSV from the original Kaggle file supplied as an argument."""

import sys
from pathlib import Path
import pandas as pd


def clean(raw):

    # Filter apartment rental listings
    keep = (
        (raw['Transaction Type'] == 'Rent')
        & (raw['Property Type'] == 'Apartment')
        & raw.Title.str.contains('for Rent in ', na=False)
    )

    rows = raw[keep]

    data = pd.DataFrame(index=rows.index)

    # Extract locality
    data['locality_from_title'] = (
        rows.Title.str.split(' for Rent in ')
        .str[-1]
        .str.split(' at ')
        .str[-1]
        .str.strip()
    )

    # Extract property details
    data['area_sqft_assumed'] = rows.Area.str.extract(
        r'^(\d+) 12800$'
    )[0]

    data['bhk'] = rows.BHK
    data['bathrooms'] = rows.Bathrooms
    data['floor'] = rows.Floor.replace('Ground', '0')
    data['furnishing'] = rows.Furnished

    # Convert rent into rupees
    prices = (
        rows.Price.str.replace(',', '')
        .str.replace(' Lac', '')
    )

    multiplier = (
        rows.Price.str.endswith(' Lac', na=False)
        .map({True: 100000, False: 1})
    )

    data['monthly_rent_inr'] = (
        pd.to_numeric(prices, errors='coerce') * multiplier
    )

    # Define acceptable ranges
    bounds = {
        'area_sqft_assumed': (100, 9500),
        'bhk': (1, 5),
        'bathrooms': (1, 4),
        'floor': (0, 77),
        'monthly_rent_inr': (3000, 1000000)
    }

    # Filter invalid values
    for field, limits in bounds.items():

        values = pd.to_numeric(
            data[field], errors='coerce'
        )

        data = data[values.between(*limits)].copy()

        data[field] = (
            values.loc[data.index].round().astype(int)
        )

    # Remove missing and duplicate records
    data = data.dropna().drop_duplicates()

    data = data[data.locality_from_title.ne('')]

    # Keep localities having at least 30 records
    counts = (
        data.groupby('locality_from_title')
        .bhk.transform('size')
    )

    data = data[counts >= 30].copy()

    # Dataset attribution
    data['source_credit'] = (
        'Harshal H | Magicbricks | 2023 release | '
        'https://www.kaggle.com/datasets/harshalhonde/'
        'property-rental-listings-dataset'
    )

    data['license'] = (
        'https://creativecommons.org/licenses/by/4.0/'
    )

    data['changes'] = (
        'Filtered, parsed, deduplicated | '
        'area code 12800 assumed sq ft | '
        'listing dates unavailable'
    )

    return data


if __name__ == '__main__':

    rows = clean(pd.read_csv(sys.argv[1]))

    rows.to_csv(Path(sys.argv[2]), index=False)

    print(f'Wrote {len(rows):,} rows')