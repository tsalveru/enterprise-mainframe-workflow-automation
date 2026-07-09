from abc import ABC, abstractmethod

from enterprise_workflow.models import AccountRecord, PortalUpdateResult


class PortalClient(ABC):
    @abstractmethod
    def update_account(self, account: AccountRecord) -> PortalUpdateResult:
        """Update one account in the enterprise portal."""
        raise NotImplementedError