# Advertising Sales Prediction with Linear Regression

Predict product **sales** from advertising spend on **TV**, **Radio** and **Newspaper** using multiple linear regression (scikit-learn), with a small Gradio web app for interactive predictions.

## Results

Evaluated on a held-out test set (20% of the data, `random_state=0`):

| Metric | Value |
|---|---|
| MSE | 4.402 |
| RMSE | 2.098 |
| MAE | 1.362 |
| R² (test) | 0.860 |
| R² (train) | 0.907 |

Learned equation:

```
Sales = 2.995 + 0.0446 × TV + 0.1965 × Radio − 0.0028 × Newspaper
```

**Reading the coefficients:** Radio has the largest effect per unit of spend, TV a smaller one, and Newspaper is close to zero (slightly negative), so it adds almost nothing once TV and Radio are known. Correlation with Sales is 0.78 for TV, 0.58 for Radio and 0.23 for Newspaper.

RMSE, MAE and R² were computed by re-running the notebook's split and model; the notebook itself reports MSE and RMSE only.

## Dataset

`Advertising.csv`: 200 markets, no missing values.

| Column | Description |
|---|---|
| `TV`, `Radio`, `Newspaper` | Advertising spend (features) |
| `Sales` | Product sales (target) |
| `Unnamed: 0` | Row index (dropped) |

## Approach

1. Load the CSV with pandas and drop the index column.
2. Check for missing values (none).
3. Split 80/20 with `train_test_split(test_size=0.2, random_state=0)`: 160 training and 40 test rows.
4. Fit `LinearRegression` on the training set.
5. Predict on the test set and score with MSE and RMSE.
6. Serve predictions through a Gradio interface (`app.py`).

## Getting started

```bash
git clone https://github.com/<your-username>/advertising-sales-linear-regression.git
cd advertising-sales-linear-regression
pip install -r requirements.txt
```

**Notebook:** `jupyter notebook Machine_learning2.ipynb` (change `/content/Advertising.csv` to `Advertising.csv` if you are not on Colab).

**Web app:**

```bash
python app.py
```

Open the local URL it prints, enter TV, Radio and Newspaper spend, and read the predicted sales.

## Project structure

```
.
├── Machine_learning2.ipynb   # notebook
├── app.py                    # Gradio app
├── Advertising.csv           # dataset
├── README.md
├── PROJECT_REPORT.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

## Limitations

- Only 200 rows and one random split, so scores depend on the split.
- Assumes a linear relationship; no interaction terms (for example TV × Radio) or scaling.
- Spend values far outside the training range (TV 0.7 to 296.4, Radio 0 to 49.6, Newspaper 0.3 to 114) are unreliable.

## Tech stack

Python · pandas · NumPy · scikit-learn · seaborn · matplotlib · Gradio · Jupyter / Google Colab

## License

MIT, see [LICENSE](LICENSE).
