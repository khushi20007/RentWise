# RentWise | Mumbai rent estimator

Estimate historical asking rent, compare two apartments and explore median rents by locality, BHK or furnishing. The dashboard uses the August 2023 dataset release. Listing dates are unknown.

## Run locally on Windows

Use Python 3.13 and Command Prompt in the project root. Skip environment creation if you already have .venv.

```cmd
py -3.13 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. The repository includes a trained model. Run start.bat for a Windows shortcut.

## Reproduce the model

```cmd
python -m pip install -r requirements-ml.txt
python -m ml.eda
python -m ml.train
python -m unittest discover -s tests -v
```

The prepared table contains 13,581 apartments across 97 locality labels. Both models use the same grouped split with seed 42. Identical property configurations stay together. The training set contains 10,860 records and the test set contains 2,721.

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Linear regression | ₹21,831 | ₹44,857 | 0.807 |
| Random forest | ₹19,716 | ₹39,688 | 0.849 |

The linear model uses locality indicators. The forest uses training-only median rent per square foot. Both use log area and predict log rent. Results describe this split and these feature choices.

## API

GET /health returns counts. POST /api/predict accepts JSON.

```json
{"locality":"Andheri West","area":850,"bhk":2,"bathrooms":2,"floor":5,"furnishing":"Semi-Furnished"}
```

The reference model returns 65200 rupees per month. The browser also runs the forest directly from static/model.json.

## Limitations and source

The estimates reflect asking rents in historical listings. Localities can overlap, small samples are uncertain and the area unit is assumed. The split does not measure performance on newer listings.

[Harshal H, Property Rental Listings Dataset](https://www.kaggle.com/datasets/harshalhonde/property-rental-listings-dataset) via Magicbricks, August 2023, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We filtered apartment records, parsed fields, removed repeated configurations with the same rent and required at least 30 examples per label. See [data notes](data/README.md).
