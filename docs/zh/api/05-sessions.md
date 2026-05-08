
L0/L1/L2 token 
- L0abstract: 
- L1overview: 
- L2messages: 


### create_session()




****
1.  session_id
2. 
3. 
4. 

****
- `openviking/session/session.py:Session.__init__()` - Session 
- `openviking/server/routers/sessions.py:create_session()` - HTTP 
- `openviking_cli/client/base.py:BaseClient.create_session()` - Python SDK
- `crates/ov_cli/src/commands/session.rs:new_session()` - CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| session_id | str |  | None |  ID None ID  |


**HTTP API**

```http
POST /api/v1/sessions
```

```bash
curl -X POST http://localhost:1933/api/v1/sessions \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key"

curl -X POST http://localhost:1933/api/v1/sessions \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{"session_id": "my-custom-session-id"}'
```

**Python SDK**

```python
import openviking as ov

client = ov.Client(base_url="http://localhost:1933", api_key="your-key")

result = await client.create_session()
print(f"Session ID: {result['session_id']}")

result = await client.create_session(session_id="my-custom-session-id")
print(f"Session ID: {result['session_id']}")
```

**CLI**

```bash
ov session new
```

****

```json
{
  "status": "ok",
  "result": {
    "session_id": "a1b2c3d4",
    "user": {
      "account_id": "default",
      "user_id": "alice",
      "agent_id": "default"
    }
  },
  "time": 0.1
}
```

---

### list_sessions()


 ID  URI 

****
- `openviking/server/routers/sessions.py:list_sessions()` - HTTP 
- `openviking_cli/client/base.py:BaseClient.list_sessions()` - Python SDK
- `crates/ov_cli/src/commands/session.rs:list_sessions()` - CLI 


****




**HTTP API**

```http
GET /api/v1/sessions
```

```bash
curl -X GET http://localhost:1933/api/v1/sessions \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
import openviking as ov

client = ov.Client(base_url="http://localhost:1933", api_key="your-key")

sessions = await client.list_sessions()
for s in sessions:
    print(f"{s['session_id']} -> {s['uri']}")
```

**CLI**

```bash
ov session list
```

****

```json
{
  "status": "ok",
  "result": [
    {
      "session_id": "a1b2c3d4",
      "uri": "viking://session/alice/a1b2c3d4",
      "is_dir": true
    },
    {
      "session_id": "e5f6g7h8",
      "uri": "viking://session/alice/e5f6g7h8",
      "is_dir": true
    }
  ],
  "time": 0.1
}
```

---

### get_session()




****
- `message_count`:  live session 
- `total_message_count`:  live 
- `commit_count`: 
- `memories_extracted`: 
- `last_commit_at`: 

****
- `openviking/session/session.py:Session.load()` - 
- `openviking/server/routers/sessions.py:get_session()` - HTTP 
- `openviking_cli/client/base.py:BaseClient.get_session()` - Python SDK
- `crates/ov_cli/src/commands/session.rs:get_session()` - CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| session_id | str |  | - |  ID |
| auto_create | bool |  | False |  |


**HTTP API**

```http
GET /api/v1/sessions/{session_id}?auto_create=false
```

```bash
curl -X GET http://localhost:1933/api/v1/sessions/a1b2c3d4 \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
import openviking as ov

client = ov.Client(base_url="http://localhost:1933", api_key="your-key")

info = await client.get_session("a1b2c3d4")
print(f"Live Messages: {info['message_count']}")
print(f"Total Messages: {info.get('total_message_count', 'n/a')}")
print(f"Commits: {info['commit_count']}")

info = await client.get_session("a1b2c3d4", auto_create=True)
```

**CLI**

```bash
ov session get a1b2c3d4
```

****

```json
{
  "status": "ok",
  "result": {
    "session_id": "a1b2c3d4",
    "created_at": "2026-03-23T10:00:00+08:00",
    "updated_at": "2026-03-23T11:30:00+08:00",
    "message_count": 5,
    "total_message_count": 20,
    "commit_count": 3,
    "memories_extracted": {
      "profile": 1,
      "preferences": 2,
      "entities": 3,
      "events": 1,
      "cases": 2,
      "patterns": 1,
      "tools": 0,
      "skills": 0,
      "total": 10
    },
    "last_commit_at": "2026-03-23T11:00:00+08:00",
    "llm_token_usage": {
      "prompt_tokens": 5200,
      "completion_tokens": 1800,
      "total_tokens": 7000
    },
    "user": {
      "account_id": "default",
      "user_id": "alice",
      "agent_id": "default"
    },
    "pending_tokens": 450
  }
}
```

---

### get_session_context()


 LLM 

****
- `latest_archive_overview`:  overview  token budget 
- `pre_archive_abstracts`:  API 
- `messages`:  live session 
- `estimatedTokens`:  token 
- `stats`: 

**token budget **
1. 
2.  overview
3. pre_archive_abstracts 

****
- `openviking/session/session.py:Session.get_session_context()` - 
- `openviking/server/routers/sessions.py:get_session_context()` - HTTP 
- `openviking_cli/client/base.py:BaseClient.get_session_context()` - Python SDK
- `crates/ov_cli/src/commands/session.rs:get_session_context()` - CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| session_id | str |  | - |  ID |
| token_budget | int |  | 128000 | active messages  assembled archive payload  token  |


**HTTP API**

```http
GET /api/v1/sessions/{session_id}/context?token_budget=128000
```

```bash
curl -X GET "http://localhost:1933/api/v1/sessions/a1b2c3d4/context?token_budget=128000" \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
import openviking as ov

client = ov.Client(base_url="http://localhost:1933", api_key="your-key")

context = await client.get_session_context("a1b2c3d4", token_budget=128000)
print(context["latest_archive_overview"])
print(len(context["messages"]))
```

**CLI**

```bash
ov session get-session-context a1b2c3d4 --token-budget 128000
```

****

```json
{
  "status": "ok",
  "result": {
    "latest_archive_overview": "# Session Summary\n\n**Overview**: User discussed deployment and auth setup.",
    "pre_archive_abstracts": [],
    "messages": [
      {
        "id": "msg_pending_1",
        "role": "user",
        "parts": [
          {"type": "text", "text": "Pending user message"}
        ],
        "created_at": "2026-03-24T09:10:11Z"
      },
      {
        "id": "msg_live_1",
        "role": "assistant",
        "parts": [
          {"type": "text", "text": "Current live message"}
        ],
        "created_at": "2026-03-24T09:10:20Z"
      }
    ],
    "estimatedTokens": 160,
    "stats": {
      "totalArchives": 2,
      "includedArchives": 1,
      "droppedArchives": 0,
      "failedArchives": 0,
      "activeTokens": 98,
      "archiveTokens": 62
    }
  }
}
```

---

### get_session_archive()


 `get_session_context()` 

****
- `openviking/session/session.py:Session.get_session_archive()` - 
- `openviking/server/routers/sessions.py:get_session_archive()` - HTTP 
- `openviking_cli/client/base.py:BaseClient.get_session_archive()` - Python SDK
- `crates/ov_cli/src/commands/session.rs:get_session_archive()` - CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| session_id | str |  | - |  ID |
| archive_id | str |  | - |  ID `archive_002` |


**HTTP API**

```http
GET /api/v1/sessions/{session_id}/archives/{archive_id}
```

```bash
curl -X GET "http://localhost:1933/api/v1/sessions/a1b2c3d4/archives/archive_002" \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
import openviking as ov

client = ov.Client(base_url="http://localhost:1933", api_key="your-key")

archive = await client.get_session_archive("a1b2c3d4", "archive_002")
print(archive["archive_id"])
print(archive["overview"])
print(len(archive["messages"]))
```

**CLI**

```bash
ov session get-session-archive a1b2c3d4 archive_002
```

****

```json
{
  "status": "ok",
  "result": {
    "archive_id": "archive_002",
    "abstract": "",
    "overview": "
    "messages": [
      {
        "id": "msg_archive_1",
        "role": "user",
        "parts": [
          {"type": "text", "text": ""}
        ],
        "created_at": "2026-03-24T08:55:01Z"
      },
      {
        "id": "msg_archive_2",
        "role": "assistant",
        "parts": [
          {"type": "text", "text": ""}
        ],
        "created_at": "2026-03-24T08:55:18Z"
      }
    ]
  }
}
```

****

 archive  session 404

```json
{
  "status": "error",
  "error": {
    "code": "NOT_FOUND",
    "message": "Archive archive_002 not found"
  }
}
```

---

### delete_session()




****
- `openviking/server/routers/sessions.py:delete_session()` - HTTP 
- `openviking_cli/client/base.py:BaseClient.delete_session()` - Python SDK
- `crates/ov_cli/src/commands/session.rs:delete_session()` - CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| session_id | str |  | - |  ID |


**HTTP API**

```http
DELETE /api/v1/sessions/{session_id}
```

```bash
curl -X DELETE http://localhost:1933/api/v1/sessions/a1b2c3d4 \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
import openviking as ov

client = ov.Client(base_url="http://localhost:1933", api_key="your-key")

await client.delete_session("a1b2c3d4")
```

**CLI**

```bash
ov session delete a1b2c3d4
```

****

```json
{
  "status": "ok",
  "result": {
    "session_id": "a1b2c3d4"
  },
  "time": 0.1
}
```

---

### add_message()


 Parts 

**Part **
- `TextPart`: 
- `ContextPart`: 
- `ToolPart`: 

****
- `openviking/session/session.py:Session.add_message()` - 
- `openviking/server/routers/sessions.py:add_message()` - HTTP 
- `openviking_cli/client/base.py:BaseClient.add_message()` - Python SDK
- `crates/ov_cli/src/commands/session.rs:add_message()` - CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| session_id | str |  | - |  ID |
| role | str |  | - | "user"  "assistant" |
| parts | List[Part] |  | - | Python SDK HTTP API  content  |
| content | str |  | - | HTTP API  parts  |
| created_at | str |  | None |  ISO 8601  |
| role_id | str |  | None |  ID |

> ****HTTP API 
> 1. **** `content` 
> 2. **Parts ** `parts`  Part 
>
>  `content`  `parts``parts` 

**Part Python SDK**

```python
from openviking.message import TextPart, ContextPart, ToolPart

TextPart(text="Hello, how can I help?")

ContextPart(
    uri="viking://resources/docs/auth/",
    context_type="resource",
    abstract="Authentication guide..."
)

ToolPart(
    tool_id="call_123",
    tool_name="search_web",
    skill_uri="viking://agent/skills/search-web/",
    tool_input={"query": "OAuth best practices"},
    tool_output="",
    tool_status="pending"  # "pending""running""completed""error"
)
```


**HTTP API**

```http
POST /api/v1/sessions/{session_id}/messages
```

****

```bash
curl -X POST http://localhost:1933/api/v1/sessions/a1b2c3d4/messages \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{
    "role": "user",
    "content": "How do I authenticate users?"
  }'
```

**Parts  Part **

```bash
curl -X POST http://localhost:1933/api/v1/sessions/a1b2c3d4/messages \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{
    "role": "assistant",
    "parts": [
      {"type": "text", "text": "Based on the authentication guide..."},
      {"type": "context", "uri": "viking://resources/docs/auth/", "context_type": "resource", "abstract": "Auth guide"}
    ]
  }'

curl -X POST http://localhost:1933/api/v1/sessions/a1b2c3d4/messages \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{
    "role": "assistant",
    "parts": [
      {"type": "text", "text": "Let me search for that..."},
      {"type": "tool", "tool_id": "call_123", "tool_name": "search_web", "tool_input": {"query": "OAuth"}, "tool_status": "completed", "tool_output": "Results..."}
    ]
  }'
```

**Python SDK**

```python
import openviking as ov
from openviking.message import TextPart, ContextPart

client = ov.Client(base_url="http://localhost:1933", api_key="your-key")

await client.add_message(
    session_id="a1b2c3d4",
    role="user",
    content="How do I authenticate users?"
)

await client.add_message(
    session_id="a1b2c3d4",
    role="assistant",
    parts=[
        TextPart(text="Based on the documentation, you can configure embedding..."),
        ContextPart(
            uri="viking://resources/docs/auth/",
            context_type="resource",
            abstract="Authentication guide"
        )
    ]
)
```

**CLI**

```bash
ov session add-message a1b2c3d4 --role user --content "How do I authenticate users?"
```

****

```json
{
  "status": "ok",
  "result": {
    "session_id": "a1b2c3d4",
    "message_count": 2
  },
  "time": 0.1
}
```

---

### used()


 `commit()`  `active_count`

****
- `openviking/session/session.py:Session.used()` - 
- `openviking/server/routers/sessions.py:record_used()` - HTTP 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| session_id | str |  | - |  ID |
| contexts | List[str] |  | None |  URI  |
| skill | Dict[str, Any] |  | None |  `uri``input``output``success`  |


**HTTP API**

```http
POST /api/v1/sessions/{session_id}/used
```

```bash
curl -X POST http://localhost:1933/api/v1/sessions/a1b2c3d4/used \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{"contexts": ["viking://resources/docs/auth/"]}'

curl -X POST http://localhost:1933/api/v1/sessions/a1b2c3d4/used \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{"skill": {"uri": "viking://agent/skills/search-web/", "input": {"query": "OAuth"}, "output": "Results...", "success": true}}'
```

**Python SDK**

```python
import openviking as ov

client = ov.Client(base_url="http://localhost:1933", api_key="your-key")

await client.session_used(
    session_id="a1b2c3d4",
    contexts=["viking://resources/docs/auth/"]
)

await client.session_used(
    session_id="a1b2c3d4",
    skill={
        "uri": "viking://agent/skills/search-web/",
        "input": {"query": "OAuth"},
        "output": "Results...",
        "success": True
    }
)
```

****

```json
{
  "status": "ok",
  "result": {
    "session_id": "a1b2c3d4",
    "contexts_used": 1,
    "skills_used": 0
  },
  "time": 0.1
}
```

---

### commit()


Phase 1Phase 2 `task_id` 

****
- **Phase 1**:  live session
- **Phase 2**: L0/L1 active_count

****
-  session  commit  `task_id`
-  Phase 2  archive `archive_N+1`  `archive_N`  `.done` 
-  archive  `.done` commit 

****
- `openviking/session/session.py:Session.commit_async()` - 
- `openviking/server/routers/sessions.py:commit_session()` - HTTP 
- `openviking_cli/client/base.py:BaseClient.commit_session()` - Python SDK
- `crates/ov_cli/src/commands/session.rs:commit_session()` - CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| session_id | str |  | - |  ID |


**HTTP API**

```http
POST /api/v1/sessions/{session_id}/commit
```

```bash
curl -X POST http://localhost:1933/api/v1/sessions/a1b2c3d4/commit \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key"

curl -X GET http://localhost:1933/api/v1/tasks/{task_id} \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
import openviking as ov

client = ov.Client(base_url="http://localhost:1933", api_key="your-key")

result = await client.commit_session("a1b2c3d4")
print(f"Status: {result['status']}")
print(f"Task ID: {result['task_id']}")

task = await client.get_task(result["task_id"])
if task["status"] == "completed":
    memories = task["result"]["memories_extracted"]
    total = sum(memories.values())
    print(f"Memories extracted: {total}")
```

**CLI**

```bash
ov session commit a1b2c3d4
```

****

```json
{
  "status": "ok",
  "result": {
    "session_id": "a1b2c3d4",
    "status": "accepted",
    "task_id": "uuid-xxx",
    "archive_uri": "viking://session/alice/a1b2c3d4/history/archive_001",
    "archived": true
  }
}
```

---

### extract()


 HTTP API commit 

****
- `openviking/server/routers/sessions.py:extract_session()` - HTTP 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| session_id | str |  | - |  ID |


**HTTP API**

```http
POST /api/v1/sessions/{session_id}/extract
```

```bash
curl -X POST http://localhost:1933/api/v1/sessions/a1b2c3d4/extract \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key"
```

****



---

### get_task()


 commit 

****
- `pending`: 
- `running`: 
- `completed`: 
- `failed`: 

****
- `openviking/server/routers/tasks.py:get_task()` - HTTP 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| task_id | str |  | - |  ID commit  |


**HTTP API**

```http
GET /api/v1/tasks/{task_id}
```

```bash
curl -X GET http://localhost:1933/api/v1/tasks/uuid-xxx \
  -H "X-API-Key: your-key"
```

**Python SDK**

```python
import openviking as ov

client = ov.Client(base_url="http://localhost:1933", api_key="your-key")

task = await client.get_task(task_id="uuid-xxx")
print(f"Status: {task['status']}")
```

****

```json
{
  "status": "ok",
  "result": {
    "task_id": "uuid-xxx",
    "task_type": "session_commit",
    "status": "running"
  }
}
```

****

```json
{
  "status": "ok",
  "result": {
    "task_id": "uuid-xxx",
    "task_type": "session_commit",
    "status": "completed",
    "result": {
      "session_id": "a1b2c3d4",
      "archive_uri": "viking://session/alice/a1b2c3d4/history/archive_001",
      "memories_extracted": {
        "profile": 1,
        "preferences": 2,
        "entities": 1,
        "cases": 1
      },
      "active_count_updated": 2,
      "token_usage": {
        "llm": {
          "prompt_tokens": 5200,
          "completion_tokens": 1800,
          "total_tokens": 7000
        },
        "embedding": {
          "total_tokens": 1500
        },
        "total": {
          "total_tokens": 8500
        }
      }
    }
  }
}
```

---

### list_tasks()


 HTTP API

****
- `openviking/server/routers/tasks.py:list_tasks()` - HTTP 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| task_type | str |  | None |  `session_commit` |
| status | str |  | None | `pending``running``completed``failed` |
| resource_id | str |  | None |  ID  ID |
| limit | int |  | 50 |  |


**HTTP API**

```http
GET /api/v1/tasks?task_type=session_commit&status=running&limit=20
```

```bash
curl -X GET "http://localhost:1933/api/v1/tasks?task_type=session_commit&status=running&limit=20" \
  -H "X-API-Key: your-key"
```

****

```json
{
  "status": "ok",
  "result": [
    {
      "task_id": "uuid-xxx",
      "task_type": "session_commit",
      "status": "running",
      "resource_id": "a1b2c3d4",
      "created_at": 1770000000.0,
      "updated_at": 1770000005.0,
      "result": null,
      "error": null
    }
  ]
}
```

---


|  |  |  |
|------|------|------|
| uri | str |  Viking URI`viking://session/{session_id}/` |
| messages | List[Message] |  |
| stats | SessionStats |  |
| summary | str |  |
| usage_records | List[Usage] |  |

---


```
viking://session/{user_id}/{session_id}/
 .abstract.md
 .overview.md
 .meta.json
 .relations.json
 messages.jsonl
 tools/
    {tool_id}/
        tool.json
 history/
     archive_001/
        messages.jsonl
        .abstract.md
        .overview.md
        .meta.json
        memory_diff.json
        .done
        .failed.json
     archive_002/
```


 `memory_diff.json`

```json
{
  "archive_uri": "viking://session/{session_id}/history/archive_001",
  "extracted_at": "2026-04-21T10:00:00Z",
  "operations": {
    "adds": [
      {
        "uri": "memory/user/xxx/identity.md",
        "memory_type": "identity",
        "after": ""
      }
    ],
    "updates": [
      {
        "uri": "memory/user/xxx/context/project.md",
        "memory_type": "context",
        "before": "",
        "after": ""
      }
    ],
    "deletes": [
      {
        "uri": "memory/user/xxx/context/old.md",
        "memory_type": "context",
        "deleted_content": ""
      }
    ]
  },
  "summary": {
    "total_adds": 1,
    "total_updates": 1,
    "total_deletes": 1
  }
}
```

|  |  |  |
|------|------|------|
| `archive_uri` | str |  URI |
| `extracted_at` | str |  ISO 8601  |
| `operations.adds` | array | `uri``memory_type``after` |
| `operations.updates` | array | `uri``memory_type``before``after` |
| `operations.deletes` | array | `uri``memory_type``deleted_content` |
| `summary.total_adds` | int |  |
| `summary.total_updates` | int |  |
| `summary.total_deletes` | int |  |

 `memory_diff.json`

---


|  |  |  |
|------|------|------|
| profile | `user/memories/profile.md` |  |
| preferences | `user/memories/preferences/` |  |
| entities | `user/memories/entities/` |  |
| events | `user/memories/events/` |  |
| cases | `agent/memories/cases/` | - |
| patterns | `agent/memories/patterns/` |  |
| tools | `agent/memories/tools/` |  |
| skills | `agent/memories/skills/` |  |

---


**Python SDK**

```python
import openviking as ov
from openviking.message import TextPart, ContextPart

client = ov.Client(base_url="http://localhost:1933", api_key="your-key")

session_result = await client.create_session()
session_id = session_result["session_id"]
print(f"Session created: {session_id}")

await client.add_message(
    session_id=session_id,
    role="user",
    content="How do I configure embedding?"
)

results = await client.search("embedding configuration", session_id=session_id)

if results.resources:
    await client.add_message(
        session_id=session_id,
        role="assistant",
        parts=[
            TextPart(text="Based on the documentation, you can configure embedding..."),
            ContextPart(
                uri=results.resources[0].uri,
                context_type="resource",
                abstract=results.resources[0].abstract
            )
        ]
    )

    await client.session_used(
        session_id=session_id,
        contexts=[results.resources[0].uri]
    )

commit_result = await client.commit_session(session_id)
print(f"Task ID: {commit_result['task_id']}")

task = await client.get_task(commit_result["task_id"])
if task and task["status"] == "completed":
    memories = task["result"]["memories_extracted"]
    total = sum(memories.values())
    print(f"Memories extracted: {total}")
```

**HTTP API**

```bash
curl -X POST http://localhost:1933/api/v1/sessions \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key"

curl -X POST http://localhost:1933/api/v1/sessions/a1b2c3d4/messages \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{"role": "user", "content": "How do I configure embedding?"}'

curl -X POST http://localhost:1933/api/v1/search/search \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{"query": "embedding configuration", "session_id": "a1b2c3d4"}'

curl -X POST http://localhost:1933/api/v1/sessions/a1b2c3d4/messages \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{"role": "assistant", "content": "Based on the documentation, you can configure embedding..."}'

curl -X POST http://localhost:1933/api/v1/sessions/a1b2c3d4/used \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{"contexts": ["viking://resources/docs/embedding/"]}'

curl -X POST http://localhost:1933/api/v1/sessions/a1b2c3d4/commit \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key"

curl -X GET http://localhost:1933/api/v1/tasks/uuid-xxx \
  -H "X-API-Key: your-key"
```



```python
session_info = await client.get_session(session_id)
if session_info["message_count"] > 10:
    await client.commit_session(session_id)
```


```python
if context_was_useful:
    await client.session_used(session_id=session_id, contexts=[ctx.uri])
```


```python
results = await client.search(query, session_id=session_id)
```

---


- [](../concepts/02-context-types.md) - 
- [](06-retrieval.md) - 
- [](02-resources.md) - 
