from pathlib import Path
import pandas as pd
import logging

logger = logging.getLogger(__name__)

def fetch_churn_data() -> pd.DataFrame:
    """
    Fetches the churn data from the UC Irvine ML Repository and returns it as a pandas DataFrame.
    """
    from ucimlrepo import fetch_ucirepo

    churn = fetch_ucirepo(id=563)
    X = churn.data.features
    y = churn.data.targets

    assert X.index.equals(y.index)
    if not X.index.equals(y.index):
        raise ValueError("The indices of features and targets do not match.")
    combined = pd.concat([X, y], axis=1)

    return combined

def standardise_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return a copy with lowercase column names and normalized whitespace.
    """
    standardized_df = df.copy()
    standardized_df.columns = (
        standardized_df.columns.str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
    )
    logger.info(f"DONE: Standardisation of  column names")
    # detect name collisions and rename them
    if standardized_df.columns.duplicated().any():
        raise ValueError("Column name collision detected after standardization. Please check the column names.")
    return standardized_df

def save_data_parquet(
    df: pd.DataFrame,
    output_dir: Path,
    filename: str = "churn_data.parquet",
) -> Path:
    """
    Save the DataFrame as a Parquet file, creating output directories if needed.
    """
    file_path = output_dir / filename
    file_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(file_path, index=False)
    logger.info("Data saved to %s", file_path)
    return file_path

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
    # Fetch the churn data
    churn_data = fetch_churn_data()

    # Standardize column names
    churn_data_standardized = standardise_column_names(churn_data)

    # Save the standardized data as a Parquet file
    output_directory = Path("data/processed")
    save_data_parquet(churn_data_standardized, output_directory)