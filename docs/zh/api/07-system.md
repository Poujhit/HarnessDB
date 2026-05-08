
OpenViking  API


### health




****:
- `openviking/server/routers/system.py:health_check` - HTTP 
- `openviking_cli/client/sync_http.py:SyncHTTPClient.health` - SDK 
- `crates/ov_cli/src/commands/system.rs` - CLI 





**HTTP API**

```
GET /health
```

```bash
curl -X GET http://localhost:1933/health
```

**Python SDK**

```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933")
client.initialize()

healthy = client.health()
print(f"Healthy: {healthy}")
```

**CLI**

```bash
ov system health
```

****

```json
{
  "status": "ok",
  "healthy": true,
  "version": "0.1.x",
  "auth_mode": "api_key"
}
```

---

### ready


 AGFSVectorDBAPIKeyManager  Ollama 200 503 Kubernetes 

****:
- `openviking/server/routers/system.py:readiness_check` - HTTP 




****:
- `agfs`: Viking 
- `vectordb`: 
- `api_key_manager`: API 
- `ollama`: Ollama 


**HTTP API**

```
GET /ready
```

```bash
curl -X GET http://localhost:1933/ready
```

****

```json
{
  "status": "ready",
  "checks": {
    "agfs": "ok",
    "vectordb": "ok",
    "api_key_manager": "ok",
    "ollama": "not_configured"
  }
}
```

---

### status


`result.user`  `user_id` API 

****:
- `openviking/server/routers/system.py:system_status` - HTTP 
- `openviking_cli/client/sync_http.py:SyncHTTPClient.get_status` - SDK 
- `crates/ov_cli/src/commands/system.rs` - CLI 





**HTTP API**

```
GET /api/v1/system/status
```

```bash
curl -X GET http://localhost:1933/api/v1/system/status \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
status = client.get_status()
print(status)
```

**CLI**

```bash
ov system status
```

****

```json
{
  "status": "ok",
  "result": {
    "initialized": true,
    "user": "alice"
  },
  "time": 0.1
}
```

---

### wait_processed


embedding

****:
- `openviking/server/routers/system.py:wait_processed` - HTTP 
- `openviking_cli/client/sync_http.py:SyncHTTPClient.wait_processed` - SDK 
- `crates/ov_cli/src/commands/system.rs` - CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| timeout | float |  | None | None  |


**HTTP API**

```
POST /api/v1/system/wait
```

```bash
curl -X POST http://localhost:1933/api/v1/system/wait \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{
    "timeout": 60.0
  }'
```

**Python SDK**

```python
client.add_resource("./docs/")

status = client.wait_processed(timeout=60.0)
print(f"Processing complete: {status}")
```

**CLI**

```bash
ov system wait --timeout 60
```

****

```json
{
  "status": "ok",
  "result": {
    "Embedding": {
      "processed": 10,
      "requeue_count": 0,
      "error_count": 0,
      "errors": []
    },
    "Semantic": {
      "processed": 10,
      "requeue_count": 0,
      "error_count": 0,
      "errors": []
    }
  },
  "time": 0.1
}
```

---

### reindex()

 OpenViking / embedding VLM 

 `viking:

****

- HTTP  root/admin root key  `X-OpenViking-Account`
- Python embedded  service context
- Python HTTP client / CLI

****

|  |  |  |  |  |
|------|------|------|--------|------|
| uri | str |  | - |  Viking URI |
| mode | str |  | `vectors_only` | `vectors_only`  `semantic_and_vectors` |
| wait | bool |  | `true` |  |

HTTP `uri`  content API  OpenViking 

** URI **

- `viking://`
- `viking://user`
- `viking://user/<user_id>`
- `viking://agent`
- `viking://agent/<agent_id>`
- `viking://resources`
- `viking://resources/...`
- `viking://user/<user_id>/memories/...`
- `viking://agent/<agent_id>/memories/...`
- `viking://agent/<agent_id>/skills`
- `viking://agent/<agent_id>/skills/<skill_name>`

`reindex()`  `viking://session/...`

****

- `vectors_only` `.abstract.md`  `.overview.md`
- `semantic_and_vectors`

 `resource`  `skill``semantic_and_vectors` / `.abstract.md`  `.overview.md` `memory` memory 

 `semantic_and_vectors` reindex executor  embedding queue  reindex  `wait=true`  reindex 

**Python SDK (Embedded / HTTP)**

```python
result = client.reindex(
    uri="viking://resources",
    mode="vectors_only",
    wait=True,
)
print(result)
```

```python
result = client.reindex(
    uri="viking://agent/default/skills",
    mode="semantic_and_vectors",
    wait=False,
)
print(result["status"])
```

**HTTP API**

```
POST /api/v1/content/reindex
```

 `/api/v1/maintenance/reindex`  `/api/v1/content/reindex`

```bash
curl -X POST http://localhost:1933/api/v1/content/reindex \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -H "X-OpenViking-Account: default" \
  -d '{
    "uri": "viking://resources",
    "mode": "vectors_only",
    "wait": true
  }'
```

**CLI**

```bash
openviking reindex viking://resources --mode vectors_only
```

```bash
openviking reindex viking://agent/default/skills --mode semantic_and_vectors --wait false
```

**`wait=true`**

```json
{
  "status": "ok",
  "result": {
    "uri": "viking://resources",
    "mode": "vectors_only",
    "status": "completed",
    "object_type": "resource",
    "scanned_records": 120,
    "rebuilt_records": 118,
    "unsupported_records": 2,
    "failed_records": 0,
    "duration_ms": 1284,
    "warnings": []
  },
  "time": 0.1
}
```

**`wait=false`**

```json
{
  "status": "ok",
  "result": {
    "uri": "viking://resources",
    "mode": "vectors_only",
    "object_type": "resource",
    "status": "accepted",
    "task_id": "task_xxx"
  },
  "time": 0.1
}
```

 task 

```bash
curl -X GET http://localhost:1933/api/v1/tasks/task_xxx \
  -H "X-API-Key: your-key" \
  -H "X-OpenViking-Account: default"
```

Reindex  `task_type`  `admin_reindex``resource_id`  `uri`

```text
GET /api/v1/tasks?task_type=admin_reindex&resource_id=viking://resources
```



****

|  |  |
|------|------|
| status |  `completed` `accepted` |
| uri |  URI |
| object_type |  `resource``skill``memory``user_namespace``agent_namespace``skill_namespace`  `global_namespace` |
| mode |  reindex  |
| scanned_records |  |
| rebuilt_records |  |
| unsupported_records |  |
| failed_records |  |
| duration_ms |  |
| warnings |  warning |
| task_id |  ID `wait=false`  |

****

- Reindex / drop 
-  `viking:
-  reindex `viking:
-  embedding  `vectors_only`
-  `semantic_and_vectors`
-  URI  owner  reindex  conflict
-  resource  summary  summary  fallback unsupported

****

- Reindex  embedding 
- Memory  semantic reindex  memory 

---

## Observer API

Observer API 

### observer.queue


embedding 

****:
- `openviking/server/routers/observer.py:observer_queue` - HTTP 
- `openviking/service/debug_service.py:ObserverService.queue` - 
- `openviking/storage/observers/queue_observer.py` - 
- `crates/ov_cli/src/commands/observer.rs` - CLI 





**HTTP API**

```
GET /api/v1/observer/queue
```

```bash
curl -X GET http://localhost:1933/api/v1/observer/queue \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
print(client.observer.queue)
# [queue] (healthy)
# Queue                 Pending  In Progress  Processed  Errors  Total
# Embedding             0        0            10         0       10
# Semantic              0        0            10         0       10
# TOTAL                 0        0            20         0       20
```

**CLI**

```bash
ov observer queue
```

****

```json
{
  "status": "ok",
  "result": {
    "name": "queue",
    "is_healthy": true,
    "has_errors": false,
    "status": "Queue                 Pending  In Progress  Processed  Errors  Total\nEmbedding             0        0            10         0       10\nSemantic              0        0            10         0       10\nTOTAL                 0        0            20         0       20"
  },
  "time": 0.1
}
```

---

### observer.vikingdb


 VikingDB 

****:
- `openviking/server/routers/observer.py:observer_vikingdb` - HTTP 
- `openviking/service/debug_service.py:ObserverService.vikingdb` - 
- `openviking/storage/observers/vikingdb_observer.py` - VikingDB 
- `crates/ov_cli/src/commands/observer.rs` - CLI 





**HTTP API**

```
GET /api/v1/observer/vikingdb
```

```bash
curl -X GET http://localhost:1933/api/v1/observer/vikingdb \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
print(client.observer.vikingdb())
# [vikingdb] (healthy)
# Collection  Index Count  Vector Count  Status
# context     1            55            OK
# TOTAL       1            55

print(client.observer.vikingdb().is_healthy)  # True
print(client.observer.vikingdb().status)
```

**CLI**

```bash
ov observer vikingdb
```

****

```json
{
  "status": "ok",
  "result": {
    "name": "vikingdb",
    "is_healthy": true,
    "has_errors": false,
    "status": "Collection  Index Count  Vector Count  Status\ncontext     1            55            OK\nTOTAL       1            55"
  },
  "time": 0.1
}
```

---

### observer.models


VLMembeddingrerank

****:
- `openviking/server/routers/observer.py:observer_models` - HTTP 
- `openviking/service/debug_service.py:ObserverService.models` - 
- `openviking/storage/observers/models_observer.py` - 
- `crates/ov_cli/src/commands/observer.rs` - CLI 





**HTTP API**

```
GET /api/v1/observer/models
```

```bash
curl -X GET http://localhost:1933/api/v1/observer/models \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
print(client.observer.models)
# [models] (healthy)
# provider_model         healthy  detail
# dense_embedding        yes      ...
# rerank                 yes      ...
# vlm                    yes      ...
```

**CLI**

```bash
ov observer models
```

****

```json
{
  "status": "ok",
  "result": {
    "name": "models",
    "is_healthy": true,
    "has_errors": false,
    "status": "provider_model         healthy  detail\ndense_embedding        yes      ...\nrerank                 yes      ...\nvlm                    yes      ..."
  },
  "time": 0.1
}
```

---

### observer.lock




****:
- `openviking/server/routers/observer.py:observer_lock` - HTTP 
- `openviking/service/debug_service.py:ObserverService.lock` - 
- `openviking/storage/observers/lock_observer.py` - 
- `crates/ov_cli/src/commands/observer.rs` - CLI 





**HTTP API**

```
GET /api/v1/observer/lock
```

```bash
curl -X GET http://localhost:1933/api/v1/observer/lock \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
print(client.observer.lock)
```

**CLI**

```bash
ov observer transaction
```

****

```json
{
  "status": "ok",
  "result": {
    "name": "lock",
    "is_healthy": true,
    "has_errors": false,
    "status": "..."
  },
  "time": 0.1
}
```

---

### observer.retrieval




****:
- `openviking/server/routers/observer.py:observer_retrieval` - HTTP 
- `openviking/service/debug_service.py:ObserverService.retrieval` - 
- `openviking/storage/observers/retrieval_observer.py` - 
- `crates/ov_cli/src/commands/observer.rs` - CLI 





**HTTP API**

```
GET /api/v1/observer/retrieval
```

```bash
curl -X GET http://localhost:1933/api/v1/observer/retrieval \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
print(client.observer.retrieval)
```

**CLI**

```bash
ov observer retrieval
```

****

```json
{
  "status": "ok",
  "result": {
    "name": "retrieval",
    "is_healthy": true,
    "has_errors": false,
    "status": "..."
  },
  "time": 0.1
}
```

---

### observer.system


queuevikingdbmodelslockretrieval

****:
- `openviking/server/routers/observer.py:observer_system` - HTTP 
- `openviking/service/debug_service.py:ObserverService.system` - 
- `crates/ov_cli/src/commands/observer.rs` - CLI 





**HTTP API**

```
GET /api/v1/observer/system
```

```bash
curl -X GET http://localhost:1933/api/v1/observer/system \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
print(client.observer.system())
# [queue] (healthy)
# ...
#
# [vikingdb] (healthy)
# ...
#
# [models] (healthy)
# ...
#
# [system] (healthy)
```

**CLI**

```bash
ov observer system
```

****

```json
{
  "status": "ok",
  "result": {
    "is_healthy": true,
    "errors": [],
    "components": {
      "queue": {
        "name": "queue",
        "is_healthy": true,
        "has_errors": false,
        "status": "..."
      },
      "vikingdb": {
        "name": "vikingdb",
        "is_healthy": true,
        "has_errors": false,
        "status": "..."
      },
      "models": {
        "name": "models",
        "is_healthy": true,
        "has_errors": false,
        "status": "..."
      },
      "lock": {
        "name": "lock",
        "is_healthy": true,
        "has_errors": false,
        "status": "..."
      },
      "retrieval": {
        "name": "retrieval",
        "is_healthy": true,
        "has_errors": false,
        "status": "..."
      }
    }
  },
  "time": 0.1
}
```

---


- [Resources](02-resources.md) - 
- [Retrieval](06-retrieval.md) - 
- [Sessions](05-sessions.md) - 
