from pathlib import Path

import pandas as pd

from enterprise_workflow.ingestion.validators import validate_clients

from enterprise_workflow.ingestion.mapper import map_accounts


PROJECT_ROOT = Path(__file__).resolve().parents[3]
INPUT_FILE = PROJECT_ROOT / "sample_data" / "input" / "clients.xlsx"


def read_clients() -> pd.DataFrame:
    clients = pd.read_excel(INPUT_FILE)

    validate_clients(clients)

    return clients


if __name__ == "__main__":
    clients = read_clients()
    accounts = map_accounts(clients)

    for account in accounts:
        print(account)