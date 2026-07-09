import pandas as pd

from enterprise_workflow.models import AccountRecord


def map_accounts(clients: pd.DataFrame) -> list[AccountRecord]:
    return [
        AccountRecord(
            account_id=str(row.account_id).strip(),
            case_number=str(row.case_number).strip(),
            business_analyst=str(row.business_analyst).strip(),
            developer=str(row.developer).strip(),
            group_name=str(row.group_name).strip(),
        )
        for row in clients.itertuples(index=False)
    ]