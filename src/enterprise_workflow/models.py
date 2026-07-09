from dataclasses import dataclass


@dataclass(frozen=True)
class AccountRecord:
    account_id: str
    case_number: str
    business_analyst: str
    developer: str
    group_name: str

@dataclass(frozen=True)
class PortalUpdateResult:
    account_id: str
    success: bool
    fields_updated: tuple[str, ...]
    message: str