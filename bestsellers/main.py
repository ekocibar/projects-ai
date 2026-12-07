import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

from bestseller_data import clean_bestsellers
from charts import create_bestseller_charts


def main() -> None:
    csv_path = Path(__file__).with_name("bestsellers.csv")
    df = pd.read_csv(csv_path)

    # Get the first 5 rows of the spreadsheet
    print("First 5 rows of the spreadsheet:\n")
    print(df.head())

    # Get the shape of the spreadsheet
    print("\n\nShape of the spreadsheet:\n")
    print(df.shape)

    # Get the column names of the spreadsheet
    print("\n\nColumn names of the spreadsheet:\n")
    print(df.columns)

    # Get summary statistics for each column
    print("\n\nSummary statistics for each column:\n")
    print(df.describe())

    df = clean_bestsellers(df)
    print('\n\nAfter cleaning the data:\n', df.head())

    author_counts = df['Author'].value_counts()
    print("\n\nTop selling authors:\n")
    print(author_counts)

    avg_rating_by_genre = df.groupby("Genre")["Rating"].mean()
    print("\n\nAverage rating by genre:\n")
    print(avg_rating_by_genre)

    # Export the cleaned DataFrame to a new CSV file
    df.to_csv("bestsellers_clean.csv", index=False)

    # Export top selling authors to a CSV file
    author_counts.head(10).to_csv("top_authors.csv")

    # Export average rating by genre to a CSV file
    avg_rating_by_genre.to_csv("avg_rating_by_genre.csv")

    fig = create_bestseller_charts(df, author_counts, avg_rating_by_genre)
    fig.savefig("bestseller_charts.png", dpi=150, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()