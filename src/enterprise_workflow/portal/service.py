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
        return [
            self._portal_client.update_account(account)
            for account in accounts
        ]