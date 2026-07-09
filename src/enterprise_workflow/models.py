from dataclasses import dataclass


@dataclass(frozen=True)
class AccountRecord:
    account_id: str
    case_number: str
    business_analyst: str
    developer: str
    group_name: str