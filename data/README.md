# Mumbai rental records

[Harshal H · Property Rental Listings Dataset](https://www.kaggle.com/datasets/harshalhonde/property-rental-listings-dataset), based on Magicbricks, released August 2023 under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit and modification notes travel with the CSV. Preserve attribution if redistributing it.

The original 23,405 rows include repeated listings, different property types and missing values. The prepared CSV keeps 13,581 apartment examples. The source has no individual posting dates. The data covers Mumbai and selected nearby suburbs, including 34 retained records labelled Virar West. The 97 labels can overlap.

The optional cleaning script extracts the final location phrase from titles, interprets area suffix 12800 as square feet (an assumption), converts Lac to rupees and ground floor to zero, and excludes unsuitable records. Matching inputs and rent are collapsed. Different properties may share identical values. Keeping 30+ examples per label limits sparse categories but cannot ensure reliable estimates for every configuration.

| CSV field | Meaning |
|---|---|
| locality_from_title | Name extracted from the listing |
| area_sqft_assumed | Area, without a guaranteed carpet vs built-up distinction |
| bhk, bathrooms, floor | Whole-number counts and floor level |
| furnishing | Unfurnished, Semi-Furnished or Furnished |
| monthly_rent_inr | Target, monthly asking rent in rupees |
| source_credit, license, changes | Attribution only, never model inputs |
