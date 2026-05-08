
## Context

 OpenViking  `account_id / user_id / agent_id`  `user`  `agent` `session`

-  account  `user scope`  `agent` `agent scope`  `user` 
-  `user` / `agent` 
- `session`  user  account  user /  agent 
-  owner / participant 

 `user` / `agent`  account  session 

---


- account 
  - `isolate_user_scope_by_agent: bool`
  - `isolate_agent_scope_by_user: bool`
- 
  - `isolate_user_scope_by_agent = false`
  - `isolate_agent_scope_by_user = false`
- `user`  `agent`  canonical URI hash space
- `session`  account 
  - `viking://session/{session_id}`
- `session add-message`  `role_id`
  - `role=user`  `user_id`
  - `role=assistant`  `agent_id`
- 
  - `account_id`
  - `uri`
  - `owner_user_id`
  - `owner_agent_id`
- 
  - 
  - 
  -  mixed session `commit / extract` 

---



-  account  `user`  `agent` 
-  `user / agent / session`  URI 
-  `session`  account 
-  `session add-message` 
- 


- 
- 
-  session  `commit / extract` 
-  participant  ACL account  session

---





- `isolate_user_scope_by_agent: bool`
- `isolate_agent_scope_by_user: bool`



- `isolate_user_scope_by_agent = false`
  - `user`  `user_id` 
- `isolate_user_scope_by_agent = true`
  - `user`  `(user_id, agent_id)` 
- `isolate_agent_scope_by_user = false`
  - `agent`  `agent_id` 
- `isolate_agent_scope_by_user = true`
  - `agent`  `(agent_id, user_id)` 



- `isolate_user_scope_by_agent = false`
- `isolate_agent_scope_by_user = false`



- `user`  user  agent
- `agent`  agent  user



-  `user`  agent 
-  agent  user  user 
- 


 account  account 



- `/local/{account_id}/_system/setting.json`



```json
{
  "namespace": {
    "isolate_user_scope_by_agent": false,
    "isolate_agent_scope_by_user": false
  }
}
```



- `POST /api/v1/admin/accounts`



```json
{
  "account_id": "acme",
  "admin_user_id": "alice",
  "isolate_user_scope_by_agent": false,
  "isolate_agent_scope_by_user": false
}
```



```json
{
  "isolate_user_scope_by_agent": false,
  "isolate_agent_scope_by_user": false
}
```



- `GET /api/v1/admin/accounts`
- `GET /api/v1/admin/accounts/{account_id}` account 



- account  `/{account_id}/_system/setting.json`  `namespace` 
-  account  `AccountNamespacePolicy`
-  URI session 



-  account policy 
- account 
-  `setting.json`  policy



-  canonical URI 
- session 
- 



-  account policy 
-  admin API 


 `account`  `user``agent``session` 



-  account 
-  account 
-  account 

---



-  URI  hash space
- `user``agent``session`  canonical URI
-  URI  canonicalize


#### `isolate_user_scope_by_agent=false``isolate_agent_scope_by_user=false`

```text
viking://user/{user_id}/...
viking://agent/{agent_id}/...
viking://session/{session_id}/...
```



```text
/local/{account_id}/user/{user_id}/...
/local/{account_id}/agent/{agent_id}/...
/local/{account_id}/session/{session_id}/...
```



-  `(user_id=ua, agent_id=aa)`  `viking:
-  `(user_id=ua, agent_id=aa)`  `viking:
-  user  `viking://user/{other_user_id}/...`
-  agent  `viking://agent/{other_agent_id}/...`
- `session`  account 



-  account  user  agent agent 
-  agent 
- 

#### `isolate_user_scope_by_agent=false``isolate_agent_scope_by_user=true`

```text
viking://user/{user_id}/...
viking://agent/{agent_id}/user/{user_id}/...
viking://session/{session_id}/...
```



```text
/local/{account_id}/user/{user_id}/...
/local/{account_id}/agent/{agent_id}/user/{user_id}/...
/local/{account_id}/session/{session_id}/...
```



-  `(user_id=ua, agent_id=aa)`  `viking:
-  `(user_id=ua, agent_id=aa)`  `viking://agent/aa/user/ua/...`
-  `viking://agent/aa/user/{other_user_id}/...`
-  `viking://agent/{other_agent_id}/user/ua/...`
- `session`  account 



-  user  agent 
-  user  agent agent instructions
-  user  agent 

#### `isolate_user_scope_by_agent=true``isolate_agent_scope_by_user=false`

```text
viking://user/{user_id}/agent/{agent_id}/...
viking://agent/{agent_id}/...
viking://session/{session_id}/...
```



```text
/local/{account_id}/user/{user_id}/agent/{agent_id}/...
/local/{account_id}/agent/{agent_id}/...
/local/{account_id}/session/{session_id}/...
```



-  `(user_id=ua, agent_id=aa)`  `viking://user/ua/agent/aa/...`
-  `viking://user/ua/agent/{other_agent_id}/...`
-  `(user_id=ua, agent_id=aa)`  `viking:
-  agent  `viking://agent/{other_agent_id}/...`
- `session`  account 



- agent instructions  user 
-  user  agent 
- agent user 

#### `isolate_user_scope_by_agent=true``isolate_agent_scope_by_user=true`

```text
viking://user/{user_id}/agent/{agent_id}/...
viking://agent/{agent_id}/user/{user_id}/...
viking://session/{session_id}/...
```



```text
/local/{account_id}/user/{user_id}/agent/{agent_id}/...
/local/{account_id}/agent/{agent_id}/user/{user_id}/...
/local/{account_id}/session/{session_id}/...
```



-  `(user_id=ua, agent_id=aa)`  `viking://user/ua/agent/aa/...`
-  `viking://user/ua/agent/{other_agent_id}/...`
-  `(user_id=ua, agent_id=aa)`  `viking://agent/aa/user/ua/...`
-  `viking://agent/aa/user/{other_user_id}/...`
-  `viking://agent/{other_agent_id}/user/ua/...`
- `session`  account 



-  `(user, agent)`  agent 
- 
- 


#### user scope

```text
memories/
  preferences/
  entities/
  events/
profile.md
```

#### agent scope

```text
memories/
  cases/
  patterns/
skills/
instructions/
```

#### session scope

```text
messages.jsonl
history/
tools/
.meta.json
```




- `viking://user/...`
- `viking://agent/...`

 account policy  canonical URI

 `(account=acme, user=ua, agent=aa)`

 `isolate_user_scope_by_agent=false` 

```text
viking://user/memories/preferences/
=> viking://user/ua/memories/preferences/
```

 `isolate_user_scope_by_agent=true` 

```text
viking://user/memories/preferences/
=> viking://user/ua/agent/aa/memories/preferences/
```

 `isolate_agent_scope_by_user=false` 

```text
viking://agent/memories/cases/
=> viking://agent/aa/memories/cases/
```

 `isolate_agent_scope_by_user=true` 

```text
viking://agent/memories/cases/
=> viking://agent/aa/user/ua/memories/cases/
```



-  canonical URI
-  canonical URI
-  canonical URI

---



 `session`  user  account 

```text
viking://session/{session_id}
```



```text
/local/{account_id}/session/{session_id}
```



-  account  user / agent 
-  session  user 
- session  account 




- `create / list / get / add-message / commit`
  -  account 
- `delete`
  -  `ADMIN`
  -  `ROOT`



- session  account  user 
-  shared session 


`session/.meta.json` 

- `created_by_user_id`
- `participant_user_ids`
- `participant_agent_ids`



- `created_by_user_id`  session 
- 
  -  session  `.meta.json`
  -  `POST /api/v1/sessions` 
  -  `auto_create` 
- 
  -  `RequestContext.user.user_id`
  - 
-  `add-message`  `role_id` 
- 
- `participant_*`  ACL



- `created_by_user_id` 
-  session 
-  `role_id` 
  - `created_by_user_id`  session 
  - `role_id` 

---


 `POST /api/v1/sessions/{session_id}/messages`  `role_id`



```json
{
  "role": "user",
  "role_id": "ua",
  "content": ""
}
```

```json
{
  "role": "assistant",
  "role_id": "aa",
  "parts": [...]
}
```



- `role == "user"` `role_id`  `user_id`
- `role == "assistant"` `role_id`  `agent_id`
-  role  `role_id`




`X-OpenViking-Account``X-OpenViking-User``X-OpenViking-Agent` 

- `trusted` 
  - `X-OpenViking-Account / User / Agent` 
  - 

- `api_key + ROOT`
  - `X-OpenViking-Account / User / Agent` 
  - `ROOT`  account / user / agent

- `api_key + ADMIN`
  - `X-OpenViking-User / Agent`  user / agent 
  - `ADMIN`  account 
  - `ADMIN`  `X-OpenViking-Account`  account

- `api_key + USER`
  - `user_id`  user key 
  - `X-OpenViking-Agent`  agent 
  - `USER`  `X-OpenViking-User`  user

`RequestContext` 

- `ctx.user` 
- `ctx.role` 
- namespace  `ctx.user` 
-  `ctx.role` 


`role_id` 

- `role = "user"` `role_id`  `user_id`
- `role = "assistant"` `role_id`  `agent_id`



- `trusted``ROOT``ADMIN`
  -  `role_id`
  - 
    - `role = "user"`  `ctx.user.user_id`
    - `role = "assistant"`  `ctx.user.agent_id`

- `USER`
  -  `role_id`
  - 
    - `role = "user"`  `ctx.user.user_id`
    - `role = "assistant"`  `ctx.user.agent_id`



- `role = "user"` `role_id`  `user_id` account  `user_id`
- `role = "assistant"` `role_id`  `agent_id` 
-  agent registry `role_id` 


`Message` 

```json
{
  "id": "msg_xxx",
  "role": "assistant",
  "role_id": "aa",
  "parts": [...],
  "created_at": "2026-04-09T10:00:00Z"
}
```

`role_id`  actor  tool / skill / memory  `role + role_id` 


`tool_uri` 

```text
viking://session/{session_id}/tools/{tool_id}
```

 message  tool / skill / memory  `role + role_id` agent / user


---



 `owner_space`

- 
- session  account  session  user owner
- user/agent  URI 
- 


 `Context` 

- 
  - `account_id`
  - `uri`
- 
  - `owner_user_id`
  - `owner_agent_id`
- 
  - `owner_scope`



- `uri` 
- `scope`  `uri`  `owner_scope`
- `owner_user_id` / `owner_agent_id`  user / agent
- `uri`  `owner_user_id` / `owner_agent_id` 


 URI URI  `owner_user_id` / `owner_agent_id`



#### resource

```text
uri = viking://resources/...
owner_user_id = null
owner_agent_id = null
```

#### user scope

```text
uri = viking://user/{user_id}/...                         if isolate_user_scope_by_agent = false
uri = viking://user/{user_id}/agent/{agent_id}/...       if isolate_user_scope_by_agent = true

owner_user_id = user_id
owner_agent_id = null                                    if isolate_user_scope_by_agent = false
owner_agent_id = agent_id                                if isolate_user_scope_by_agent = true
```

#### agent scope

```text
uri = viking://agent/{agent_id}/...                      if isolate_agent_scope_by_user = false
uri = viking://agent/{agent_id}/user/{user_id}/...       if isolate_agent_scope_by_user = true

owner_agent_id = agent_id
owner_user_id = null                                     if isolate_agent_scope_by_user = false
owner_user_id = user_id                                  if isolate_agent_scope_by_user = true
```

#### session

```text
uri = viking://session/{session_id}/...
owner_user_id = null
owner_agent_id = null
```




```text
account_id == ctx.account_id
```

 `(user_id, agent_id)`  account policy


```text
viking://resources/
```


```text
viking://session/
```


```text
viking://user/{user_id}/...                         if isolate_user_scope_by_agent = false
viking://user/{user_id}/agent/{agent_id}/...       if isolate_user_scope_by_agent = true
```


```text
viking://agent/{agent_id}/...                      if isolate_agent_scope_by_user = false
viking://agent/{agent_id}/user/{user_id}/...       if isolate_agent_scope_by_user = true
```



- `account_id == ctx.account_id`
- `uri` 
- `owner_user_id` / `owner_agent_id`  policy 

 `target_uri`

-  `target_uri` 
-  `target_uri` 
-  `target_uri` 



- session  account  `viking://session/`
- `uri` 
- `owner_user_id` / `owner_agent_id`  user / agent
- 


 `uri + owner_user_id + owner_agent_id` 



- `target_uri`  policy  `400`
- `target_uri`  `403`
-  `target_uri` 

---


#### VikingFS

 namespace resolver

-  account policy +  canonical user / agent 
-  URI canonicalize
-  URI  owner 
-  `(account_id, user_id, agent_id)` 

`VikingFS` 

- `_uri_to_path`
- `_path_to_uri`
- `_is_accessible`
- `ls / tree / stat / read / write`

#### DirectoryInitializer



- 
  -  `memories / skills / instructions` 
- 
  - 
  -  overview

 `isolate_user_scope_by_agent=true`  `isolate_agent_scope_by_user=true` 

```text
viking://agent/{agent_id}
```



```text
viking://agent/{agent_id}/user/{user_id}
```

 agent scope 

---


### 6.1 Admin API

`POST /api/v1/admin/accounts` 

- `isolate_user_scope_by_agent`
- `isolate_agent_scope_by_user`

`GET /api/v1/admin/accounts` 

account  namespace policy 

- `/local/{account_id}/_system/setting.json`



```json
{
  "namespace": {
    "isolate_user_scope_by_agent": false,
    "isolate_agent_scope_by_user": false
  }
}
```



- `isolate_user_scope_by_agent = false`
- `isolate_agent_scope_by_user = false`

 account policy 



-  policy 
- 
-  `setting.json` 




- `AccountInfo`
- `ResolvedIdentity`
- `RequestContext`
- `Message`
- `SessionMeta`
- `Context`




- 
  - account 
  - auth middleware
  - request context
- 
  - `UserIdentifier`
  -  resolver / policy
- 
  - `VikingFS`
  - `DirectoryInitializer`
- session
  - `Session`
  - `SessionService`
  - `sessions router`
  - `Message`
- 
  - `Context`
  - embedding message converter
  - semantic processor
  - collection schema
  - vector backend filter
- 
  - Python SDK
  - HTTP client
  - Rust CLI

---


 scope 

### 8.1 user scope

- `user`  `viking://user/{user_id}/...`
-  user  AGFS 
-  `user` 

### 8.2 session scope

- `session`  AGFS  VectorDB
-  account  `session_id` session 

```text
viking://session/{user_id}/{session_id}
-> viking://session/{session_id}
```

-  session 
- session  list / get / delete / add-message / commit 

### 8.3 agent scope

-  agent 
-  hash namespace 
-  `memory.agent_scope_mode` 
-  agent  `ovpack` 



-  legacy hash namespace 

```bash
ov export viking://agent/{legacy_agent_space_hash}/memories ./agent_memory.ovpack
```

-  account policy  agent space 

```bash
# isolate_agent_scope_by_user = false
ov import ./agent_memory.ovpack viking://agent/{agent_id}/ --force

# isolate_agent_scope_by_user = true
ov import ./agent_memory.ovpack viking://agent/{agent_id}/user/{user_id}/ --force
```

-  `.ovpack`  `.../memories/`  `.../memories/memories/...`
-  `isolate_agent_scope_by_user = true` `viking:

-  agent root  hash space `agent_id`
- hash  `user_id / agent_id`
-  agent 




- `user`
- `session` `mv`
- `agent` ovpack 

 legacy hash 

---



 session  user  assistant  `commit / extract`  user / agent 



- 
- 
-  owner 


 account  session account  session

 session participant ACL 


 account  `isolate_user_scope_by_agent`  `isolate_agent_scope_by_user` 

-  root 
- 
- 



---


### 10.1 account policy

-  account 
- list account 
-  `false / false`
- 

### 10.2 namespace matrix

- `user` / `agent` canonical URI 
-  URI 
- 
- 

### 10.3 session

- session  `viking://session/{session_id}`
- session list  account 
- `role_id` 
- `Message.role_id` 
- `participant_user_ids` / `participant_agent_ids` 
- `ADMIN / ROOT` 

### 10.4 retrieval / visibility

- FS `ls / stat / read` 
- user scope  policy 
- agent scope  policy 
- session scope  account 
- cross-account 

### 10.5 negative cases

-  `role_id`
-  nested URI
- policy 
-  user / agent 

---




1.  account policy  namespace resolver
2.  `UserIdentifier``RequestContext`Admin API
3.  `VikingFS` 
4.  `session`  `Message.role_id`
5.  `Context`embeddingvector schema 
6.  SDK / CLI 



---


 `user``agent`  account  `session`  account  `role_id`  URI 



-  URI  canonicalize
-  `account_id + uri + owner_user_id + owner_agent_id`

 mixed session extractionparticipant ACL
