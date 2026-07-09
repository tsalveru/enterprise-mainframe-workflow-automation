from collections.abc import Iterable

from enterprise_workflow.models import AccountRecord, PortalUpdateResult
from enterprise_workflow.portal.base import PortalClient


class PortalService:
    def __init__(self, portal_client: PortalClient) -> None:
        self._portal_client = portal_client

    def update_accounts(
        self,
        accounts: Iterable[AccountRecord],
    ) -> list[PortalUpdateResult]:
        results = []

        for account in accounts:
            try:
                result = self._portal_client.update_account(account)
            except Exception as exc:
                result = PortalUpdateResult(
                    account_id=account.account_id,
                    success=False,
                    fields_updated=(),
                    message=f"Unexpected portal error: {exc}",
                )

            results.append(result)

        return results