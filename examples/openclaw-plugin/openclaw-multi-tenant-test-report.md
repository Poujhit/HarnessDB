

 `examples/openclaw-plugin` 

1.  `api_key`  `trusted` 
2.  `viking:
3.  `senderId` / `requesterSenderId`  `role_id`
4.  `afterTurn`  `memory_store` 
5.  agent  agent 



 OpenClaw  OpenViking HTTP API 

-  `curl`  `/health``/api/v1/system/status``/api/v1/search/find`
-  URI
  - `viking://user/default/memories`
  - `viking://user/default/agent/main/memories`
  - `viking://agent/main/memories`
  - `viking://agent/main/user/default/memories`
-  seed  `reindex`


 OpenClaw gateway  OpenViking 

-  `19950` `api_key` 
-  `19960` `trusted`  `role_id` 
-  Feishu  sender 
- 
  - `before_prompt_build`
  - `find POST`
  - `session message POST`
  - `session commit POST`


 `role_id` /

-  sender  `role_id` 
-  `role_id`
-  `memory_store`  `requesterSenderId`  `role_id`



- `api_key`
- `trusted`
- `trusted + root_api_key`


- `ff`user  agent agent  user 
- `tf`user  agent agent  user 
- `tt`user  agent agent  user 
- 
  - `agentScopeMode=agent`
  -  policy  alias


- `afterTurn.runtimeContext.senderId -> role_id`
- `memory_store.requesterSenderId -> role_id`
- assistant message  `role_id`



|  | case |  |  |
|---|---|---|---|
| `api_key` | `api_key_without_key_dev` |  |  `default/default`  header |
| `api_key` | `personal_token_default` |  |  `DEFAULT_USER_TOKEN_19950` |
| `api_key` | `agentid_prefix_worker` |  |  agent  `worker_main` |
|  | `deprecated_agent_alias` |  | `agentScopeMode=agent`  |
|  | `new_policy_overrides_deprecated` |  |  policy  alias |
| namespace | `ff_user_token` |  | user  |
| namespace | `ff_agent_token` |  | agent  |
| namespace | `tf_user_token` |  | user  agent  |
| namespace | `tf_agent_token` |  | agent  |
| namespace | `tt_user_token` |  | user/agent  |
| namespace | `tt_agent_token` |  | agent/user  |
| `trusted` | `trusted_without_key` |  |  key trusted  |
| `trusted` | `trusted_with_key` |  |  key trusted  |
| `trusted` | `trusted_root_key_required` |  |  key  |
| `trusted` | `trusted_root_key_optional_ok` |  |  root key  |
| `senderId -> role_id` | `senderid_trusted_user_msg` |  | `telegram:12345 -> telegram_12345` |
| `senderId -> role_id` | `senderid_trusted_blank` |  | `role_id:null` |
| `senderId -> role_id` | `senderid_sanitize_symbols` |  | `wx/user-01@abc -> wx_user-01_abc` |
|  |  sender  |  | sender  `role_id` |
|  |  `role_id` |  |  `role_id` |
| `memory_store` | `requesterSenderId -> role_id` |  | `memory_store`  `requesterSenderId`  `role_id` |


|  |  |  |
|---|---|---|
| `agent_token_main_default` |  |  `_19950` |
|  |  | / `Something went wrong...`  OpenClaw  OpenViking  |


1.  canonical namespace policy header  `role_id` 
2. `afterTurn`  `runtimeContext.senderId`  `role_id`
3. `memory_store`  `senderId` `requesterSenderId`  `role_id`
4.  `role_id` assistant message  `role_id:null`
5.  OpenViking  sender 


1.  `api_key + USER`  `role_id` 
2. 
   - /
   - 
   - `memory_store`  `afterTurn` 
3. 
