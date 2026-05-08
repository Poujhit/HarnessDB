
## Context

OpenViking  `UserIdentifier(account_id, user_id, agent_id)` PR

- **** `api_key`HMAC `openviking/server/auth.py`
- ** RBAC**
- ****`VikingFS._uri_to_path`  `viking:
- **VectorDB** `context` collection
- ****`OpenVikingService`  `_user`

 API Key RBAC

---


```
Request
  
  
[Auth Middleware]   API Key root key user key   (account_id, user_id, role)
  
  
[RBAC Guard]  
  
  
[RequestContext]  UserIdentifier + Role  FastAPI 
  
  
[Router]   RequestContext  Service
  
  
[Service Layer]  
  
   [VikingFS]   RequestContext _uri_to_path  account_id 
   [VectorDB]   collection account_id + owner_space 
```


- ** API Key **
- **account **AGFS  + VectorDB account_id 
- **user/agent **
- VikingFS  RequestContext 

---



|  |  |  |  |
|------|------|----------|----------|
| Root Key | `secrets.token_hex(32)` | role=ROOT | `ov.conf` server  |
| User Key (Legacy) | `secrets.token_hex(32)` | (account_id, user_id, role) | per-account `/{account_id}/_system/users.json` |
| User Key (New) | `base64url(account_id).base64url(user_id).base64url(secret)` | (account_id, user_id, role) | per-account `/{account_id}/_system/users.json` |

** API Key **`base64url(account_id).base64url(user_id).base64url(secret)`
-  key  account_id  user_id
-  secret  32 `secrets.token_hex(32)` base64url 
- key key  8 
-  key  key 

ADMIN / USER key  account 

**Key **
-  Argon2id  User Key `encryption.api_key_hashing.enabled` 
- `key_prefix` 8  + `key_hash`Argon2id 
-  key_prefix  entry Argon2id 

****
|  |  |  |  |  |
|--------|--------|------|--------|------|
| **** | `encryption.enabled` | AES-GCM |   |  |
| **API key ** | `encryption.api_key_hashing.enabled` | Argon2id |   |  API key  |

****`encryption.api_key_hashing.enabled = false`
- API key  JSON 
-  AES-GCM 
- `ov admin list-users`  API key


 key account  `users.json`

****`generate_api_key(account_id, user_id)`  `base64url(account_id).base64url(user_id).base64url(secret)`
****`secrets.token_hex(32)`  `7f3a9c1e...`
**** root key        

****

```
1. Root  acme alice  admin
   POST /api/v1/admin/accounts  {"account_id": "acme", "admin_user_id": "alice"}
     +  alice(role=admin) +  alice  user key: YWNtZQ==.YWxpY2U=.OWFmZTEyMjc2YTU3Njkz...

2. alice  key  API
   GET /api/v1/fs/ls?uri=viking://  -H "X-API-Key: YWNtZQ==.YWxpY2U=.OWFmZTEyMjc2YTU3Njkz..."    200 OK
     key  account_id="acme", user_id="alice" secret

3. aliceadmin bob
   POST /api/v1/admin/accounts/acme/users  {"user_id": "bob"}        +  key: YWNtZQ==.Ym9i.5b2a...

4. bob  keyalice  key  key 
   POST /api/v1/admin/accounts/acme/users/bob/key                   YWNtZQ==.Ym9i.ZWgyZDRm... key
   bob  key   401

5. bob  key    bob

6. alice  bob
   DELETE /api/v1/admin/accounts/acme/users/bob                      key 
   bob  key   /  401
```


- **Root Key**`ov.conf`  `server` 
- ****AGFS `/_system/accounts.json`
- **Per-account **AGFS `/{account_id}/_system/users.json`



```json
{
    "accounts": {
        "default": { "created_at": "2026-02-13T00:00:00Z" },
        "acme": { "created_at": "2026-02-13T10:00:00Z" }
    }
}

{
    "users": {
        "alice": { "role": "admin", "key": "YWNtZQ==.YWxpY2U=.OWFmZTEy..." },
        "bob":   { "role": "user",  "key": "YWNtZQ==.Ym9i.ZWgyZDRm..." }
    }
}

{
    "users": {
        "alice": { "role": "admin", "key": "$argon2id$v=19$m=65536,t=3,p=2$...", "key_prefix": "YWNtZQ==" },
        "bob":   { "role": "user",  "key": "$argon2id$v=19$m=65536,t=3,p=2$...", "key_prefix": "YWNtZQ==" }
    }
}
```

 account  `users.json`  key  (account_id, user_id, role)  account 

** AGFS**User key  Admin API  ov.conf AGFS  server  AGFS 


API Key 

```
openviking/server/api_keys/
 __init__.py
 legacy.py
 new.py
```

**`__init__.py`**
```python
from .new import NewAPIKeyManager as APIKeyManager

from .new import is_new_format_key, parse_api_key, generate_api_key
from .legacy import LegacyAPIKeyManager
```

** APIKeyManager**
```python
class APIKeyManager:
    """API Key """

    def __init__(self, root_key: str, viking_fs: VikingFS, api_key_hashing_enabled: bool = False)
    async def load()
    def resolve(api_key: str) -> ResolvedIdentity
    async def create_account(account_id: str, admin_user_id: str, namespace_policy=None) -> str
    async def delete_account(account_id: str)
    async def register_user(account_id, user_id, role="user") -> str
    async def remove_user(account_id, user_id)
    async def regenerate_key(account_id, user_id) -> str
    async def set_role(account_id, user_id, role)
    def get_accounts() -> list
    def get_users(account_id) -> list
    def get_account_policy(account_id) -> AccountNamespacePolicy
```

** Key **
```python
def is_new_format_key(api_key: str) -> bool
def parse_api_key(api_key: str) -> Tuple[str, str, str]  # (account_id, user_id, secret)
def generate_api_key(account_id: str, user_id: str) -> str
```

****
- `resolve()`  key 
- `regenerate_key()`  key key 
-  Legacy 

---



 `openviking/server/identity.py`

```python
class Role(str, Enum):
    ROOT = "root"
    ADMIN = "admin"
    USER = "user"


@dataclass
class ResolvedIdentity:
    role: Role
    account_id: Optional[str] = None
    user_id: Optional[str] = None
    agent_id: Optional[str] = None


@dataclass
class RequestContext:
    user: UserIdentifier  # account_id + user_id + agent_id
    role: Role
```


1.  `X-API-Key`  `Authorization: Bearer`  Key
2.  `root_api_key` **dev ** `(role=ROOT, account_id="default", user_id="default")`
3. Key  token
   - HMAC  root key   role=ROOT
   -  user key    (account_id, user_id, role)role  ADMIN  USER
   -   401 Unauthorized
4.  `X-OpenViking-Agent` header  `agent_id` `"default"`
5.  `RequestContext(UserIdentifier(account_id, user_id, agent_id), role)`


 `openviking/server/auth.py`

```python
async def resolve_identity(request, x_api_key, authorization, x_openviking_agent) -> ResolvedIdentity
def require_role(*roles) -> Depends
def get_request_context(identity) -> RequestContext
```

 Router  `Depends(verify_api_key)`  `Depends(get_request_context)`

---



 ROOT / ADMIN / USER ADMIN  account  key  keyroot/user+ 

1. ****ROOT  account  admin  admin  user keyROOT 
2. ** admin ** account  adminROOT /
3. ****user key admin  account  accountroot key 
4. ****ADMIN  account USER 


|  |  |  |
|------|------|------|
| ROOT |  | / admin |
| ADMIN |  |  account  User Key |
| USER |  |  user/agent/session scope + account  resources |



|  | ROOT | ADMIN | USER |
|------|------|-------|------|
| / | Y | N | N |
|  admin | Y | N | N |
| / | Y | Y ( account) | N |
| / User Key | Y | Y ( account) | N |
| FS  (own scope) | Y | Y | Y |
|  account  | Y | N | N |
| VectorDB  | Y () | Y ( account) | Y ( account) |
| Session  | Y | Y ( account ) | Y () |
|  | Y | Y | N |


Agent  `memory.agent_scope_mode` 

-  `user+agent` `user_id + agent_id`  agent 
-  `agent` `agent_id`  agent_id  agent 

```
# memory.agent_scope_mode = "user+agent"
/{account_id}/agent/{md5(user_id:agent_id)[:12]}/memories/cases/
/{account_id}/agent/{md5(user_id:agent_id)[:12]}/skills/
/{account_id}/agent/{md5(user_id:agent_id)[:12]}/instructions/

# memory.agent_scope_mode = "agent"
/{account_id}/agent/{md5(agent_id)[:12]}/memories/cases/
/{account_id}/agent/{md5(agent_id)[:12]}/skills/
/{account_id}/agent/{md5(agent_id)[:12]}/instructions/
```

alice  bob  agent_id  agent  `memory.agent_scope_mode`

### 4.4 Admin API

 Router: `openviking/server/routers/admin.py`

```
POST   /api/v1/admin/accounts                               +  admin (ROOT)
GET    /api/v1/admin/accounts                               (ROOT)
DELETE /api/v1/admin/accounts/{account_id}                  (ROOT)
POST   /api/v1/admin/accounts/{account_id}/users            (ROOT, ADMIN)
DELETE /api/v1/admin/accounts/{account_id}/users/{uid}      (ROOT, ADMIN)
GET    /api/v1/admin/accounts/{account_id}/users/{uid}/key  User Key (ROOT, ADMIN)
PUT    /api/v1/admin/accounts/{account_id}/users/{uid}/role  (ROOT)
```

---



accountuseragent

- **account**
- **user** account session 
- **agent** account agent  user_id + agent_id  `memory.agent_scope_mode="agent"`  agent_id  4.3

**Space **`UserIdentifier`  `user_space_name()`  `agent_space_name()`

```python
def user_space_name(self) -> str:
    """ space agent_id"""
    return f"{self._account_id}_{hashlib.md5(self._user_id.encode()).hexdigest()[:8]}"


def agent_space_name(self) -> str:
    """Agent  space memory.agent_scope_mode """
    if config.memory.agent_scope_mode == "agent":
        return hashlib.md5(self._agent_id.encode()).hexdigest()[:12]
    return hashlib.md5(f"{self._user_id}:{self._agent_id}".encode()).hexdigest()[:12]
```


| scope | AGFS  |  |  |
|-------|-----------|----------|------|
| `user/memories` | `/{account_id}/user/{user_space}/memories/` | account + user |  |
| `agent/memories` | `/{account_id}/agent/{agent_space}/memories/` | account + agent scope | agent  `memory.agent_scope_mode`  |
| `agent/skills` | `/{account_id}/agent/{agent_space}/skills/` | account + agent scope | agent  `memory.agent_scope_mode`  |
| `agent/instructions` | `/{account_id}/agent/{agent_space}/instructions/` | account + agent scope | agent  `memory.agent_scope_mode`  |
| `resources/` | `/{account_id}/resources/` | account | account  |
| `session/` | `/{account_id}/session/{user_space}/{session_id}/` | account + user |  |
| `redo/` | `/{account_id}/_system/redo/` | account |  redo  |
| `_system/` | `/_system/` |  |  |
| `_system/`per-account | `/{account_id}/_system/` | account |  |


****: `openviking/storage/viking_fs.py`

VikingFS 

****
1. `ls``read``write`  `ctx: RequestContext` 
2.  `ctx.account_id`  account_id
3. `_uri_to_path``_path_to_uri``_collect_uris`  `account_id: str`  ctx

**URI  AGFS ** account_id 

```
viking://user/{user_space}/memories/x + account_id="acme"
 /local/acme/user/{user_space}/memories/x
```

**AGFS   URI ** account_id 

```
/local/acme/user/{user_space}/memories/x + account_id="acme"
 viking://user/{user_space}/memories/x
```

 URI  account_idaccount_id  AGFS 

```python
async def ls(self, uri: str, ctx: RequestContext) -> List[str]:
    path = self._uri_to_path(uri, account_id=ctx.account_id)
    entries = await self._agfs.ls(path)
    uris = [self._path_to_uri(e, account_id=ctx.account_id) for e in entries]
    return [u for u in uris if self._is_accessible(u, ctx)]


def _uri_to_path(self, uri: str, account_id: str = "") -> str:
    remainder = uri[len("viking://") :].strip("/")
    if account_id:
        return f"/local/{account_id}/{remainder}" if remainder else f"/local/{account_id}"
    return f"/local/{remainder}" if remainder else "/local"


def _path_to_uri(self, path: str, account_id: str = "") -> str:
    inner = path[len("/local/") :]  # "acme/user/{space}/memories/x"
    if account_id and inner.startswith(account_id + "/"):
        inner = inner[len(account_id) + 1 :]  # "user/{space}/memories/x"
    return f"viking://{inner}"
```


user/agent **** `viking:

****

```
ls viking:
ls viking:
ls viking:

ls viking:
ls viking:
```

****VikingFS  `_is_accessible()` 

```python
def _is_accessible(self, uri: str, ctx: RequestContext) -> bool:
    """ URI"""
    if ctx.role in (Role.ROOT, Role.ADMIN):
        return True

    space_in_uri = self._extract_space_from_uri(uri)
    if space_in_uri is None:
        return True

    return space_in_uri in (
        ctx.user.user_space_name(),
        ctx.user.agent_space_name(),
    )
```

- ****`ls``tree``glob`AGFS  `_is_accessible` 
- ****`read``write``mkdir`  `_is_accessible` 
- ** ACL**`_is_accessible`  ACL  5.7


****: `openviking/storage/collection_schemas.py`

 `context` collectionschema 

- `account_id`stringaccount 
- `owner_space`stringuser/agent  `user_space_name()`  `agent_space_name()`

 retriever  ctx 

|  |  |
|------|---------|
| ROOT |  |
| ADMIN | `account_id` = ctx.account_id |
| USER | `account_id` = ctx.account_id AND `owner_space` IN (ctx.user.user_space_name(), ctx.user.agent_space_name()) |

`Context`  `account_id`  `owner_space` `EmbeddingMsgConverter`  VectorDB`owner_space` 


****: `openviking/core/directories.py`

-  account `viking:
-  user space `viking:
- agent  agent space `viking:


 alice  resources  bob

** a ACL **

 ACL AGFS  VectorDB

```
{ "grantee_space": "bob_user_space", "granted_uri_prefix": "viking://resources/{alice_space}/project-x" }

1.  space own spaces +  ACL  spaces
2. VectorDB filter: owner_space IN [bob_user_space, bob_agent_space, alice_user_space]
3. VikingFS _is_accessible:  own space OR ACL 
```

/

** bVectorDB  `shared_spaces` **

**** `shared_spaces`  space 

```
{ "uri": "viking://resources/{alice_space}/project-x", "owner_space": "alice_space", "shared_spaces": ["bob_space"] }

_is_accessible : owner_space  OR space in shared_spaces
```

 ACL  shared_spaces

 ACL 

---



```json
{
  "server": {
    "host": "0.0.0.0",
    "port": 1933,
    "root_api_key": "your-secret-root-key",
    "cors_origins": ["*"]
  }
}
```

****: `openviking/server/config.py`

```python
@dataclass
class ServerConfig:
    host: str = "0.0.0.0"
    port: int = 1933
    root_api_key: Optional[str] = None
    cors_origins: List[str] = field(default_factory=lambda: ["*"])
```

- `root_api_key` `api_key` ROOT  None 
-  `private_key`User Key  `multi_tenant`

---


 `account_id`  `user_id` API Key  `api_key`  `agent_id`

|  |  |  |
|------|---------|---------|
|  |  UserIdentifier |  API Key  |
|  | url, api_key, account_id, user_id | url, api_key |
|  | agent_id | agent_id |
|  header | `X-OpenViking-User` + `X-OpenViking-Agent` |  `X-OpenViking-Agent` |

### 7.1 Python SDK

****: `openviking_cli/client/http.py`, `openviking_cli/client/sync_http.py`

```python
client = ov.SyncHTTPClient(
    url="http://localhost:1933",
    api_key="7f3a9c1e...",
    agent_id="coding-agent",
)
```

### 7.2 CLI

****: `openviking_cli/session/user_id.py`

`ovcli.conf`  `agent_id` 

```json
{
  "url": "http://localhost:1933",
  "api_key": "7f3a9c1e...",
  "agent_id": "coding-agent",
  "output": "table"
}
```

CLI  `X-OpenViking-Agent` header  agent_id `account_id`  `user_id`


 `UserIdentifier` API Key 

```python
client = ov.Client(path="/data/openviking")

from openviking_cli.session.user_id import UserIdentifier

user = UserIdentifier("acme", "alice", "coding-agent")
client = ov.Client(path="/data/openviking", user=user)
```

 `UserIdentifier`  `RequestContext`  Service  HTTP 

---


****


 account default

```
/local/{account_id}/resources/...
/local/{account_id}/user/{user_space}/memories/...
/local/{account_id}/agent/{agent_space}/memories/...
```

 `/local/resources/...` 


|  |  |
|------|------|
|  `root_api_key` | Dev  default account + default user + ROOT  |
|  `root_api_key` |  API Key  account  |

** VectorDB schema**
- Dev  Key
-  Key 

VikingFS  VectorDB 




|  |  |  |
|------|--------|--------|
| resources | `/local/resources/...` | `/local/default/resources/...` |
| user memories | `/local/user/memories/...` | `/local/default/user/{default_space}/memories/...` |
| agent data | `/local/agent/memories/...` | `/local/default/agent/{default_space}/memories/...` |
| session | `/local/session/...` | `/local/default/session/{default_space}/...` |
| VectorDB |  `account_id`  |  `account_id="default"` + `owner_space` |

 `default` account + `default` user

 CLI Phase 2 

```bash
python -m openviking migrate
```


1. `/local/resources/`  `/local/default/` 
2.  default account 
3.  AGFS 
4. Batch update VectorDB  `account_id`  `owner_space` 
5. 

     `migrate`    

---



`T1  T3  T2  T4  T5  T10/T11   T12  T16-P1  T17-P1  T14-P1`

---


**** `openviking/server/identity.py`



```python
from enum import Enum
from dataclasses import dataclass
from typing import Optional
from openviking.session.user_id import UserIdentifier


class Role(str, Enum):
    ROOT = "root"
    ADMIN = "admin"
    USER = "user"


@dataclass
class ResolvedIdentity:
    """ API Key """

    role: Role
    account_id: Optional[str] = None
    user_id: Optional[str] = None
    agent_id: Optional[str] = None


@dataclass
class RequestContext:
    """ Router  Service  VikingFS """

    user: UserIdentifier
    role: Role

    @property
    def account_id(self) -> str:
        return self.user.account_id
```

****`RequestContext`  `ResolvedIdentity` `ResolvedIdentity`  auth  `RequestContext` `ResolvedIdentity`  OptionalROOT  account_id `RequestContext.user`  `UserIdentifier` ROOT `account_id="default"`

---


**** `openviking/server/config.py`



```python
@dataclass
class ServerConfig:
    host: str = "0.0.0.0"
    port: int = 1933
    api_key: Optional[str] = None
    cors_origins: List[str] = field(default_factory=lambda: ["*"])


@dataclass
class ServerConfig:
    host: str = "0.0.0.0"
    port: int = 1933
    root_api_key: Optional[str] = None
    cors_origins: List[str] = field(default_factory=lambda: ["*"])
```

`load_server_config()` 
```python
config = ServerConfig(
    host=server_data.get("host", "0.0.0.0"),
    port=server_data.get("port", 1933),
    root_api_key=server_data.get("root_api_key"),
    cors_origins=server_data.get("cors_origins", ["*"]),
)
```

---

#### T2: API Key Manager

**** `openviking/server/api_keys.py`  `openviking/server/api_keys/` T1


Per-account 

```python
{
    "accounts": {
        "default": {"created_at": "2026-02-12T10:00:00Z"},
        "acme": {"created_at": "2026-02-13T08:00:00Z"},
    }
}

{
    "users": {
        "alice": {"role": "admin", "key": "YWNtZQ==.YWxpY2U=.OWFmZTEy..."},
        "bob": {"role": "user", "key": "YWNtZQ==.Ym9i.ZWgyZDRm..."},
    }
}

{
    "users": {
        "alice": {"role": "admin", "key": "$argon2id$v=19$...", "key_prefix": "YWNtZQ=="},
        "bob": {"role": "user", "key": "$argon2id$v=19$...", "key_prefix": "YWNtZQ=="},
    }
}
```

 account 
```python
self._prefix_index: Dict[str, List[UserKeyEntry]] = {}  # {key_prefix -> [entries]}
self._accounts: Dict[str, AccountInfo] = {}  # {account_id -> AccountInfo(users)}
```


**`__init__(root_key, viking_fs, api_key_hashing_enabled=False)`**
-  root_key
-  VikingFS  AGFS URL
-  Argon2id 

**`async load()`**
-  AGFS  `/_system/accounts.json` default account
-  account `/{account_id}/_system/users.json`
- key  8   [UserKeyEntry]
- plaintext key  hashed key api_key_hashing_enabled=True 

**`resolve(api_key) -> ResolvedIdentity`**
```
if hmac.compare_digest(key, self._root_key):
     ResolvedIdentity(role=ROOT)

if is_new_format_key(api_key):
    try:
        account_id, user_id, secret = parse_api_key(api_key)
        account = self._accounts.get(account_id)
        if account and user_id in account.users:
            if verify_secret(api_key, account.users[user_id]):
                 ResolvedIdentity(role, account_id, user_id)
    except:
        pass

key_prefix = key[:8]
for entry in self._prefix_index.get(key_prefix, []):
    if verify_api_key(key, entry):
         ResolvedIdentity(role=entry.role, account_id=entry.account_id, user_id=entry.user_id)

raise UnauthenticatedError
```

**`async create_account(account_id, admin_user_id, namespace_policy=None) -> str`**
-  account_id 
-  account_id 
-  account  `_accounts`
-  admin  `generate_api_key(account_id, admin_user_id)`
-  namespace_policy
-  `/_system/accounts.json``/{account_id}/_system/users.json`  setting.json
-  admin  user key

**`async delete_account(account_id)`**
-  `_accounts` 
-  `_prefix_index`  account  key
-  `/_system/accounts.json` 
- ****AGFS  VectorDB  Admin Router 

**`async register_user(account_id, user_id, role="user") -> str`**
-  account_id 
-  `generate_api_key(account_id, user_id)`
-  account 
-  `/{account_id}/_system/users.json`
-  user key

**`async remove_user(account_id, user_id)`**
-  account 
-  `/{account_id}/_system/users.json`

**`async regenerate_key(account_id, user_id) -> str`**
-  key 
-  `generate_api_key(account_id, user_id)`
- 
-  `/{account_id}/_system/users.json`
-  key

**`async set_role(account_id, user_id, role)`**
-  ROOT 
-  role
-  `/{account_id}/_system/users.json`


- `LegacyAPIKeyManager`  `api_keys/legacy.py` 
- `NewAPIKeyManager`  key 
- `regenerate_key()`  key 

---


**** `openviking/server/auth.py`T1, T2, T3

 `verify_api_key()``get_user_header()``get_agent_header()`

**`resolve_identity(request, x_api_key, authorization, x_openviking_agent) -> ResolvedIdentity`**
```
1. api_key_manager = request.app.state.api_key_manager
2.  api_key_manager  Nonedev  root_api_key
    ResolvedIdentity(role=ROOT, account_id="default", user_id="default", agent_id="default")
3.  keyX-API-Key  Bearer
4. identity = api_key_manager.resolve(key)
   -  HMAC  root key   role=ROOT
   -  user key    account_id, user_id, role(ADMIN/USER)
   -   401
5. identity.agent_id = x_openviking_agent or "default"
6.  identity
```

**`get_request_context(identity: ResolvedIdentity = Depends(resolve_identity)) -> RequestContext`**
```
account_id = identity.account_id or "default"
user_id = identity.user_id or "default"
agent_id = identity.agent_id or "default"
return RequestContext(
    user=UserIdentifier(account_id, user_id, agent_id),
    role=identity.role,
)
```

**`require_role(*allowed_roles) -> dependency`**
```python
def require_role(*allowed_roles: Role):
    async def _check(ctx: RequestContext = Depends(get_request_context)):
        if ctx.role not in allowed_roles:
            raise PermissionDeniedError(f"Requires role: {allowed_roles}")
        return ctx

    return _check
```

---


**** `openviking/server/app.py`T2, T4

 `create_app()`  `lifespan()`

```python
app.state.api_key = config.api_key

if config.root_api_key:
    api_key_manager = APIKeyManager(
        root_key=config.root_api_key,
        agfs_url=service._agfs_url,
    )
    await api_key_manager.load()
    app.state.api_key_manager = api_key_manager
else:
    app.state.api_key_manager = None

app.include_router(admin_router)
```

 `app.state.api_key`

****APIKeyManager  service.initialize()  AGFS URL
1. `service = OpenVikingService()`   AGFS
2. `await service.initialize()`   VikingFS/VectorDB
3. `api_key_manager = APIKeyManager(agfs_url=service._agfs_url)`   AGFS  accounts.json + users.json
4. `await api_key_manager.load()`

---


****`server/routers/`  routerT4


 router  `verify_api_key`  `get_request_context` **service **ctx 

```python
@router.get("/ls")
async def ls(uri: str, _: bool = Depends(verify_api_key)):
    service = get_service()
    result = await service.fs.ls(uri)
    ...


@router.get("/ls")
async def ls(uri: str, _ctx: RequestContext = Depends(get_request_context)):
    service = get_service()
    result = await service.fs.ls(uri)
    ...
```


Service  ctx  service 

```python
async def ls(uri: str, ctx: RequestContext = Depends(get_request_context)):
    service = get_service()
    result = await service.fs.ls(uri, ctx=ctx)
    ...
```


| Router  |  |  |
|-------------|---------|------|
| `filesystem.py` | ~10 | ls, tree, stat, mkdir, rm, mv, glob  |
| `content.py` | ~3 | read, abstract, overview |
| `search.py` | ~2 | find, search |
| `resources.py` | ~2 | add_resource, add_skill |
| `sessions.py` | ~5 | create, list, get, delete, extract, add_message |
| `relations.py` | ~3 | relations, link, unlink |
| `pack.py` | ~2 | export, import |
| `system.py` | ~1 | health ctx |
| `debug.py` | ~3 | status, observer  |
| `observer.py` | ~1 |  |

---

#### T11: Admin Router

**** `openviking/server/routers/admin.py`T2, T4


**POST /api/v1/admin/accounts**   +  admin
```
require_role(ROOT)
{"account_id": "acme_corp", "admin_user_id": "alice"}

  1. api_key_manager.create_account(account_id, admin_user_id)  admin_user_key
  2.  AGFS  DirectoryInitializer
{"account_id": "acme_corp", "admin_user_id": "alice", "user_key": "<random_token>"}
```

**GET /api/v1/admin/accounts**  
```
require_role(ROOT)
 api_key_manager._accounts
[{"account_id": "acme_corp", "created_at": "...", "user_count": 2}, ...]
```

**DELETE /api/v1/admin/accounts/{account_id}**  
```
require_role(ROOT)

  1. api_key_manager.delete_account(account_id)
  2.  AGFSrm -r /{account_id}/  VikingFS
  3.  VectorDB account_id=X 
{"deleted": true}
```

**POST /api/v1/admin/accounts/{account_id}/users**  
```
require_role(ROOT, ADMIN)
ADMIN  account
{"user_id": "bob", "role": "user"}
api_key_manager.register_user(account_id, user_id, role)  user_key
{"account_id": "acme_corp", "user_id": "bob", "user_key": "<random_token>"}
```

**DELETE /api/v1/admin/accounts/{account_id}/users/{uid}**  
```
require_role(ROOT, ADMIN)
ADMIN  account
api_key_manager.remove_user(account_id, uid)
{"deleted": true}
```

**PUT /api/v1/admin/accounts/{account_id}/users/{uid}/role**  
```
require_role(ROOT)
{"role": "admin"}
api_key_manager.set_role(account_id, uid, role)
{"account_id": "acme_corp", "user_id": "bob", "role": "admin"}
```

**POST /api/v1/admin/accounts/{account_id}/users/{uid}/key**   User Key
```
require_role(ROOT, ADMIN)
ADMIN  account
api_key_manager.regenerate_key(account_id, uid)  new_key key 
{"user_key": "<random_token>"}
```

 `server/routers/__init__.py`  `server/app.py`

---



****`openviking_cli/client/http.py`, `openviking_cli/client/sync_http.py`T4

HTTP  `agent_id`  `X-OpenViking-Agent` header 

```python
def __init__(self, url=None, api_key=None, agent_id=None):
    self._agent_id = agent_id


headers = {}
if self._api_key:
    headers["X-API-Key"] = self._api_key
if self._agent_id:
    headers["X-OpenViking-Agent"] = self._agent_id
```

 API Key  `UserIdentifier`


****`openviking/client/local.py`T9

 `UserIdentifier` API Key 

```python
def __init__(self, path=None, user: UserIdentifier = None):
    self._service = OpenVikingService(path=path)
    self._ctx = RequestContext(
        user=user or UserIdentifier.the_default_user(),
        role=Role.ROOT,
    )

async def ls(self, uri, ...):
    return await self._service.fs.ls(uri, ctx=self._ctx)
```

 API Key  account_id 

---


****`docs/en/` + `docs/zh/` T4, T11, T12

Phase 1  API 

|  |  |
|------|------|
| `guides/01-configuration.md` | server  `api_key`  `root_api_key`ovcli.conf  `agent_id`  |
| `guides/04-authentication.md` | root key / user keyRBAC Admin API  key  |
| `guides/03-deployment.md` |  `root_api_key` `agent_id` |
| `api/01-overview.md` |  `agent_id` Admin API  |
| `getting-started/03-quickstart-server.md` |  `root_api_key` + `agent_id` |

---


****`examples/` T4, T11, T12

Phase 1 

|  |  |
|------|------|
| `examples/ov.conf.example` | `api_key`  `root_api_key` |
| `examples/server_client/ov.conf.example` |  |
| `examples/server_client/client_sync.py` |  `--agent-id`  |
| `examples/server_client/client_async.py` |  `agent_id`  |
| `examples/server_client/client_cli.sh` |  `X-OpenViking-Agent` header  |
| `examples/server_client/ovcli.conf.example` |  `agent_id`  |

 `examples/multi_tenant/`

```
examples/multi_tenant/
 README.md
 ov.conf.example
 admin_workflow.py
 admin_workflow.sh
 user_workflow.py
```

`admin_workflow.py` 
- ROOT  admin
- Admin  user  user key
- 
- 

`user_workflow.py` 
-  user key  server
- ls, add_resource, find, session
-  admin API  403

---


**T14a: APIKeyManager **
- root key /
- user key admin/user
- / key 
- key  key 
- per-account users.json 
- create_account  admin

**T14b: **
- resolve_identity root key   ROOTuser key   ADMIN/USER
- user key  ADMIN  USER  role
- dev  root_api_key
- require_role 
-  key /  key 

**T14e: **
-  dev mode root_api_key

---


`T6/T7   T8  T9  T13  T15  T16-P2  T17-P2  T14-P2`

---


**** `openviking/storage/viking_fs.py`T1


VikingFS  `ctx: RequestContext` 

|  |  `_uri_to_path` |  |
|------|---------------------|------|
| `read(uri, ctx)` | Y | |
| `write(uri, data, ctx)` | Y | |
| `mkdir(uri, ctx, ...)` | Y | |
| `rm(uri, ctx, ...)` | Y | |
| `mv(old_uri, new_uri, ctx)` | Y | |
| `grep(uri, pattern, ctx, ...)` | Y | |
| `stat(uri, ctx)` | Y | |
| `glob(pattern, uri, ctx)` | Y tree | |
| `tree(uri, ctx)` | Y | |
| `ls(uri, ctx)` | Y | |
| `find(query, ctx, ...)` | N _uri_to_path retriever  ctx | |
| `search(query, ctx, ...)` | N | |
| `abstract(uri, ctx)` | Y | |
| `overview(uri, ctx)` | Y | |
| `relations(uri, ctx)` | Y | |
| `link(from_uri, uris, ctx, ...)` | Y | |
| `unlink(from_uri, uri, ctx)` | Y | |
| `write_file(uri, content, ctx)` | Y | |
| `read_file(uri, ctx)` | Y | |
| `read_file_bytes(uri, ctx)` | Y | |
| `write_file_bytes(uri, content, ctx)` | Y | |
| `append_file(uri, content, ctx)` | Y | |
| `move_file(from_uri, to_uri, ctx)` | Y | |
| `write_context(uri, ctx, ...)` | Y | |
| `read_batch(uris, ctx, ...)` | Y | |


`_uri_to_path`  `_path_to_uri`  account_id 

```python
def _uri_to_path(self, uri: str, account_id: str = "") -> str:
    remainder = uri[len("viking://") :].strip("/")
    if account_id:
        return f"/local/{account_id}/{remainder}" if remainder else f"/local/{account_id}"
    return f"/local/{remainder}" if remainder else "/local"


def _path_to_uri(self, path: str, account_id: str = "") -> str:
    if path.startswith("viking://"):
        return path
    elif path.startswith("/local/"):
        inner = path[7:]
        if account_id and inner.startswith(account_id + "/"):
            inner = inner[len(account_id) + 1 :]
        return f"viking://{inner}"
    ...
```


 `_collect_uris`, `_delete_from_vector_store`, `_update_vector_store_uris`, `_ensure_parent_dirs`, `_read_relation_table`, `_write_relation_table`  ctx `_uri_to_path`  AGFS path

 `_collect_uris`  `_path_to_uri`  account_id  URI   account_id  ctx 

**** `account_id: str = ""`  ctx `ctx.account_id` 

---


**** `openviking/storage/collection_schemas.py`

 `context_collection()`  Fields 

```python
{"FieldName": "account_id", "FieldType": "string"},
```

 `id` `uri` 

 `TextEmbeddingHandler.on_dequeue()``inserted_data`  `account_id` T8  EmbeddingMsg  schema 

---


****`retrieve/hierarchical_retriever.py`, `core/context.py`T1, T7


`openviking/core/context.py`  `Context` 

```python
account_id: str = ""
owner_space: str = ""
```

`to_dict()` `EmbeddingMsgConverter.from_context()`  VectorDB

 Context  RequestContext 
- `ResourceService` / `SkillProcessor`  `account_id=ctx.account_id`, `owner_space=ctx.user.user_space_name()`  `agent_space_name()` scope
- `MemoryExtractor.create_memory()`  
- `DirectoryInitializer._ensure_directory()`  


`retrieve/hierarchical_retriever.py`  `retrieve()`  `ctx: RequestContext`  5.5

```python
async def retrieve(self, query: TypedQuery, ctx: RequestContext, ...) -> QueryResult:
    filters = []
    if ctx.role == Role.ADMIN:
        filters.append({"op": "must", "field": "account_id", "conds": [ctx.account_id]})
    elif ctx.role == Role.USER:
        filters.append({"op": "must", "field": "account_id", "conds": [ctx.account_id]})
        filters.append({"op": "must", "field": "owner_space",
                        "conds": [ctx.user.user_space_name(), ctx.user.agent_space_name()]})
```

`VikingFS.find()`, `VikingFS.search()` ctx 

---


****`service/core.py`  `service/fs_service.py`, `service/search_service.py`, `service/session_service.py`, `service/resource_service.py`, `service/relation_service.py`, `service/pack_service.py`, `service/debug_service.py`T1, T6


`OpenVikingService.__init__()`  `self._user`
`set_dependencies()`  `user=self.user` 


 sub-service 
```python
class XXXService:
    def set_dependencies(self, viking_fs, ..., user=None):
        self._viking_fs = viking_fs
        self._user = user

    async def some_method(self, ...):
```


```python
class XXXService:
    def set_dependencies(self, viking_fs, ...):
        self._viking_fs = viking_fs

    async def some_method(self, ..., ctx: RequestContext):
```


**FSService**`service/fs_service.py`
- `ls(uri)`, `tree(uri)`, `stat(uri)`, `mkdir(uri)`, `rm(uri)`, `mv(old, new)`, `read(uri)`, `abstract(uri)`, `overview(uri)`, `grep(uri, pattern)`, `glob(pattern, uri)`
-  `ctx`  VikingFS 

**SearchService**`service/search_service.py`
- `find(query, ...)`, `search(query, ...)`
-  `ctx` VikingFS.find/search

**SessionService**`service/session_service.py`
- `session(session_id)`, `sessions()`, `delete(session_id)`, `extract(session_id)`  `self._user`
-  `ctx` Session  ctx  userextract  ctx.user  compressor
- session  `viking://session/{ctx.user.user_space_name()}/{session_id}`

**ResourceService**`service/resource_service.py`
- `add_resource(...)`, `add_skill(...)`  `self._user`
-  `ctx` Context  `account_id=ctx.account_id`, `owner_space=ctx.user.agent_space_name()`agent scope
-  `viking:

**RelationService**`service/relation_service.py`
- `relations(uri)`, `link(from, to)`, `unlink(from, to)`
-  `ctx` VikingFS

**PackService**`service/pack_service.py`
- `export_ovpack(uri)`, `import_ovpack(data)`
-  `ctx` VikingFS

**DebugService**`service/debug_service.py`
- `get_status()`, `observer` 
-  ctx health check observer 

---


****`core/directories.py`T6, T8


`DirectoryInitializer`  `service.initialize()` 

1. ** account **Admin API T11  account `viking:
2. ****   user space `viking:
3. **agent **   agent space `viking:

 `ctx: RequestContext`

```python
async def initialize_account_directories(self, ctx: RequestContext) -> int:
    """ account """
    ...


async def initialize_user_directories(self, ctx: RequestContext) -> int:
    """ user space """
    ...


async def initialize_agent_directories(self, ctx: RequestContext) -> int:
    """ agent space """
    ...
```

`_ensure_directory`  `_create_agfs_structure` 
-  ctx  account_id  VikingFS
-  Context  `account_id`  `owner_space` VectorDB 

---


**** `openviking/cli/migrate.py`T6, T7

 `python -m openviking migrate` 


1. ****`/local/resources/`  `/local/default/` 
2. **AGFS **
   - `/local/resources/...`  `/local/default/resources/...`
   - `/local/user/...`  `/local/default/user/{default_user_space}/...`
   - `/local/agent/...`  `/local/default/agent/{default_agent_space}/...`
   - `/local/session/...`  `/local/default/session/{default_space}/...`
3. **VectorDB **batch update  `account_id="default"`  `owner_space={default_space}`
4. ****


- 
- 
-  `--dry-run` 

---


****`docs/en/` + `docs/zh/` T6, T8, T15

Phase 2 

|  |  |
|------|------|
| `concepts/01-architecture.md` |  |
| `concepts/05-storage.md` | URI  AGFS  account_id  |
| `concepts/04-viking-uri.md` | URI  account  |
| `about/02-changelog.md` |  |

---


****`examples/` T6, T9

Phase 2 

|  |  |
|------|------|
| `examples/multi_tenant/isolation_demo.py` | **** account/user  |
| `examples/multi_tenant/agent_sharing_demo.py` | **** account  agent  |
| `examples/quick_start.py` |  `UserIdentifier`  |

`isolation_demo.py` 
- ROOT  account
-  account  user  resources  memories
-  account A  user  account B 
-  account  user  memories 
-  resources  account 

`agent_sharing_demo.py` 
-  account  user  agent_id
-  agent memories/skills  user 
-  user memories 

---


**T14c: **
- `_uri_to_path`  account_id 
- `_path_to_uri` 
- `_is_accessible`  USER/ADMIN/ROOT 
- VectorDB  account_id + owner_space 
-  account  user  resources  memories
-  account  agent 

**T14d: **
- Root Key  account admin Admin  user  User Key    account 
-  account  user  resources  
-  account  user  agent  agent 
-  key 
-  account 

---


|  |  |  |  |
|------|----------|------|------|
| `openviking/server/identity.py` | **** | P1 | Role(ROOT/ADMIN/USER), ResolvedIdentity, RequestContext |
| `openviking/server/api_keys.py` | **** | - |  |
| `openviking/server/api_keys/__init__.py` | **** | P1 |  APIKeyManager = NewAPIKeyManager |
| `openviking/server/api_keys/legacy.py` | **** | P1 |  APIKeyManager  LegacyAPIKeyManager |
| `openviking/server/api_keys/new.py` | **** | P1 |  NewAPIKeyManager key |
| `openviking/server/routers/admin.py` | **** | P1 | Admin account/user CRUD |
| `openviking/server/auth.py` |  | P1 | verify_api_key  resolve_identity + require_role + get_request_context |
| `openviking/server/config.py` |  | P1 | api_key  root_api_key |
| `openviking/server/app.py` |  | P1 |  APIKeyManager Admin Router |
| `openviking_cli/client/http.py` |  | P1 |  agent_id  |
| `openviking_cli/client/sync_http.py` |  | P1 |  agent_id  |

---



---





---


### 2026-02-13








