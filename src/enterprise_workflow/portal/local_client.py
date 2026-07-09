from enterprise_workflow.models import AccountRecord, PortalUpdateResult
from enterprise_workflow.portal.base import PortalClient
from enterprise_workflow.portal.store import PortalStore


class LocalPortalClient(PortalClient):
    def __init__(self, store: PortalStore) -> None:
        self._store = store

    def update_account(self, account: AccountRecord) -> PortalUpdateResult:
        portal_account = self._store.get_account(account.account_id)

        if portal_account is None:
            return PortalUpdateResult(
                account_id=account.account_id,
                success=False,
                fields_updated=(),
                message="Account not found in local portal.",
            )

        fields_updated = []

        if portal_account.business_analyst != account.business_analyst:
            portal_account.business_analyst = account.business_analyst
            fields_updated.append("business_analyst")

        if portal_account.developer != account.developer:
            portal_account.developer = account.developer
            fields_updated.append("developer")

        if not fields_updated:
            return PortalUpdateResult(
                account_id=account.account_id,
                success=True,
                fields_updated=(),
                message="No portal update required.",
            )

        return PortalUpdateResult(
            account_id=account.account_id,
            success=True,
            fields_updated=tuple(fields_updated),
            message="Account updated successfully in local portal.",
        )