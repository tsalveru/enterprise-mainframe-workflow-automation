from enterprise_workflow.models import AccountRecord, PortalUpdateResult
from enterprise_workflow.portal.base import PortalClient


class LocalPortalClient(PortalClient):
    def update_account(self, account: AccountRecord) -> PortalUpdateResult:
        return PortalUpdateResult(
            account_id=account.account_id,
            success=True,
            fields_updated=("developer", "business_analyst"),
            message="Account updated successfully in local portal.",
        )