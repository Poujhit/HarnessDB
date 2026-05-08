
 OpenViking Python SDK 
`viking:


 SDK  MCP 
 MCP 


-  SDK 
-  HTTP 
-  URL 
-  `ls``tree``read`  `viking:
-  `find``abstract``overview``grep` 
-  session 


 OpenViking 

|  |  |  |
|------|----------|----------|
|  SDK |  |  |
| HTTP  + SDK/CLI |  Agent |  |
| MCP | Claude CodeCursorClaude DesktopOpenClaw  MCP  |  |

 demo HTTP   
 Claude CodeCursor  [MCP ](../../docs/zh/guides/06-mcp-integration.md)


1. Python 3.10+
2.  OpenViking

```bash
pip install openviking --upgrade --force-reinstall
```

3.  `~/.openviking/ov.conf`



```bash
git clone https://github.com/volcengine/OpenViking.git
cd OpenViking/examples/basic-usage
python basic_usage.py
```



```python
import openviking as ov

client = ov.OpenViking(path="./data")
client.initialize()
```



```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933")
client.initialize()
```

 [](../../docs/zh/getting-started/03-quickstart-server.md)


`basic_usage.py` 

1. 
2.  URL 
3.  `viking:
4. 
5.  `abstract``overview``read`  L0/L1/L2 
6.  `find` 
7.  `grep` 
8.  session 





```python
import openviking as ov

client = ov.OpenViking(path="./data")
client.initialize()
```

 OpenViking  HTTP 

```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933")
client.initialize()
```

 `user_key`

```python
client = ov.SyncHTTPClient(
    url="http://localhost:1933",
    api_key="<user-key>",
    agent_id="my-agent",
)
```

`root_key`  `add_resource``find``ls`  API
 `account`  `user`
[](../../docs/zh/guides/04-authentication.md) 
[](../../docs/zh/getting-started/03-quickstart-server.md)


 URL

```python
result = client.add_resource(
    path="https://example.com/docs",
    wait=False,
)

result = client.add_resource(path="/path/to/manual.pdf")

result = client.add_resource(
    path="/path/to/repo",
    instruction=" Python Web ",
)
```

 demo  `wait=True`  
 `wait_processed()`


OpenViking 

```python
files = client.ls("viking://resources/")
tree = client.tree("viking://resources/my-project", level_limit=3)
content = client.read("viking://resources/my-project/README.md")
```

 URI 

- `viking://resources/`
- `viking://user/memories/`
- `viking://agent/memories/`
- `viking://agent/skills/`


`find` `search` 

```python
results = client.find(
    query="",
    target_uri="viking://resources/my-project",
    limit=5,
)

results = client.search(
    query="",
    target_uri="viking://resources/",
    limit=10,
)
```



```python
uri = "viking://resources/my-project/docs/api.md"

abstract = client.abstract(uri)
overview = client.overview(uri)
content = client.read(uri)
```

 `grep`

```python
result = client.grep("viking://resources/my-project", "Agent", case_insensitive=True)
matches = result.get("matches", [])
```


 session 

```python
session_info = client.create_session()
session_id = session_info["session_id"]

client.add_message(session_id, "user", " TypeScript  JavaScript")
client.add_message(session_id, "assistant", " TypeScript")
```

 session

```python
client.commit_session(session_id)
```



```python
memories = client.find(
    query="",
    target_uri="viking://user/memories/",
)
```


 `~/.openviking/ov.conf`EmbeddingVLM 

```json
{
  "server": { "host": "127.0.0.1", "port": 1933 },
  "storage": {
    "workspace": "~/.openviking/data"
  },
  "embedding": {
    "dense": {
      "provider": "openai",
      "api_key": "your-api-key",
      "model": "text-embedding-3-large",
      "dimension": 3072
    }
  },
  "vlm": {
    "provider": "openai",
    "api_key": "your-api-key",
    "model": "gpt-4o"
  }
}
```

Azure OpenAI  [README](../../README_CN.md)  [](../../docs/zh/guides/01-configuration.md) 


- [](../../docs/zh/guides/01-configuration.md)
- [](../../docs/zh/getting-started/03-quickstart-server.md) `openviking-server`
- [MCP ](../../docs/zh/guides/06-mcp-integration.md) Claude CodeCursorClaude DesktopOpenClaw  MCP 
- [Claude Code ](../claude-code-memory-plugin/README.md) Claude Code  OpenViking 
- [OpenCode ](../opencode-memory-plugin/README_CN.md) OpenCode  OpenViking 
- [OpenClaw ](../openclaw-plugin/README_CN.md) OpenClaw 


|  |  |
|------|----------|
| `ImportError`  |  `openviking` |
| HTTP  `Connection refused` |  `openviking-server` `http://localhost:1933/health` |
|  |  `user_key``root_key`  |
|  |  `wait_processed()` `wait=True` |
|  |  HTTP  |


Apache License 2.0
