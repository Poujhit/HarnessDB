
/



OpenViking 


|  |  |  |
|------|--------|------|
| PDF | `.pdf` |  MinerU API  |
| Markdown | `.md`, `.markdown`, `.mdown`, `.mkd` |  |
| HTML | `.html`, `.htm` | / Markdown |
| Word | `.docx` |  Markdown |
|  | `.txt`, `.text` |  |
| EPUB | `.epub` |  ebooklib  |


|  |  |  |
|------|--------|------|
| Excel | `.xlsx`, `.xls`, `.xlsm` |  Excel Markdown  |
| PowerPoint | `.pptx` |  |


|  |  |  |
|------|--------|------|
|  | `*.py`, `*.js`, ... | Python, JavaScript, Go, Rust, Java  |
| Git  | `git:
| Git  | `https:
| Git  raw  | `https:


|  |  |  |
|------|--------|------|
|  | `*.jpg`, `*.jpeg`, `*.png`, `*.gif` ... |  VLM  |
|  | `*.mp4`, `*.avi`, `*.mov` ... |  VLM  |
|  | `*.mp3`, `*.wav`, `*.m4a` ... |  |


|  |  |
|------|------|
| /Lark | URL  docx, wiki, sheets, bitable FEISHU_APP_ID  FEISHU_APP_SECRET |




```
        
                                       
URL/  Parser  TreeBuilder  AGFS    Summarizer/Vector
```

-  `UnifiedResourceProcessor` 
- PDF/Markdown/WordExcel/PPT
-  VikingFS 
-  VLM

- `TreeBuilder.finalize_from_temp()` 
-  URI 
- 

-  URI 
-  AGFS 
- 
- 
- 

- ****`Summarizer`  L0 L1
- ****
-  `SemanticQueue`  `wait=True` 


** (Watch Task)** 

-  `add_resource`  `watch_interval > 0` 
-  `to`  URI
- `WatchManager` 
- ROOT/ADMIN/USER 

- `WatchScheduler`  60 
- 
-  `add_resource` 
- 

- ****`watch_interval > 0` 
- **** URI 
- **** URI  `watch_interval <= 0` 
- **** ID  URI 


### add_resource

/URL 




****
1. URL 
2.  Parser 
3.  AGFS
4.  `--watch-interval`
5.  `--wait=true`

****
- `openviking/client/local.py:LocalClient.add_resource` - SDK 
- `openviking_cli/client/http.py:AsyncHTTPClient.add_resource` - SDK HTTP
- `openviking/server/routers/resources.py:add_resource` - HTTP 
- `openviking/service/resource_service.py` - 
- `crates/ov_cli/src/handlers.rs:handle_add_resource` - CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| path | string |  | - |  URLHTTP/HTTPS/Git `temp_file_id`  |
| temp_file_id | string |  | - |  ID `path`  |
| to | string |  | - |  Viking URI `parent`  `parent_auto_create`  |
| parent | string |  | - |  Viking URI `to`  `parent_auto_create`  |
| create_parent | bool |  | False |  |
| reason | string |  | "" |  |
| instruction | string |  | "" |  |
| wait | bool |  | False |  |
| timeout | float |  | None |  `wait=true`  |
| strict | bool |  | False |  |
| ignore_dirs | string |  | None |  |
| include | string |  | None | glob |
| exclude | string |  | None | glob |
| directly_upload_media | bool |  | True |  |
| preserve_structure | bool |  | None |  |
| watch_interval | float |  | 0 | >0 0  `to`  |
| telemetry | TelemetryRequest |  | False |  |

****
- `to``parent`  `parent_auto_create`  `to` 
- `path`  `temp_file_id`  [temp_upload](
- `watch_interval`  `to` 
-  `.gitignore` Git `ignore_dirs``include``exclude` 


**HTTP API**

```
POST /api/v1/resources
Content-Type: application/json
```

```bash
curl -X POST http://localhost:1933/api/v1/resources \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{
    "path": "https://example.com/guide.md",
    "reason": "User guide documentation",
    "wait": true
  }'

TEMP_FILE_ID=$(
  curl -s -X POST http://localhost:1933/api/v1/resources/temp_upload \
    -H "X-API-Key: your-key" \
    -F "file=@./documents/guide.md" \
  | jq -r '.result.temp_file_id'
)

curl -X POST http://localhost:1933/api/v1/resources \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d "{
    \"temp_file_id\": \"$TEMP_FILE_ID\",
    \"to\": \"viking://resources/guide.md\",
    \"reason\": \"User guide\"
  }"
```

**Python SDK**

```python
import openviking as ov

client = ov.OpenViking(path="./data")
client.initialize()

client = ov.SyncHTTPClient(url="http://localhost:1933", api_key="your-key")
client.initialize()

result = client.add_resource(
    "./documents/guide.md",
    reason="User guide documentation"
)
print(f"Added: {result['root_uri']}")

result = client.add_resource(
    "https://example.com/api-docs.md",
    to="viking://resources/external/api-docs.md",
    reason="External API docs"
)

client.wait_processed()

client.add_resource(
    "./documents/guide.md",
    to="viking://resources/guide.md",
    watch_interval=60
)
```

**CLI**

```bash
ov add-resource ./documents/guide.md --reason "User guide"

ov add-resource https://example.com/guide.md --to viking://resources/guide.md

ov add-resource ./documents/guide.md --wait

ov add-resource https://github.com/example/repo.git --to viking://resources/my_repo --watch-interval 60

ov add-resource https://github.com/example/repo.git --to viking://resources/my_repo --watch-interval 0

ov add-resource ./documents/guide.md --parent viking://resources/docs

ov add-resource ./documents/guide.md -p viking://resources/docs/2026/05/07
ov add-resource ./documents/guide.md --parent-auto-create viking://resources/docs/2026/05/07

ov add-resource ./documents/guide.md -p viking://resources/docs/{calendar:today}
```


**HTTP API  (JSON)**

```json
{
  "status": "ok",
  "result": {
    "status": "success",
    "root_uri": "viking://resources/guide.md",
    "temp_uri": "viking://temp/username/04291108_b62dc7/guide.md",
    "source_path": "./documents/guide.md",
    "meta": {},
    "errors": [],
    "queue_status": {
      "pending": 5,
      "processing": 2,
      "completed": 10
    }
  },
  "telemetry": {
    "operation_id": "550e8400-e29b-41d4-a716-446655440000"
  }
}
```

**CLI  ()**

```
Note: Resource is being processed in the background.
Use 'ov wait' to wait for completion, or 'ov observer queue' to check status.
status       success
errors       []
source_path  /Users/bytedance/workspace/github.com/OpenViking/docs/en/api/01-overview.md
meta         {}
root_uri     viking://resources/01-overview
temp_uri     viking://temp/shengmaojia/04291108_b62dc7/01-overview
```

**CLI  (JSON  -o json)**

```json
{
  "status": "success",
  "root_uri": "viking://resources/01-overview",
  "temp_uri": "viking://temp/shengmaojia/04291108_b62dc7/01-overview",
  "source_path": "/Users/bytedance/workspace/github.com/OpenViking/docs/en/api/01-overview.md",
  "meta": {},
  "errors": []
}
```

****

|  |  |  |
|------|------|------|
| `status` | string | "success" "error"  |
| `root_uri` | string |  OpenViking  URI |
| `temp_uri` | string |  URI |
| `source_path` | string |  URL |
| `meta` | object |  |
| `errors` | array |  |
| `warnings` | array |  `strict=False`  |
| `queue_status` | object |  `wait=true`  `pending``processing``completed`  |

---

### add_skill






****
1. 
2. 
3. 
4.  `wait=true`

****
- `openviking/client/local.py:LocalClient.add_skill` - SDK 
- `openviking_cli/client/http.py:AsyncHTTPClient.add_skill` - SDK HTTP
- `openviking/server/routers/resources.py:add_skill` - HTTP 
- `openviking/service/resource_service.py` - 
- `crates/ov_cli/src/handlers.rs:handle_add_skill` - CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| data | Any |  | - |  `temp_file_id`  |
| temp_file_id | string |  | - |  ID [temp_upload](
| wait | bool |  | False |  |
| timeout | float |  | None |  `wait=true`  |
| telemetry | TelemetryRequest |  | False |  |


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
      "name": "my-skill",
      "description": "My custom skill",
      "steps": []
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

result = client.add_skill("./skills/my-skill.json")

client.wait_processed()
```

**CLI**

```bash
ov add-skill ./skills/my-skill.json

ov add-skill ./skills/my-skill.json --wait
```


**HTTP API  (JSON)**

```json
{
  "status": "ok",
  "result": {
    "status": "success",
    "root_uri": "viking://agent/skills/my-skill",
    "uri": "viking://agent/skills/my-skill",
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
  }
}
```

**CLI  ()**

```
Note: Skill is being processed in the background.
Use 'ov wait' to wait for completion, or 'ov observer queue' to check status.
status          success
root_uri        viking://agent/skills/my-skill
uri             viking://agent/skills/my-skill
name            my-skill
auxiliary_files 2
```

**CLI  (JSON  -o json)**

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
| `status` | string | "success" "error"  |
| `root_uri` | string |  OpenViking  URI `uri` |
| `uri` | string |  OpenViking  URI `root_uri` |
| `name` | string |  |
| `auxiliary_files` | number |  |
| `queue_status` | object |  `wait=true`  `pending``processing``completed`  |

---

### temp_upload

 [add_resource](


 `temp_file_id`  API  SDK  CLI 

****
1. 
2.  `upload_mode` 
3. 
4.  ID

****
- `openviking/server/routers/resources.py:temp_upload` - HTTP 
- `openviking/service/resource_service.py` - 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| file | UploadFile |  | - | multipart/form-data |
| telemetry | bool |  | False |  |
| upload_mode | string |  | `"local"` | `local` `shared`  |



-  `local`
-  `upload_mode=shared`
- `shared`  `temp_file_id`  `shared_<upload_id>`
- shared  `viking:


**HTTP API**

```
POST /api/v1/resources/temp_upload
Content-Type: multipart/form-data
```

```bash
curl -X POST http://localhost:1933/api/v1/resources/temp_upload \
  -H "X-API-Key: your-key" \
  -F "file=@./documents/guide.md"
```

 / shared 

```bash
curl -X POST http://localhost:1933/api/v1/resources/temp_upload \
  -H "X-API-Key: your-key" \
  -F "file=@./documents/guide.md" \
  -F "upload_mode=shared"
```

**Python SDK**

Python SDK  `add_resource``add_skill`  Python HTTP client  shared  `ovcli.conf`  `upload.mode = "shared"`

**CLI**

CLI 

****

```json
{
  "status": "ok",
  "result": {
    "temp_file_id": "upload_abc123def456.md"
  },
  "telemetry": {
    "operation_id": "550e8400-e29b-41d4-a716-446655440000"
  }
}
```

shared 

```json
{
  "status": "ok",
  "result": {
    "temp_file_id": "shared_7f3c1b8d4f2e4b1bb0f6e8b2d9a4c123"
  }
}
```

---


- [](03-filesystem.md) - 
- [](04-skills.md) -  API
- [](06-retrieval.md) - 
- [ovpack ](../guides/09-ovpack.md) - ovpack 
