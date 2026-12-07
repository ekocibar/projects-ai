import matplotlib.pyplot as plt
import streamlit as st

from bestseller_data import load_bestsellers
from charts import create_bestseller_charts


st.set_page_config(page_title="Bestseller Dashboard", layout="wide")
st.title("Bestseller Dashboard")
st.write("Explore prices, authors, and ratings with publication-year and genre filters.")

df = load_bestsellers()

min_year = int(df["Publication Year"].min())
max_year = int(df["Publication Year"].max())
year_range = st.sidebar.slider(
    "Publication year range",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year),
)

genres = sorted(df["Genre"].dropna().unique())
selected_genres = st.sidebar.multiselect("Genres", genres, default=genres)

filtered_df = df[
    df["Publication Year"].between(year_range[0], year_range[1])
    & df["Genre"].isin(selected_genres)
]

if filtered_df.empty:
    st.info("No books match these filters. Select at least one genre.")
    st.stop()

metric_columns = st.columns(3)
metric_columns[0].metric("Books listed", len(filtered_df))
metric_columns[1].metric("Average rating", f"{filtered_df['Rating'].mean():.2f} / 5")
metric_columns[2].metric("Average price", f"${filtered_df['Price'].mean():.2f}")

author_counts = filtered_df["Author"].value_counts()
avg_rating_by_genre = filtered_df.groupby("Genre")["Rating"].mean()
fig = create_bestseller_charts(filtered_df, author_counts, avg_rating_by_genre)
st.pyplot(fig, use_container_width=True)
plt.close(fig)
