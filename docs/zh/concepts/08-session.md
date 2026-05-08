
Session 


****    

 session_id  `client.get_session(..., auto_create=True)`

```python
session = client.session(session_id="chat_001")
session.add_message("user", [TextPart("...")])
session.commit()
```


|  |  |
|------|------|
| `add_message(role, parts)` |  |
| `used(contexts, skill)` | / |
| `commit()` |  +  |
| `get_task(task_id)` |  |

### add_message

```python
session.add_message(
    "user",
    [TextPart("How to configure embedding?")]
)

session.add_message(
    "assistant",
    [
        TextPart("Here's how..."),
        ContextPart(uri="viking://user/memories/profile.md"),
    ]
)
```

### used

```python
session.used(contexts=["viking://user/memories/profile.md"])

session.used(skill={
    "uri": "viking://agent/skills/code-search",
    "input": "search config",
    "output": "found 3 files",
    "success": True
})
```

### commit

```python
result = session.commit()
# {
#   "status": "accepted",
#   "task_id": "uuid-xxx",
#   "archive_uri": "viking://session/.../history/archive_001",
#   "archived": True
# }

task = client.get_task(result["task_id"])
# task["status"]: "pending" | "running" | "completed" | "failed"
# sum(task["result"]["memories_extracted"].values()): 3
```


### Message

```python
@dataclass
class Message:
    id: str              # msg_{UUID}
    role: str            # "user" | "assistant"
    parts: List[Part]
    created_at: datetime
```


|  |  |
|------|------|
| `TextPart` |  |
| `ContextPart` | URI +  |
| `ToolPart` |  +  |



commit() 

**Phase 1**
1.  compression_index
2. `messages.jsonl`
3. 
4.  `task_id`

**Phase 2**
5. LLM  `.abstract.md`  `.overview.md`
6. 
7.  `memory_diff.json`
8.  active_count
9.  `.done` 


```markdown

****: []: [] | [] | []

## Analysis


## Primary Request and Intent


## Key Concepts


## Pending Tasks

```



|  |  |  |  |
|------|------|------|--------|
| **profile** | user | / |  |
| **preferences** | user |  |  |
| **entities** | user | / |  |
| **events** | user | / |  |
| **cases** | agent | + |  |
| **patterns** | agent |  |  |
| **tools** | agent |  |  |
| **skills** | agent |  |  |


```
  LLM   
         
  
         
LLM   candidate(skip/create/none) + item(merge/delete)
         
 AGFS  
```


|  |  |  |
|------|------|------|
| Candidate | `skip` |  |
| Candidate | `create` |  |
| Candidate | `none` |  |
| Existing item | `merge` |  |
| Existing item | `delete` |  |


 `session.commit()`  `memory_diff.json`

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

|  |  |
|------|------|
| `archive_uri` |  URI |
| `extracted_at` |  ISO 8601  |
| `operations.adds` |  `before` |
| `operations.updates` |  `before`  `after` |
| `operations.deletes` |  `deleted_content` |
| `summary` |  |

 `memory_diff.json`


```
viking://session/{session_id}/
 messages.jsonl
 .abstract.md
 .overview.md
 history/
    archive_001/
       messages.jsonl
       .abstract.md
       .overview.md
       memory_diff.json
       .done
    archive_NNN/
 tools/
     {tool_id}/tool.json

viking://user/memories/
 profile.md
 preferences/
 entities/
 events/

viking://agent/memories/
 cases/
 patterns/
 tools/
 skills/
```


- [](./01-architecture.md) - 
- [](./02-context-types.md) - 
- [](./06-extraction.md) - 
- [](./03-context-layers.md) - L0/L1/L2 
