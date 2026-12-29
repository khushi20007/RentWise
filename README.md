# RentWise

An end-to-end machine learning project estimating monthly apartment rent from 13,581 historical rental listings across Mumbai and nearby suburbs.

The platform uses Python, scikit-learn, Flask and JavaScript to prepare listing data, train and evaluate regression models, and serve predictions through an interactive web dashboard. Estimates are based on data released in August 2023 and are not live market quotations.

[**Live Dashboard**](https://khushi20007.github.io/RentWise/) · [Model Training](ml/train.py) · [Prediction Engine](predictor.py) · [Data Notes](data/README.md) · [Architecture](docs/architecture.md)

## Model Summary

| Records | Localities | Training Records | Testing Records | MAE | RMSE | R² |
|---:|---:|---:|---:|---:|---:|---:|
| 13,581 | 97 | 10,860 | 2,721 | ₹19,716 | ₹39,688 | 0.849 |

## Key Findings

- **Models** — Random Forest outperformed the Linear Regression baseline, with an R² of 0.849 against 0.807.
- **Errors** — Random Forest reduced MAE by ₹2,115 and RMSE by ₹5,169 on the grouped test split.
- **Locality** — For the same 2 BHK, 850 sq ft configuration, the estimate is ₹65,200 in Andheri West and ₹12,500 in Virar West.

## Platform Features

### Rent Estimation

Users enter six property details to estimate monthly rent, and can compare a quoted asking rent with the model's estimate.

| Dashboard Section | Analytical Focus |
|---|---|
| Home | Rent estimation and asking rent check |
| Market Insights | Rental summaries by locality, BHK and furnishing |
| Compare | Estimates for two property configurations |
| Model Insights | Model metrics, dataset details and limitations |

### Prediction Engines

The trained Random Forest of 48 trees is exported to [`static/model.json`](static/model.json) and used in two ways:

- **Browser** — JavaScript runs predictions on the deployed site without a backend.
- **Python** — `predictor.py` serves predictions through the Flask API when run locally.

## Tech Stack

| Technology | Role in the Project |
|---|---|
| Python, Pandas, NumPy | Clean listings, extract localities and prepare features |
| Scikit-learn | Train and evaluate Linear Regression and Random Forest models |
| Flask, Waitress | Serve the dashboard and JSON prediction API |
| HTML, CSS, JavaScript | Build the dashboard and browser-side prediction |
| unittest | Test data processing, prediction and application behaviour |
| GitHub Actions | Run tests and build the static site |
| GitHub Pages | Host the live dashboard |

## How It Works

Raw listings are filtered to apartment rentals, cleaned and limited to localities with at least 30 examples. Identical property configurations are grouped before the train/test split.

- **Features** — Area is log-scaled and furnishing is converted to indicator features.
- **Locality** — Random Forest uses the training-only median rent per sq ft, while Linear Regression uses locality indicators.
- **Prediction** — Tree outputs are averaged in log space, converted to rupees and rounded to the nearest ₹100.

## Project Architecture

```mermaid
flowchart TD
    A[Raw Rental Listings] --> B[Python - Clean and Prepare]
    B --> C[Grouped Train/Test Split]
    C --> D[Feature Engineering]
    D --> E[Linear Regression]
    D --> F[Random Forest]
    E --> G[Model Evaluation]
    F --> G
    G --> H[static/model.json]
    H --> I[JavaScript Engine]
    H --> J[Python Engine]
    I --> K[Web Dashboard]
    J --> L[Flask API]
    K --> M[GitHub Pages Deployment]
```


## Run Locally

Clone the repository (Python 3.13 required):

```bash
git clone https://github.com/khushi20007/RentWise.git
cd RentWise
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python app.py
```

The activation command is for Windows CMD. On macOS or Linux, use `source .venv/bin/activate`.

Open [http://127.0.0.1:5000/](http://127.0.0.1:5000/).

To run the tests:

```bash
python -m pip install -r requirements-ml.txt
python -m unittest discover -s tests -v
```

## API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Application status and dataset information |
| POST | `/api/predict` | Monthly rent estimate |

Example request body for `/api/predict`:

```json
{
  "locality": "Andheri West",
  "area": 850,
  "bhk": 2,
  "bathrooms": 2,
  "floor": 5,
  "furnishing": "Semi-Furnished"
}
```

## Data Source

[Property Rental Listings Dataset](https://www.kaggle.com/datasets/harshalhonde/property-rental-listings-dataset) by Harshal H, via Magicbricks, August 2023. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and filtered and transformed for this project.

## Author

[Khushi Mehta](https://github.com/khushi20007)
