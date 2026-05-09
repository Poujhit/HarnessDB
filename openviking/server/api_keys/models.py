
""""""

from dataclasses import dataclass, field
from typing import Dict

from openviking.server.identity import AccountNamespacePolicy, Role


@dataclass
class UserKeyEntry:
    """"""

    account_id: str
    user_id: str
    role: Role
    key_or_hash: str
    is_hashed: bool


@dataclass
class AccountInfo:
    """"""

    created_at: str
    users: Dict[str, dict] = field(default_factory=dict)
    namespace_policy: AccountNamespacePolicy = field(default_factory=AccountNamespacePolicy)
