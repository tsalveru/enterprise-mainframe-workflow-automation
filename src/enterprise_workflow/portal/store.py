from dataclasses import dataclass


@dataclass
class PortalAccount:
    account_id: str
    business_analyst: str
    developer: str


class PortalStore:
    def __init__(self, accounts: list[PortalAccount]) -> None:
        self._accounts = {
            account.account_id: account
            for account in accounts
        }

    def get_account(self, account_id: str) -> PortalAccount | None:
        return self._accounts.get(account_id)