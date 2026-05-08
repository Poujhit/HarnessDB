




OpenViking 

1. **** namedescriptioncontent 
2. **SKILL.md ** YAML frontmatter  Markdown 
3. **MCP Tool ** OpenViking 


 `viking:

```
viking://agent/skills/
+-- search-web/
|   +-- .abstract.md
|   +-- .overview.md
|   +-- SKILL.md
|   +-- [auxiliary files]
+-- calculator/
|   +-- .abstract.md
|   +-- .overview.md
|   +-- SKILL.md
+-- ...
```


 YAML frontmatter  SKILL.md 

```markdown
---
name: skill-name
description: Brief description of the skill
allowed_tools:
  - Tool1
  - Tool2
tags:
  - tag1
  - tag2
---

# Skill Name

Full skill documentation in Markdown format.

## Parameters
- **param1** (type, required): Description
- **param2** (type, optional): Description

## Usage
When and how to use this skill.

## Examples
Concrete examples of skill invocation.
```

****

|  |  |  |
|------|------|------|
| name | str |  kebab-case|
| description | str |  |

****

|  |  |  |
|------|------|------|
| allowed_tools | List[str] |  |
| tags | List[str] |  |


OpenViking  MCP Tool 

**** `inputSchema`  MCP 

****
1.  kebab-case
2. 
3.  `inputSchema.properties` 
4.  `inputSchema.required` 
5.  Markdown 

****

MCP 
```python
{
    "name": "search_web",
    "description": "Search the web",
    "inputSchema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search query"
            },
            "limit": {
                "type": "integer",
                "description": "Max results"
            }
        },
        "required": ["query"]
    }
}
```


```python
{
    "name": "search-web",
    "description": "Search the web",
    "content": """---
name: search-web
description: Search the web
---

# search-web

Search the web

## Parameters

- **query** (string) (required): Search query
- **limit** (integer) (optional): Max results

## Usage

This tool wraps the MCP tool `search-web`. Call this when the user needs functionality matching the description above.
"""
}
```


### add_skill






****
1. 
2. SKILL.md MCP 
3. 
4.  `viking:
5.  `wait=True`

****
- `openviking/client/local.py:LocalClient.add_skill` - SDK 
- `openviking_cli/client/http.py:AsyncHTTPClient.add_skill` - SDK HTTP
- `openviking/server/routers/resources.py:add_skill` - HTTP 
- `openviking/service/resource_service.py:ResourceService.add_skill` - 
- `crates/ov_cli/src/handlers.rs:handle_add_skill` - CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| data | Any |  | - |  `temp_file_id`  |
| temp_file_id | string |  | - |  ID `temp_upload`  `data`  |
| wait | bool |  | False |  |
| timeout | float |  | None |  `wait=True`  |
| telemetry | TelemetryRequest |  | False |  |

****

- ****
  - Python SDK  CLI  `SKILL.md`  HTTP  API
  -  HTTP 
    1.  `data`  skill 
    2.  `data`  `SKILL.md` 
    3.  `POST /api/v1/resources/temp_upload`  `SKILL.md` /zip  `POST /api/v1/skills`  `temp_file_id`
    4. `temp_upload`  `upload_mode=shared` Python HTTP client / CLI  `ovcli.conf`  `upload.mode = "shared"` 
  - `POST /api/v1/skills`  `data` 

- ****
  1. **** `name``description``content` 
  2. **MCP Tool ** `name``description``inputSchema` 
  3. **SKILL.md ** SKILL.md 
  4. **** `SKILL.md`  `SKILL.md` 


**HTTP API**

```
POST /api/v1/skills
Content-Type: application/json
```

```bash
curl -X POST http://localhost:1933/api/v1/skills \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{
    "data": {
      "name": "search-web",
      "description": "Search the web for current information",
      "content": "# search-web\n\nSearch the web for current information.\n\n## Parameters\n- **query** (string, required): Search query\n- **limit** (integer, optional): Max results, default 10"
    },
    "wait": true
  }'

curl -X POST http://localhost:1933/api/v1/skills \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{
    "data": "---\nname: my-skill\ndescription: My custom skill\n---\n\n# My Skill\n\nSkill content here."
  }'

curl -X POST http://localhost:1933/api/v1/skills \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{
    "data": {
      "name": "calculator",
      "description": "Perform mathematical calculations",
      "inputSchema": {
        "type": "object",
        "properties": {
          "expression": {
            "type": "string",
            "description": "Mathematical expression to evaluate"
          }
        },
        "required": ["expression"]
      }
    }
  }'

TEMP_FILE_ID=$(
  curl -s -X POST http://localhost:1933/api/v1/resources/temp_upload \
    -H "X-API-Key: your-key" \
    -F "file=@./skills/my-skill.json" \
  | jq -r '.result.temp_file_id'
)

curl -X POST http://localhost:1933/api/v1/skills \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d "{
    \"temp_file_id\": \"$TEMP_FILE_ID\"
  }"
```

**Python SDK**

```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933", api_key="your-key")
client.initialize()

skill = {
    "name": "search-web",
    "description": "Search the web for current information",
    "content": """# search-web

Search the web for current information.

## Parameters
- **query** (string, required): Search query
- **limit** (integer, optional): Max results, default 10
"""
}
result = client.add_skill(skill)
print(f"Added: {result['root_uri']}")

mcp_tool = {
    "name": "calculator",
    "description": "Perform mathematical calculations",
    "inputSchema": {
        "type": "object",
        "properties": {
            "expression": {
                "type": "string",
                "description": "Mathematical expression to evaluate"
            }
        },
        "required": ["expression"]
    }
}
result = client.add_skill(mcp_tool)
print(f"Added: {result['uri']}")

result = client.add_skill("./skills/search-web/SKILL.md")
print(f"Added: {result['uri']}")

result = client.add_skill("./skills/code-runner/")
print(f"Added: {result['uri']}")
print(f"Auxiliary files: {result['auxiliary_files']}")

result = client.add_skill("./skills/my-skill/", wait=True)
client.wait_processed()
```

**CLI**

```bash
ov add-skill ./skills/my-skill.json
ov add-skill ./skills/search-web/SKILL.md
ov add-skill ./skills/code-runner/

ov add-skill ./skills/my-skill/ --wait

ov add-skill ./skills/my-skill/ -o json
```

****

**HTTP API  (JSON)**
```json
{
  "status": "ok",
  "result": {
    "status": "success",
    "root_uri": "viking://agent/skills/my-skill/",
    "uri": "viking://agent/skills/my-skill/",
    "name": "my-skill",
    "auxiliary_files": 2,
    "queue_status": {
      "pending": 0,
      "processing": 0,
      "completed": 1
    }
  },
  "telemetry": {
    "operation_id": "550e8400-e29b-41d4-a716-446655440000"
  },
  "time": 0.1
}
```

**CLI **
```
Note: Skill is being processed in the background.
Use 'ov wait' to wait for completion, or 'ov observer queue' to check status.
status          success
root_uri        viking://agent/skills/my-skill
uri             viking://agent/skills/my-skill
name            my-skill
auxiliary_files 2
```

**CLI JSON  -o json**
```json
{
  "status": "success",
  "root_uri": "viking://agent/skills/my-skill",
  "uri": "viking://agent/skills/my-skill",
  "name": "my-skill",
  "auxiliary_files": 2
}
```

****

|  |  |  |
|------|------|------|
| `status` | string | `success` `error`  |
| `root_uri` | string |  OpenViking  URI `uri`|
| `uri` | string |  OpenViking  URI `root_uri`|
| `name` | string |  |
| `auxiliary_files` | number |  |
| `queue_status` | object |  `wait=True`  `pending``processing``completed`  |


****

 skill  HTTP  envelope 2xx HTTP 

```json
{
  "status": "error",
  "error": {
    "code": "PROCESSING_ERROR",
    "message": "Skill parse error: invalid skill metadata"
  }
}
```

Python HTTP SDK `ProcessingError`



**Python SDK**

```python
skills = client.ls("viking://agent/skills/")
for skill in skills:
    print(f"{skill['name']}")

names = client.ls("viking://agent/skills/", simple=True)
print(names)
```

**HTTP API**

```bash
curl -X GET "http://localhost:1933/api/v1/fs/ls?uri=viking://agent/skills/" \
  -H "X-API-Key: your-key"
```


**Python SDK**

```python
uri = "viking://agent/skills/search-web/"

abstract = client.abstract(uri)
print(f"Abstract: {abstract}")

overview = client.overview(uri)
print(f"Overview: {overview}")

content = client.read(uri)
print(f"Content: {content}")
```

**HTTP API**

```bash
curl -X GET "http://localhost:1933/api/v1/content/abstract?uri=viking://agent/skills/search-web/" \
  -H "X-API-Key: your-key"

curl -X GET "http://localhost:1933/api/v1/content/overview?uri=viking://agent/skills/search-web/" \
  -H "X-API-Key: your-key"

curl -X GET "http://localhost:1933/api/v1/content/read?uri=viking://agent/skills/search-web/" \
  -H "X-API-Key: your-key"
```


**Python SDK**

```python
results = client.find(
    "search the internet",
    target_uri="viking://agent/skills/",
    limit=5
)

for ctx in results.skills:
    print(f"Skill: {ctx.uri}")
    print(f"Score: {ctx.score:.3f}")
    print(f"Description: {ctx.abstract}")
```

**HTTP API**

```bash
curl -X POST http://localhost:1933/api/v1/search/find \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{
    "query": "search the internet",
    "target_uri": "viking://agent/skills/",
    "limit": 5
  }'
```


**Python SDK**

```python
client.rm("viking://agent/skills/old-skill/", recursive=True)
```

**HTTP API**

```bash
curl -X DELETE "http://localhost:1933/api/v1/fs?uri=viking://agent/skills/old-skill/&recursive=true" \
  -H "X-API-Key: your-key"
```



```python
skill = {
    "name": "search-web",
    "description": "Search the web for current information using Google",
    ...
}

skill = {
    "name": "search",
    "description": "Search",
    ...
}
```


 kebab-case
- `search-web`
- `searchWeb`
- `search_web`


- [](02-resources.md) - 
- [](03-filesystem.md) - 
- [](../concepts/02-context-types.md) - 
- [](06-retrieval.md) - 
- [](05-sessions.md) - 
