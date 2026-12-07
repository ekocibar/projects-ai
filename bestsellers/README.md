# Bestseller Dashboard

An interactive dashboard for exploring a bestseller dataset with Python,
pandas, Matplotlib, and Streamlit. Filter by publication year and genre to see
how prices, author listings, and ratings compare across the selected books.

## Dashboard

**Live dashboard:** [Open the Bestseller Dashboard](https://bestsellers-dashboard.streamlit.app).
See the [app source](dashboard.py).

## What it shows

- Average book price by publication year
- The 10 authors with the most listings in the filtered data
- Average rating by genre
- Rating versus review count, with Pearson's correlation coefficient
- Rating versus book price, with Pearson's correlation coefficient

The correlation charts show association, not evidence that one measure causes
another.

## Run locally

From the repository root, create and activate a virtual environment, install the
dependencies, and start the dashboard:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r bestsellers/requirements.txt
streamlit run bestsellers/dashboard.py
```

The dashboard reads [bestsellers.csv](bestsellers.csv). The year and genre
filters update the metrics and charts together.

## Deploy

Deploy with [Streamlit Community Cloud](https://share.streamlit.io). Select the
GitHub repository, the `main` branch, and `bestsellers/dashboard.py` as the app
file. Dependencies are listed in [requirements.txt](requirements.txt).
