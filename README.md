# Amazon India Sales: Data Cleaning and Exploratory Analysis

Exploratory data analysis (EDA) of **128,975 Amazon India sale records** (31 March to 29 June 2022, a fashion seller): data cleaning, outlier handling and six business questions about categories, products, cities and fulfilment. A corrected analysis script is included, because the original notebook counts cancelled orders as sales.

## Dataset

`Amazon Sale Report.csv`, 128,975 rows and 24 columns (the last, `Unnamed: 22`, is empty). The file is inside the zip in the repository.

| Column | Description |
|---|---|
| `Order ID`, `Date` | Order identifier; order date (`MM-DD-YY`) |
| `Status` | 13 values, e.g. Shipped, Cancelled, Shipped - Delivered to Buyer |
| `Fulfilment` | Amazon (69.6%) or Merchant (30.4%) |
| `Category`, `SKU`, `Style`, `Size`, `ASIN` | Product details (9 categories) |
| `Qty`, `Amount` | Units and amount in INR (Amount missing in 7,795 rows) |
| `ship-city`, `ship-state`, `ship-postal-code` | Delivery location |
| `promotion-ids`, `B2B`, `fulfilled-by` | Promotions, business order flag, Easy Ship flag |

## What the notebook does

1. Loads the data, drops the empty column, renames columns and checks missing values.
2. Detects outliers in `Amount` (IQR limits -59.5 and 1296.5; 3,600 outliers) and `ship_postal_code`, then caps them.
3. Fills missing categories (`Unknown`, mode, `No Promotion`), fills `Amount` with the median and drops 33 rows with no address.
4. Answers six questions with charts:
   1. Which categories sell the most? **Set** and **kurta** (about 50,000 rows each).
   2. Best-selling SKUs by quantity: **JNE3797-KR-L** (661 units).
   3. Best-selling SKUs by revenue: JNE3797-KR-L and J0230-SKD-M.
   4. Top cities by orders: **Bengaluru** (11,217), Hyderabad, Mumbai.
   5. Top cities by revenue: **Bengaluru** (INR 7.1 million).
   6. Fulfilment: Amazon 89,678 orders against Merchant 39,264.

## Corrected results

These figures come from `analyze_sales.py`, which excludes cancelled orders and does not impute amounts. They are extra analysis I computed and differ from the notebook.

| Measure | Notebook | Corrected |
|---|---|---|
| Total revenue | INR 82.8 million | **INR 71.7 million** (notebook overstates by 15.5%) |
| Cancelled orders | counted as sales | **14.2%** of all rows |
| Set / kurta units | 45,278 / 45,031 | 43,033 / 42,792 |
| Top city by revenue | Bengaluru, 7.1 M | Bengaluru, **6.7 M** (9.4% of revenue) |
| Top 5 cities' share of revenue | not computed | **31.7%** (Bengaluru, Hyderabad, Mumbai, New Delhi, Chennai) |
| Set + kurta share of units | not computed | **77.3%** |

Revenue by category (non-cancelled): Set 35.7 M, kurta 19.4 M, Western Dress 10.2 M, Top 4.9 M. Set earns more than kurta on similar unit sales because it sells at about INR 833 against INR 456.

Cancellation rate by fulfilment: **Merchant 17.5%** against **Amazon 12.8%**, so merchant-fulfilled orders are cancelled more often.

![Category sales](assets/category_sales.png)
![Top cities](assets/top_cities_revenue.png)

## Known issues in the original notebook

- **Cancelled orders are counted as sales.** 18,332 rows (14.2%) are cancelled, but every question counts them, and `value_counts()` counts rows rather than units.
- **Revenue is inflated by imputation.** 7,566 of the 7,795 missing amounts are cancelled orders, which have no revenue. Filling them with the median (INR 605) adds about INR 4.7 million of revenue that never existed.
- **Capping rewrites real sales.** 3,487 of the 3,600 "outliers" are Set products that simply cost more (average INR 833). Capping clips them to INR 1,296.5.
- **Postal codes are not numbers.** An IQR outlier test on `ship_postal_code` makes no sense; it is an identifier. The 3 capped rows are valid pin codes.
- **City names are split by capitalisation.** "Hyderabad" and "HYDERABAD" are counted as different cities (8,955 spellings for 7,297 real cities), which splits Hyderabad and Mumbai in the top-20 lists.
- **Unused or stale items:** the plotly imports are never used, `df.isnull().sum()` is run before the `Amount` cleaning is shown, and `Date` is never analysed (no trend over time).
- **Colab path:** the file is read from `/content/Amazon Sale Report.csv`; change it to a local path.

## How to run

```bash
git clone https://github.com/<your-username>/amazon-sales-eda.git
cd amazon-sales-eda
pip install -r requirements.txt
unzip "Amazon Sales.zip"                     # gives Amazon Sale Report.csv
python analyze_sales.py "Amazon Sale Report.csv"
jupyter notebook "Amazon_Sales(Normal).ipynb"
```

## Files

| File | Purpose |
|---|---|
| `Amazon_Sales(Normal).ipynb` | Original notebook (from the Skillit repository) |
| `analyze_sales.py` | Corrected analysis (no cancelled orders, no imputed revenue, merged city names) |
| `Project_Report.pdf` | Full project report |
| `assets/` | Charts used in this README |

## License

MIT
