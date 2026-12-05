# NovaMart | E-commerce Sales & Profitability Analysis

**Portfolio project · Python · SQL · Power BI**

## Business question
Revenue is growing, but leadership wants to understand what drives profit, where performance is strongest, and which product/category/region combinations need attention.

## Deliverables
- `data/raw/ecommerce_orders.csv` — reproducible demonstration dataset (synthetic; not company data).
- `python/analyze.py` — cleaning, KPI calculation, and export of Power BI-ready summaries.
- `sql/analysis.sql` — reusable business analysis queries.
- `powerbi/measures.dax` — starter DAX measures.
- `reports/insights_template.md` — fill in findings after running the analysis.

## Run it
```bash
python -m pip install -r requirements.txt
python python/analyze.py
```
Outputs are written to `data/processed/`. Import the cleaned fact table and summary CSVs into Power BI.

## Data integrity note
The included dataset is **synthetic and created for portfolio practice**. Do not describe it as actual NovaMart company data or as the Olist dataset. For a stronger public-data version, replace it with a licensed public retail dataset and document the source.

## Suggested Power BI pages
1. Executive Overview — Revenue, Profit, Orders, Profit Margin; monthly revenue/profit trend.
2. Product Performance — category and SKU revenue/profit; discount vs margin.
3. Regional Performance — region revenue, profit margin and order volume.
4. Order Quality — delivered/returned/cancelled mix.

## Key analytical choices
- Revenue is calculated from `sales`; cancelled and returned orders should be excluded from net sales KPIs or shown separately.
- Profit margin = profit / sales.
- Validate outliers and business definitions before drawing conclusions.
