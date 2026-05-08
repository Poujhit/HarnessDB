
 telemetry  OpenViking token 



- 
-  token 
- 

`ov tui`  `OpenViking Console` [](05-observability.md)


Telemetry OpenViking  `telemetry` 



```json
{
  "status": "ok",
  "result": {"...": "..."},
  "telemetry": {
    "id": "tm_xxx",
    "summary": {
      "operation": "search.find",
      "status": "ok",
      "duration_ms": 31.2,
      "tokens": {
        "total": 24,
        "llm": {
          "input": 12,
          "output": 6,
          "total": 18
        }
      },
      "vector": {
        "searches": 3,
        "scored": 26,
        "passed": 8,
        "returned": 5
      }
    }
  }
}
```



- `telemetry.id`  ID
- `telemetry.summary` 
- 
-  `0` 


### HTTP API

 operation telemetry

- `POST /api/v1/search/find`
- `POST /api/v1/search/search`
- `POST /api/v1/resources/temp_upload`
- `POST /api/v1/resources`
- `POST /api/v1/skills`
- `POST /api/v1/sessions/{session_id}/commit`

### Python SDK

Python  telemetry 

- `add_resource(...)`
- `add_skill(...)`
- `find(...)`
- `search(...)`
- `commit_session(...)`
- `Session.commit(...)`



 JSON body`telemetry` 

```json
{"telemetry": true}
```

```json
{"telemetry": {"summary": true}}
```

`true`  `{"summary": true}`  `telemetry.id + telemetry.summary`

 `summary` 

 telemetry

```json
{"telemetry": false}
```

```json
{"telemetry": {"summary": false}}
```


`POST /api/v1/resources/temp_upload`  multipart form  telemetry 

```bash
curl -X POST http://localhost:1933/api/v1/resources/temp_upload \
  -H "X-API-Key: your-key" \
  -F "file=@./notes.md" \
  -F "telemetry=true"
```


 `upload_mode`  `local` `shared`Python HTTP client / CLI  `ovcli.conf`  `upload.mode = "shared"` 


summary  3 

- `operation`
- `status`
- `duration_ms`



- `tokens`LLM  embedding  token 
- `vector`
- `resource`
- `queue`
- `semantic_nodes`
- `memory`
- `errors`




 0


|  |  |
| --- | --- |
| `telemetry.id` |  ID |
| `summary.operation` |  `search.find``resources.add_resource``session.commit` |
| `summary.status` | telemetry  `ok`  `error` |
| `summary.duration_ms` |  |

### `summary.tokens`

|  |  |
| --- | --- |
| `summary.tokens.total` |  token  |
| `summary.tokens.llm.input` | LLM  token  |
| `summary.tokens.llm.output` | LLM  token  |
| `summary.tokens.llm.total` | LLM token  |
| `summary.tokens.embedding.total` | embedding  token  |

### `summary.vector`

|  |  |
| --- | --- |
| `summary.vector.searches` |  |
| `summary.vector.scored` |  |
| `summary.vector.passed` |  |
| `summary.vector.returned` |  |
| `summary.vector.scanned` |  |
| `summary.vector.scan_reason` |  |

### `summary.resource`

 `resources.add_resource` 

|  |  |
| --- | --- |
| `summary.resource.request.duration_ms` | add-resource  |
| `summary.resource.process.duration_ms` |  |
| `summary.resource.process.parse.duration_ms` |  |
| `summary.resource.process.parse.warnings_count` |  warning  |
| `summary.resource.process.finalize.duration_ms` |  finalize  |
| `summary.resource.process.summarize.duration_ms` | summarize  vectorize  |
| `summary.resource.wait.duration_ms` | `wait=true`  |
| `summary.resource.watch.duration_ms` |  watch  |
| `summary.resource.flags.wait` |  `wait=true` |
| `summary.resource.flags.build_index` |  `build_index` |
| `summary.resource.flags.summarize` |  `summarize` |
| `summary.resource.flags.watch_enabled` |  watch  |

### `summary.queue`



|  |  |
| --- | --- |
| `summary.queue.semantic.processed` |  semantic queue  |
| `summary.queue.semantic.error_count` | semantic queue  |
| `summary.queue.embedding.processed` |  embedding queue  |
| `summary.queue.embedding.error_count` | embedding queue  |

### `summary.semantic_nodes`

|  |  |
| --- | --- |
| `summary.semantic_nodes.total` | DAG  |
| `summary.semantic_nodes.done` |  |
| `summary.semantic_nodes.pending` |  |
| `summary.semantic_nodes.running` |  |

### `summary.memory`

 `session.commit` 

|  |  |
| --- | --- |
| `summary.memory.extracted` |  memory  |
| `summary.memory.extract.duration_ms` | memory extract  |
| `summary.memory.extract.candidates.total` |  |
| `summary.memory.extract.candidates.standard` |  memory candidate  |
| `summary.memory.extract.candidates.tool_skill` | tool  skill candidate  |
| `summary.memory.extract.actions.created` |  memory  |
| `summary.memory.extract.actions.merged` |  memory  |
| `summary.memory.extract.actions.deleted` |  memory  |
| `summary.memory.extract.actions.skipped` |  candidate  |
| `summary.memory.extract.stages.prepare_inputs_ms` |  |
| `summary.memory.extract.stages.llm_extract_ms` |  LLM  |
| `summary.memory.extract.stages.normalize_candidates_ms` |  |
| `summary.memory.extract.stages.tool_skill_stats_ms` |  tool  skill  |
| `summary.memory.extract.stages.profile_create_ms` |  profile memory  |
| `summary.memory.extract.stages.tool_skill_merge_ms` |  tool  skill memory  |
| `summary.memory.extract.stages.dedup_ms` | candidate  |
| `summary.memory.extract.stages.create_memory_ms` |  memory  |
| `summary.memory.extract.stages.merge_existing_ms` |  memory  |
| `summary.memory.extract.stages.delete_existing_ms` |  memory  |
| `summary.memory.extract.stages.create_relations_ms` |  used-uri relations  |
| `summary.memory.extract.stages.flush_semantic_ms` | flush semantic queue  |

### `summary.errors`

|  |  |
| --- | --- |
| `summary.errors.stage` |  |
| `summary.errors.error_code` |  |
| `summary.errors.message` |  |



```bash
curl -X POST http://localhost:1933/api/v1/search/find \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{
    "query": "memory dedup",
    "limit": 5,
    "telemetry": true
  }'
```


```bash
curl -X POST http://localhost:1933/api/v1/resources \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{
    "path": "./docs/readme.md",
    "reason": "telemetry demo",
    "wait": true,
    "telemetry": true
  }'
```

### Python SDK

```python
from openviking import AsyncOpenVikingClient

client = AsyncOpenVikingClient(config_path="/path/to/config.yaml")
await client.initialize()

result = await client.find("memory dedup", telemetry=True)
print(result["telemetry"]["summary"]["operation"])
print(result["telemetry"]["summary"]["duration_ms"])
```


-  summary-only telemetry
- `{"telemetry": {"events": true}}` 
- 
- `session.commit`  `wait=true`  telemetry
-  `session.commit`  `wait=false`  telemetry `INVALID_ARGUMENT`
- telemetry  summary 


- [](05-observability.md)
- [](04-authentication.md)
- [ API](../api/07-system.md)
