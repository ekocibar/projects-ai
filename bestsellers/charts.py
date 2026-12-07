from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import pandas as pd


def create_bestseller_charts(
    df: pd.DataFrame,
    author_counts: pd.Series,
    avg_rating_by_genre: pd.Series,
) -> Figure:
    """Create and return charts summarizing the bestseller data."""
    # Compare mean book prices across publication years.
    average_price_by_year = df.groupby("Publication Year")["Price"].mean().sort_index()

    # Sort ascending so the most-listed author appears at the top of the bar chart.
    top_authors = author_counts.head(10).sort_values()

    review_rating_correlation = df["Reviews"].corr(df["Rating"])
    price_rating_correlation = df["Price"].corr(df["Rating"])

    fig, axes = plt.subplots(3, 2, figsize=(15, 15))
    axes = axes.flatten()

    average_price_by_year.plot(kind="line", marker="o", ax=axes[0])
    axes[0].set_title(
        "Average Bestseller Price by Year\n"
        "Shows how the average listed book price changes across publication years."
    )
    axes[0].set_xlabel("Publication Year")
    axes[0].set_ylabel("Average Price")
    axes[0].set_xticks(average_price_by_year.index)
    axes[0].tick_params(axis="x", rotation=45)

    top_authors.plot(kind="barh", ax=axes[1])
    axes[1].set_title(
        "10 Most-Listed Authors\n"
        "Counts how many books by each author appear in this dataset."
    )
    axes[1].set_xlabel("Number of Books in the Dataset")
    axes[1].set_ylabel("Author")

    avg_rating_by_genre.plot(kind="bar", ax=axes[2])
    axes[2].set_title(
        "Average Rating by Genre\n"
        "Compares the average reader rating for each genre."
    )
    axes[2].set_xlabel("Genre")
    axes[2].set_ylabel("Average Rating")
    # Keep the full rating scale visible for an honest comparison.
    axes[2].set_ylim(0, 5)

    # Pearson's r summarizes the linear relationship shown by each scatterplot.
    axes[3].scatter(df["Reviews"], df["Rating"], alpha=0.5)
    axes[3].set_title(
        f"Rating vs. Review Count (Pearson r = {review_rating_correlation:.2f})\n"
        "Shows whether books with more reviews tend to have different ratings."
    )
    axes[3].set_xlabel("Number of Reviews")
    axes[3].set_ylabel("Rating")
    axes[3].set_ylim(0, 5)

    axes[4].scatter(df["Price"], df["Rating"], alpha=0.5)
    axes[4].set_title(
        f"Rating vs. Book Price (Pearson r = {price_rating_correlation:.2f})\n"
        "Shows whether higher-priced books tend to have different ratings."
    )
    axes[4].set_xlabel("Price")
    axes[4].set_ylabel("Rating")
    axes[4].set_ylim(0, 5)

    axes[5].set_visible(False)

    fig.tight_layout()
    return fig
