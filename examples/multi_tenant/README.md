
 OpenViking Key 


```
                        Admin API (ROOT key)
                       
                         Create/Delete Accounts  
                         Register/Remove Users   
                         Set Roles, Regen Keys   
                       
                                
                                
  User Key     Root Key   
  Alice       OpenViking          Admin   
  (ADMIN)                Server                         (ROOT)  
                                            
  User Key     ov.conf:        
  Bob         root_api_key    
  (USER)               

```


| Key  |  |  |  |
|----------|---------|------|------|
| Root Key | `ov.conf`  | ROOT |  + Admin API |
| User Key | Admin API  | ADMIN  USER |  account  |

|  |  |  |
|------|--------|------|
| ROOT |  |  + / account |
| ADMIN |  account |  +  account  |
| USER |  account | lsreadfindsessions  |

## Quick Start


 API Key

```bash
cp ov.conf.example ov.conf
```

`root_api_key` 

```json
{
  "server": {
    "root_api_key": "my-root-key"
  }
}
```

 `root_api_key`  ROOT 


```bash
openviking-server --config ./ov.conf

cp ov.conf ~/.openviking/ov.conf
openviking-server

curl http://localhost:1933/health
# {"status": "ok"}
```


**Python SDK**

```bash
uv sync

uv run admin_workflow.py

uv run admin_workflow.py --url http://localhost:1933 --root-key my-root-key
```

**CLI**

```bash
bash admin_workflow.sh

ROOT_KEY=my-root-key SERVER=http://localhost:1933 bash admin_workflow.sh
```


Python SDK  CLI

```
 1. Health Check              
 2. Create Account            ROOT  account "acme" admin "alice"
 3. Register User (ROOT)      ROOT  "acme"  "bob"
 4. Register User (ADMIN)     alice (ADMIN)  "acme"  "charlie"
 5. List Accounts             ROOT  account
 6. List Users                 "acme" 
 7. Change Role               ROOT  bob  ADMIN
 8. Regenerate Key             charlie  key key 
 9. Access Data               bob  user key 
10. Error Tests                key key 
11. Remove User                charlie key 
12. Delete Account             account "acme" alice  key 
```


```bash
openviking admin create-account <account_id> --admin <admin_user_id>
openviking admin list-accounts
openviking admin delete-account <account_id>

openviking admin register-user <account_id> <user_id> [--role user|admin]
openviking admin list-users <account_id>
openviking admin remove-user <account_id> <user_id>
openviking admin set-role <account_id> <user_id> <role>
openviking admin regenerate-key <account_id> <user_id>
```


```
admin_workflow.py    Python SDK httpx  Admin API + SyncHTTPClient 
admin_workflow.sh    CLI openviking admin 
ov.conf.example      Server  root_api_key
pyproject.toml       
README.md            
```


|  |  |  |  |
|------|------|---------|------|
| POST | `/api/v1/admin/accounts` | ROOT |  account +  admin |
| GET | `/api/v1/admin/accounts` | ROOT |  account |
| DELETE | `/api/v1/admin/accounts/{id}` | ROOT |  account |
| POST | `/api/v1/admin/accounts/{id}/users` | ROOT, ADMIN |  |
| GET | `/api/v1/admin/accounts/{id}/users` | ROOT, ADMIN |  |
| DELETE | `/api/v1/admin/accounts/{id}/users/{uid}` | ROOT, ADMIN |  |
| PUT | `/api/v1/admin/accounts/{id}/users/{uid}/role` | ROOT |  |
| POST | `/api/v1/admin/accounts/{id}/users/{uid}/key` | ROOT, ADMIN |  user key |


- [](../../docs/zh/guides/04-authentication.md) - 
- [](../../docs/zh/guides/01-configuration.md) - 
- [API ](../../docs/zh/api/01-overview.md) -  API 
- [](../../docs/zh/getting-started/03-quickstart-server.md) -  HTTP 
