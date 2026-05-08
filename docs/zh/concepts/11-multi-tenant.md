
OpenViking  OpenViking Server  `account``user``agent` 



-  OpenViking 
-  Agent 




-  OpenViking Server 
-  `account` 
-  `account`  `resources`
-  `user` 
-  `agent_id`  agent 
-  ROOT / ADMIN / USER 
-  OpenClaw VikingbotCLIHTTP SDK 


### `account_id`

`account` 

-  `account` 
- Root  `account`
- `resources``user``agent``session`  `account` 

### `user_id`

`user`  account 

-  `user_id` 
-  user  user space
- admin  account 

### `agent_id`

`agent_id`  agent 

- Agent URI  account  namespace policy 
- `isolate_agent_scope_by_user = false`  `viking://agent/{agent_id}/...`
- `isolate_agent_scope_by_user = true`  `viking://agent/{agent_id}/user/{user_id}/...`


|  |  |  |
|------|--------|----------|
| ROOT |  | / account |
| ADMIN |  account |  account  user key |
| USER |  account |  user/agent/session  account  |


OpenViking Server 

|  |  |  |  |
|------|------|----------|----------|
| `api_key` | `server.auth_mode = "api_key"` | Root key  user key |  |
| `trusted` | `server.auth_mode = "trusted"` |  `X-OpenViking-Account` / `X-OpenViking-User` |  |


 `server.root_api_key` OpenViking 

- Root key  account  user
- User key  Admin API 
-  user key  `account_id``user_id` 

 `auth_mode = "api_key"`  `root_api_key`

-  ROOT
-  `default/default/default`
-  localhost 



|  |  account  | account  |  |
|----------|---------------------|-------------------|--------------|
| `resources` |  |  | account |
| `user` |  |  | user |
| `agent` |  |  account  namespace policy  |  `agent` |
| `session` |  |  | user / session |


URI  `viking://...`

```text
viking://resources/project-a/
viking://user/alice/memories/
viking://agent/91f3ab12cd34/memories/
```

 account 

```text
/local/{account_id}/resources/project-a/
/local/{account_id}/user/alice/memories/
/local/{account_id}/agent/91f3ab12cd34/memories/
```

 URI  `account_id``user_id``agent_id` 




-  ROOT  `account_id` 
- `resources`  account 
- `memory`  `skill`  `user space` / `agent space` 





```json
{
  "server": {
    "auth_mode": "api_key",
    "root_api_key": "your-secret-root-key"
  }
}
```


```bash
curl -X POST http://localhost:1933/api/v1/admin/accounts \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-secret-root-key" \
  -d '{
    "account_id": "acme",
    "admin_user_id": "alice"
  }'
```


```bash
curl -X POST http://localhost:1933/api/v1/admin/accounts/acme/users \
  -H "Content-Type: application/json" \
  -H "X-API-Key: <admin-or-root-key>" \
  -d '{
    "user_id": "bob",
    "role": "user"
  }'
```


 user key

```bash
curl http://localhost:1933/api/v1/fs/ls?uri=viking:// \
  -H "X-API-Key: <bob-user-key>" \
  -H "X-OpenViking-Agent: coding-agent"
```

 key  `account` / `user`


ROOT  Admin API  `ls``find``sessions`  API 

```bash
curl http://localhost:1933/api/v1/fs/ls?uri=viking:// \
  -H "X-API-Key: <root-key>" \
  -H "X-OpenViking-Account: acme" \
  -H "X-OpenViking-User: alice" \
  -H "X-OpenViking-Agent: coding-agent"
```



OpenClaw 

-  `baseUrl + apiKey + agent_prefix`
- `apiKey`  user  user key
-  user key  `account_id`  `user_id`
-  `X-OpenViking-Agent`



```bash
openclaw config set plugins.entries.openviking.config.mode remote
openclaw config set plugins.entries.openviking.config.baseUrl "http://your-server:1933"
openclaw config set plugins.entries.openviking.config.apiKey "<user-api-key>"
openclaw config set plugins.entries.openviking.config.agent_prefix "<agent-prefix>"
```



-  account/user 
-  OpenClaw  OpenViking 
- `agent_prefix`  agent  OpenClaw  agent 
-  account  `resources` `user` / `agent` memory 


 `api_key` user key 

- `account``user`  key 
-  `agent_prefix`
-  `user` / `agent` 

 root key API  `X-OpenViking-Account` / `X-OpenViking-User`


Vikingbot  OpenClaw 

- bot  OpenViking  root key
- bot  `account_id`
- bot  account 
- bot  user  user key user key / memory



```json
{
  "bot": {
    "ov_server": {
      "server_url": "http://127.0.0.1:1933",
      "root_api_key": "test",
      "account_id": "default",
      "admin_user_id": "default"
    }
  }
}
```



-  bot 
-  account  `resources`
-  user 
- bot 


|  |  |
|------|----------|
|  OpenClaw  | OpenClaw  + user key |
| / | Vikingbot + root key  |
|  | `trusted`  |
|  |  `root_api_key` |



Root key 

- / account
- 
-  key
- 

 user key


`agentId`  agent 

- account  `account_id` 
- user  `user_id` 
- agent  `agent_id` 




-  ROOT 
- 


- OpenClaw  user 
- Vikingbot user key


- [](../guides/04-authentication.md) -  key 
- [](../guides/01-configuration.md) - `root_api_key``auth_mode``agent_id`
- [](../api/08-admin.md) - Admin API 
- [API ](../api/01-overview.md) - CLI / HTTP 
- [](./10-encryption.md) - 
- [](../../../examples/multi_tenant/README.md) - 
- [OpenClaw ](../../../examples/openclaw-plugin/README_CN.md) - OpenClaw 
- [Vikingbot](../../../bot/README_CN.md) - bot 
