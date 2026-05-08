
 OpenViking  API 


OpenViking **** Python API **Client-Server ** HTTP API 

 API  **Client-Server ** HTTP API 

|  |  |  |
|------|----------|------|
| **** |  |  |
| **HTTP** |  OpenViking  |  HTTP API  |
| **CLI** | Shell Agent  |  CLI  |


 Python  OpenViking API

```python
import openviking as ov

client = ov.OpenViking(path="./data")
client.initialize()
```

 `ov.conf`  embeddingvlmstorage  `~/.openviking/ov.conf`

```bash
export OPENVIKING_CONFIG_FILE=/path/to/ov.conf
```



```json
{
  "embedding": {
    "dense": {
      "api_base": "<api-endpoint>",
      "api_key": "<your-api-key>",
      "provider": "<volcengine|openai|jina|...>",
      "dimension": 1024,
      "model": "<model-name>"
    }
  },
  "vlm": {
    "api_base": "<api-endpoint>",
    "api_key": "<your-api-key>",
    "provider": "<volcengine|openai|openai-codex|kimi|glm>",
    "model": "<model-name>"
  }
}
```

 `provider: "openai-codex"` `openviking-server init`  Codex OAuth `vlm.api_key` 

 provider  [](../guides/01-configuration.md)


Client-Server  HTTP API  OpenViking OpenViking 


```python
import openviking as ov

client = ov.SyncHTTPClient(
    url="http://localhost:1933",
    api_key="your-key",
    agent_id="my-agent",
    timeout=120.0,
)
client.initialize()
```

 `url` HTTP  `ovcli.conf` `ovcli.conf`  HTTP  CLI  `~/.openviking/ovcli.conf`

```bash
export OPENVIKING_CLI_CONFIG_FILE=/path/to/ovcli.conf
```



```json
{
  "url": "http://localhost:1933",
  "api_key": "your-key",
  "account": "acme",
  "user": "alice",
  "agent_id": "my-agent"
}
```



|  |  |  |
|------|------|--------|
| `url` |  |  |
| `api_key` | API Key | `null` |
| `account` |  | `null` |
| `user` |  | `null` |
| `agent_id` | Agent  | `null` |
| `timeout` | HTTP  | `60.0` |
| `output` | `"table"`  `"json"` | `"table"` |

 [](../guides/01-configuration.md#ovcliconf)


`SyncHTTPClient`  `AsyncHTTPClient`  `ovcli.conf` ****

```python
import openviking as ov

client = ov.SyncHTTPClient(
    url="http://localhost:1933",
    api_key="your-key",
    timeout=30.0,
    extra_headers={}
)
client.initialize()
```

 ****
- `url`  `None`
- `api_key`  `None`
- `timeout`  `60.0`
- `extra_headers`  `None`


- CLI`SyncHTTPClient``AsyncHTTPClient`  API
- Python HTTP client  CLI  shared `ovcli.conf`  `upload.mode = "shared"`
-  HTTP  `curl`  HTTP  `POST /api/v1/resources/temp_upload` `temp_file_id`  API
- `temp_upload`  `upload_mode=local` `upload_mode=shared`
-  HTTP  `.zip` 
- `POST /api/v1/resources`  URL `./doc.md``/tmp/doc.md` 

 HTTPcurl

```bash
curl http://localhost:1933/api/v1/fs/ls?uri=viking:// \
    -H "X-API-Key: your-key"
```


OpenViking CLI  ov  OpenViking  Shell CLI  `ovcli.conf`  HTTP 



```bash
openviking [] <command> [] []
```



|  |  |
|------|------|
| `--output`, `-o` | `table``json` |
| `--version` |  CLI  |



```bash
openviking -o json ls viking://resources/
```



```python
import openviking as ov

client = ov.OpenViking(path="./data")
client.initialize()


client.close()
```


```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933")
client.initialize()


client.close()
```

CLI  ovcli.conf 

```
openviking -o json ls viking://resources/
```


 [](../guides/04-authentication.md)

- **Authorization Bearer** `Authorization: Bearer your-key` 
- **X-API-Key** `X-API-Key: your-key`
-  API Key
- `/health`  `/ready` 


 HTTP API 


```json
{
  "status": "ok",
  "result": { ... },
  "time": 0.123
}
```

 `status`  HTTP API  `result`  `"status": "success"``"status": "accepted"`  API 


```json
{
  "status": "error",
  "error": {
    "code": "NOT_FOUND",
    "message": "Resource not found: viking://resources/nonexistent/"
  },
  "time": 0.01
}
```

HTTP  envelope reindex  2xx  `status="error"` `error`  `result.status="error"` 

 JSON  HTTP `400` `error.code="INVALID_ARGUMENT"` FastAPI  `{"detail": ...}`  `error.details.validation_errors` 

Python HTTP SDK`SyncHTTPClient`  `AsyncHTTPClient` envelope  `OpenVikingError`  `PROCESSING_ERROR`  `ProcessingError`



 fallback  JSON

```bash
openviking ls viking://resources/
# name          size  mode  isDir  uri
# .abstract.md  100   420   false  viking://resources/.abstract.md
```


 JSON API  `result` 

```bash
openviking -o json ls viking://resources/
# [{ "name": "...", "size": 100, ... }, ...]
```

 `ovcli.conf` 

```json
{
  "url": "http://localhost:1933",
  "output": "json"
}
```


-  `--output=json`  JSON  + `{ok, result}` 
-  `--output=table` 

JSON  - 

```json
{"ok": true, "result": ...}
```

JSON  - 

```json
{"ok": false, "error": {"code": "NOT_FOUND", "message": "...", "details": {}}}
```


- ****`read``abstract``overview`
- **None **`mkdir``rm``mv`


** CLI HTTP API **

|  |  |  |
|--------|------|----------|
| 0 |  |  |
| 1 |  |  API  |
| 2 |  |  `ovcli.conf` `--sudo`  `root_api_key` `--sudo`  |
| 3 |  |  |


|  | HTTP  |  |
|--------|-------------|------|
| `OK` | 200 |  |
| `INVALID_ARGUMENT` | 400 |  |
| `INVALID_URI` | 400 |  Viking URI  |
| `NOT_FOUND` | 404 |  |
| `ALREADY_EXISTS` | 409 |  |
| `UNAUTHENTICATED` | 401 |  API Key |
| `PERMISSION_DENIED` | 403 |  |
| `RESOURCE_EXHAUSTED` | 429 |  |
| `FAILED_PRECONDITION` | 412 |  |
| `CONFLICT` | 409 |  |
| `DEADLINE_EXCEEDED` | 504 |  |
| `UNAVAILABLE` | 503 |  |
| `PROCESSING_ERROR` | 500 |  |
| `INTERNAL` | 500 |  |
| `UNIMPLEMENTED` | 501 |  |
| `EMBEDDING_FAILED` | 500 | Embedding  |
| `VLM_FAILED` | 500 | VLM  |
| `SESSION_EXPIRED` | 410 |  |
| `NOT_INITIALIZED` | - |  initialize() |

---


 OpenViking  HTTP API 


|  |  |  |  |
|------|------|------|------|
| GET | `/health` |  |  |
| GET | `/ready` |  AGFSVectorDBAPIKeyManager |  |
| GET | `/metrics` | Prometheus  |  |
| GET | `/api/v1/system/status` |  |  |
| POST | `/api/v1/system/wait` |  |  |


|  |  |  |
|------|------|------|
| POST | `/api/v1/resources/temp_upload` |  |
| POST | `/api/v1/resources` |  URL  temp_file_id |
| POST | `/api/v1/skills` |  |


|  |  |  |  |
|------|------|------|------|
| POST | `/api/v1/pack/export` |  .ovpack  | ROOT/ADMIN |
| POST | `/api/v1/pack/import` |  .ovpack  | ROOT/ADMIN |


|  |  |  |
|------|------|------|
| GET | `/api/v1/fs/ls` |  |
| GET | `/api/v1/fs/tree` |  |
| GET | `/api/v1/fs/stat` |  |
| POST | `/api/v1/fs/mkdir` |  |
| DELETE | `/api/v1/fs` |  |
| POST | `/api/v1/fs/mv` | / |


|  |  |  |
|------|------|------|
| GET | `/api/v1/content/read` | L2 |
| GET | `/api/v1/content/abstract` | L0 |
| GET | `/api/v1/content/overview` | L1 |
| GET | `/api/v1/content/download` |  |
| POST | `/api/v1/content/write` |  |
| POST | `/api/v1/content/reindex` | / |


|  |  |  |
|------|------|------|
| POST | `/api/v1/search/find` |  |
| POST | `/api/v1/search/search` |  |
| POST | `/api/v1/search/grep` |  |
| POST | `/api/v1/search/glob` |  |


|  |  |  |
|------|------|------|
| GET | `/api/v1/relations` |  |
| POST | `/api/v1/relations/link` |  |
| DELETE | `/api/v1/relations/link` |  |


|  |  |  |
|------|------|------|
| POST | `/api/v1/sessions` |  |
| GET | `/api/v1/sessions` |  |
| GET | `/api/v1/sessions/{session_id}` |  |
| GET | `/api/v1/sessions/{session_id}/context` |  |
| GET | `/api/v1/sessions/{session_id}/archives/{archive_id}` |  |
| DELETE | `/api/v1/sessions/{session_id}` |  |
| POST | `/api/v1/sessions/{session_id}/commit` |  |
| POST | `/api/v1/sessions/{session_id}/extract` |  |
| POST | `/api/v1/sessions/{session_id}/messages` |  |
| POST | `/api/v1/sessions/{session_id}/used` |  /  |


|  |  |  |
|------|------|------|
| GET | `/api/v1/privacy-configs` |  |
| GET | `/api/v1/privacy-configs/{category}` |  |
| GET | `/api/v1/privacy-configs/{category}/{target_key}` | meta + current |
| POST | `/api/v1/privacy-configs/{category}/{target_key}` |  |
| GET | `/api/v1/privacy-configs/{category}/{target_key}/versions` |  |
| GET | `/api/v1/privacy-configs/{category}/{target_key}/versions/{version}` |  |
| POST | `/api/v1/privacy-configs/{category}/{target_key}/activate` |  |


|  |  |  |
|------|------|------|
| GET | `/api/v1/tasks/{task_id}` |  |
| GET | `/api/v1/tasks` |  |


|  |  |  |
|------|------|------|
| GET | `/api/v1/observer/queue` |  |
| GET | `/api/v1/observer/vikingdb` | VikingDB  |
| GET | `/api/v1/observer/models` | VLM / embedding / rerank |
| GET | `/api/v1/observer/lock` |  |
| GET | `/api/v1/observer/retrieval` |  |
| GET | `/api/v1/observer/system` |  |


|  |  |  |
|------|------|------|
| GET | `/api/v1/debug/health` |  |
| GET | `/api/v1/debug/vector/scroll` |  |
| GET | `/api/v1/debug/vector/count` |  |


|  |  |  |
|------|------|------|
| GET | `/api/v1/stats/memories` |  |
| GET | `/api/v1/stats/sessions/{session_id}` |  |


|  |  |  |  |
|------|------|------|------|
| POST | `/api/v1/admin/accounts` |  +  admin | ROOT |
| GET | `/api/v1/admin/accounts` |  | ROOT |
| DELETE | `/api/v1/admin/accounts/{account_id}` |  | ROOT |
| POST | `/api/v1/admin/accounts/{account_id}/users` |  | ROOT/ADMIN |
| GET | `/api/v1/admin/accounts/{account_id}/users` |  | ROOT/ADMIN |
| GET | `/api/v1/admin/accounts/{account_id}/agents` |  agent namespace | ROOT/ADMIN |
| DELETE | `/api/v1/admin/accounts/{account_id}/users/{user_id}` |  | ROOT/ADMIN |
| PUT | `/api/v1/admin/accounts/{account_id}/users/{user_id}/role` |  | ROOT |
| POST | `/api/v1/admin/accounts/{account_id}/users/{user_id}/key` |  User Key | ROOT/ADMIN |


VikingBot API  `--with-bot` 

|  |  |  |
|------|------|------|
| GET | `/health` | Bot  /health  |
| POST | `/chat` |  Bot |
| POST | `/chat/stream` | Bot  |


|  |  |  |
|------|------|------|
| OPTIONS | `/webdav/resources`, `/webdav/resources/{path}` | WebDAV  |
| PROPFIND | `/webdav/resources`, `/webdav/resources/{path}` | WebDAV  |
| GET/HEAD | `/webdav/resources/{path}` |  |
| PUT | `/webdav/resources/{path}` | / UTF-8  |
| DELETE | `/webdav/resources/{path}` | / |
| MKCOL | `/webdav/resources/{path}` |  |
| MOVE | `/webdav/resources/{path}` | / |

---


 API 

|  |  |
|------|------|
| [](02-resources.md) |  |
| [](03-filesystem.md) |  |
| [](04-skills.md) |  API |
| [](05-sessions.md) |  |
| [](06-retrieval.md) |  |
| [](07-system.md) |  API |
| [](10-privacy.md) |  |
| [ Metrics](09-metrics.md) | Prometheus  |
| [](08-admin.md) |  |
