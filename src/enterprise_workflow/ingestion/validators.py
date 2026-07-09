import pandas as pd

from enterprise_workflow.ingestion.schema import REQUIRED_COLUMNS


def validate_clients(clients: pd.DataFrame) -> None:
    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in clients.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if clients[list(REQUIRED_COLUMNS)].isnull().any().any():
        raise ValueError(
            "Input file contains empty values in required columns."
        )

    duplicate_account_ids = clients.loc[
        clients["account_id"].duplicated(keep=False),
        "account_id",
    ].tolist()

    if duplicate_account_ids:
        raise ValueError(
            f"Duplicate account_id values found: {duplicate_account_ids}"
        )