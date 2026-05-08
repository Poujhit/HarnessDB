


OpenViking  AI Agent  AI Agent 

- ****
- **** RAG 
- ****
- **** Agent 

OpenViking 


|  |  | OpenViking |
|------|---------------|------------|
| **** |  | AGFS |
| **** |  |  +  + Rerank |
| **** |  | L0 /L1 /L2  |
| **** |  |  6  |
| **** |  |  |
| **** |  | Resource + Memory + Skill  |


L0/L1/L2  OpenViking ""

|  |  | Token  |  |
|------|------|-----------|------|
| **L0** |  | ~100 tokens |  |
| **L1** |  | ~2000 tokens | Rerank  |
| **L2** |  |  |  |

 Agent  Token 


Viking URI  OpenViking  `viking:

```
viking://
 resources/
    my_project/
 user/
    memories/
 agent/
     skills/
     memories/
```



- **Python **3.10 
- ****Rust/Cargo, GCC 9+  Clang 11+
- ****Embedding  Doubao
- ****
  - VLM
  - Rerank 


- **`binding-client`** CGO  Python  AGFS  AGFS 
- **`http-client`** HTTP  `agfs-server`  Go 

 Go  Wheel  `binding-client`


 AGFS 
1. **** `pip install -e .
2. ** HTTP ** `ov.conf`  `storage.agfs.mode = "http-client"` `agfs-server`


```bash
pip install openviking --upgrade --force-reinstall
```


 `~/.openviking/ov.conf` 

```json
{
  "embedding": {
    "dense": {
      "provider": "volcengine",
      "api_key": "your-api-key",
      "model": "doubao-embedding-vision-251215",
      "dimension": 1024,
      "input": "multimodal"
    }
  },
  "vlm": {
    "provider": "volcengine",
    "api_key": "your-api-key",
    "model": "doubao-seed-2-0-pro-260215",
    "api_base": "https://ark.cn-beijing.volces.com/api/v3"
  },
  "rerank": {
    "provider": "volcengine",
    "api_key": "your-api-key",
    "model": "doubao-rerank-250615"
  },
  "storage": {
    "workspace": "./data",
    "agfs": { "backend": "local" },
    "vectordb": { "backend": "local" }
  }
}
```

 `~/.openviking/ov.conf`  `OPENVIKING_CONFIG_FILE`  `--config`  [](../guides/01-configuration.md)


| Provider |  |
|------|------|
| `volcengine` |  Embedding API |
| `openai` | OpenAI Embedding API |
| `vikingdb` | VikingDB Embedding API |
| `jina` | Jina AI Embedding API |
| `ollama` | Ollama OpenAI  API Key |

 DenseSparse  Hybrid  Embedding 



```python
import openviking as ov

client = ov.AsyncOpenViking(path="./my_data")
await client.initialize()

client = ov.AsyncHTTPClient(url="http://localhost:1933", api_key="your-key")
await client.initialize()
```

SDK  `url``api_key``path` embeddingvlm  `ov.conf` 


|  |  |
|------|----------|
| **** | `.txt``.md``.json``.yaml` |
| **** | `.py``.js``.ts``.go``.java``.cpp`  |
| **** | `.pdf``.docx` |
| **** | `.png``.jpg``.jpeg``.gif``.webp` |
| **** | `.mp4``.mov``.avi` |
| **** | `.mp3``.wav``.m4a` |


```python
await client.add_resource(
    "./document.pdf",
    reason="",
    target="viking://resources/docs/"
)

await client.add_resource(
    "https://example.com/api-docs",
    reason="API "
)

await client.wait_processed()
```


|  | `find()` | `search()` |
|------|----------|------------|
| **** |  |  |
| **** |  |  LLM  0-5  |
| **** |  |  |
| **** |  |  |

```python
results = await client.find(
    "OAuth ",
    target_uri="viking://resources/"
)

results = await client.search(
    "",
    session_info=session
)
```

****
-    `find()`
-    `search()`


 OpenViking 

```python
session = client.session()

await session.add_message("user", [{"type": "text", "text": ""}])
await session.add_message("assistant", [{"type": "text", "text": "..."}])

await session.used(["viking://resources/code/main.py"])

await session.commit()
```


OpenViking  6 

|  |  |  |
|------|------|------|
| **profile** | user |  |
| **preferences** | user |  |
| **entities** | user |  |
| **events** | user |  |
| **cases** | agent | Agent  |
| **patterns** | agent | Agent  |


```python
items = await client.ls("viking://resources/")

content = await client.read("viking://resources/doc.md")

abstract = await client.abstract("viking://resources")

overview = await client.overview("viking://resources")
```



1. ** Rerank ** Rerank 
2. ** `reason`**
3. **** `target` 
4. ****`search()` 
5. ** Embedding ** `multimodal` 


OpenViking 

```
 = 0.5  Embedding  + 0.5  
```

""


 OpenViking 

1. ****
2. ****
3. ****
4. ****
5. ****





****

1. ****
   ```python
   await client.add_resource("./doc.pdf")
   await client.wait_processed()
   ```

2. **Embedding **
   -  `~/.openviking/ov.conf`  `api_key` 
   -  endpoint 

3. ****
   - 
   - 

4. ****
   ```python
   import logging
   logging.basicConfig(level=logging.DEBUG)
   ```


****

1. ****
   ```python
   items = await client.ls("viking://resources/")
   ```

2. ** `target_uri` **
   - 
   - 

3. ****
   - 
   -  `find()`  `search()` 

4. ** L0 **
   ```python
   abstract = await client.abstract("viking://resources/your-doc")
   print(abstract)
   ```


****

1. ** `commit()`**
   ```python
   await session.commit()
   ```

2. ** VLM **
   -  VLM 
   -  `vlm` 

3. ****
   - 
   - 

4. ****
   ```python
   memories = await client.find("", target_uri="viking://user/memories/")
   ```


****

1. ****
2. ** `batch_size`**Embedding 
3. **** `local` 
4. **** `AsyncOpenViking` / `AsyncHTTPClient` 



|  |  |  |
|------|----------|------|
| **** |  |  AGFS  |
| **** |  |  |

```python
client = ov.AsyncOpenViking(path="./data")

client = ov.AsyncHTTPClient(url="http://localhost:1933", api_key="your-key")
```


OpenViking  AGPLv3  README.md 


- [](../getting-started/01-introduction.md) -  OpenViking 
- [](../getting-started/02-quickstart.md) - 5 
- [](../concepts/01-architecture.md) - 
- [](../concepts/07-retrieval.md) - 
- [](../guides/01-configuration.md) - 
