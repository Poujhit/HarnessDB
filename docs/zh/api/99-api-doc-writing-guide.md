
 `docs/zh/api/`  API 


API 


 API 

````markdown

<>







< API >

****
- `openviking/<>/<>.py:<>.<>` - 
- `openviking/server/routers/<>.py` - HTTP 
- `openviking_cli/commands/<>.py` - CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| <> | <> | </> | <> | <> |
| ... | ... | ... | ... | ... |

**<>**




**HTTP API**

```
<HTTP > <>
```

```bash
<curl >
```

**Python SDK**

```python
<SDK >
```

**CLI**

```bash
<CLI >
```

****

```json
<JSON >
```


---




---



- [<>](<>) - <>
````



- 
- 





-  API 
- 
- 

****
- 
- HTTP  FastAPI 
- CLI  CLI 


- 
- 



- HTTP API +  + curl 
- Python SDK 
- CLI 
- 


````markdown
### add_resource()


URL 

****
1. //URL
2.  Parser 
3.  AGFS
4.  L0/L1 
5. 

****
- `openviking/core/client.py:OpenViking.add_resource()` - SDK 
- `openviking/resource/importer.py:ResourceImporter.import_resource()` - 
- `openviking/server/routers/resources.py` - HTTP 
- `openviking_cli/commands/resources.py` - CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| path | str |  | - |  URL |
| to | str |  | None |  Viking URI resources  |
| reason | str |  | "" |  |
| wait | bool |  | False |  |

****

- SDK/CLI  HTTP  `temp_upload` 
-  `to` 


**HTTP API**

```
POST /api/v1/resources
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
```

**Python SDK**

```python
import openviking as ov

client = ov.OpenViking(path="./data")
client.initialize()

result = client.add_resource(
    "./documents/guide.md",
    reason="User guide documentation"
)
print(f"Added: {result['root_uri']}")

client.wait_processed()
```

**CLI**

```bash
openviking add-resource ./documents/guide.md --reason "User guide documentation" --wait
```

****

```json
{
  "status": "ok",
  "result": {
    "status": "success",
    "root_uri": "viking://resources/documents/guide.md",
    "source_path": "./documents/guide.md",
    "errors": []
  },
  "time": 0.123
}
```

---
````


 API 

- [ ] 
- [ ] 
- [ ] 
- [ ] HTTP 
- [ ] 
