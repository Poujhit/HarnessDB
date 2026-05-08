
Date: 2026-04-11
Status: 


 OpenViking  dense embedding 

-  `embedding` OpenViking  embedding backend
-  `bge-small-zh-v1.5-f16`
-  `llama-cpp-python`  GGUF 
-  optional extra 

 embedding




-  `embedding.backend = "local"` backend
-  embedding  embedding 
-  `llama-cpp-python`  dense embedder
-  `bge-small-zh-v1.5-f16`
- 
- query/document 
- collection  rebuild 
- 
-  benchmark 



-  sparse embedding
-  hybrid embedding
-  provider
- 
-  provider


OpenViking 

1.  embeddingOpenViking  embedding backend
2. `llama-cpp-python`  `openviking[local-embed]`  optional extra 
3. `bge-small-zh-v1.5-f16`
4.  embedding

 QMD QMD  Node CLI  `node-llama-cpp`  OpenViking  Python SDK 




- QMD  embedding
- OpenClaw / ArkClaw  GGUF  memory search 
- OpenViking  embedding 
-  Python  QMD  npm/Node 





 `embedding`

- OpenViking  local dense embedding 
- backend  `local`
- model  `bge-small-zh-v1.5-f16`
- dimension 

 embedding 


 `embedding`

-  `backend: "local"`
-  backend `openai``volcengine``vikingdb`
-  `model_path`
-  `cache_dir`






```bash
pip install openviking
```

 embedding

```bash
pip install "openviking[local-embed]"
```

 local extra

-  embedding
-  `llama-cpp-python`
-  embedding 
-  provider


 `EmbeddingModelConfig`  `local`  backend

 dense backend 

- `backend`: `"local"`
- `model`:  `bge-small-zh-v1.5-f16`
- `model_path`:  GGUF 
- `cache_dir`:  `~/.cache/openviking/models/`
- `dimension`: 
- `batch_size`:  embedding



```json
{
  "embedding": {
    "dense": {
      "backend": "local",
      "model": "bge-small-zh-v1.5-f16",
      "cache_dir": "~/.cache/openviking/models"
    }
  }
}
```



```json
{
  "embedding": {
    "dense": {
      "backend": "local",
      "model": "bge-small-zh-v1.5-f16",
      "model_path": "/data/models/bge-small-zh-v1.5-f16.gguf"
    }
  }
}
```



 dense embedder 

- `openviking/models/embedder/local_embedders.py`
- `LocalDenseEmbedder`



-  `llama-cpp-python` 
-  GGUF 
- 
-  llama embedding context
-  query/document  embedding 
- 
-  `close()` 




- `EmbeddingModelConfig.validate_config()`  `backend == "local"`
- `EmbeddingConfig._create_embedder()`  `("local", "dense")`
-  embedding  local dense




- 
- GGUF  URL  HuggingFace 
- 
-  prompt 
- 



- `bge-small-zh-v1.5-f16`




BGE/E5 

- query
- document

OpenViking  `embed(text)`



- `embed_query(text: str) -> EmbedResult`
- `embed_document(text: str) -> EmbedResult`

`embed(text)`  `embed_query()` `embed_document()`

query/document  embedder 



1.  `model_path`
2.  `model`
3.  `cache_dir`
4.  GGUF  `llama-cpp-python`




- `~/.cache/openviking/models/`



- 
-  GGUF 
- 




- 
- 
- 



- 
- 
- 


OpenViking  client  embedder



-  local extra
- `llama-cpp-python` import 
- 
- GGUF 
-  collection 




- /
-  provider 



-  URL



-  GGUF 



-  embedding  rebuild



-  `openai``volcengine`  `vikingdb`






- `embedding_backend`
- `embedding_model`
- `embedding_dimension`
- `embedding_model_identity`

 `embedding_model_identity` 

- 
- 
- 




- backend
- model
- dimension
- model identity



-  rebuild
-  rebuild 

 rebuild





- 
-  `embed()`



-  `embed_document()`
-  embedder  document 
-  collection 




- retriever  `embed()`



- retriever  `embed_query()`
-  embedder  query 
-  document 






-  `LocalDenseEmbedder`  `embed_batch()`
- 



-  embedding 

 CPU  benchmark


1.  `local` backend  factory 
2.  embedding  local dense 
3.  `llama-cpp-python`  `LocalDenseEmbedder`
4.  `bge-small-zh-v1.5-f16`
5. 
6.  `embed_query()` / `embed_document()` 
7.  collection embedding 
8.  rebuild-required 
9.  `embed_batch()`  benchmark 
10. 



-  `embedding`  local dense 
- 
- `model_path` 
- `cache_dir` 


-  `llama-cpp-python` 
-  local backend 
-  GGUF 
- 


- `embed_query()`  `embed_document()` 
- 
- `embed_batch()` 


- 
-  model identity 
-  dimension 


-  query 
- query/document 
-  provider 


- `pip install openviking` 
- `pip install "openviking[local-embed]"`  import 
-  extra  import failure




- 
- 
-  embedding 
-  embedding 
- 

 benchmark  embedding




```bash
pip install "openviking[local-embed]"
```

 embedding

-  `embedding.dense.backend`
-  provider 


- 
-  wheel 
- GGUF 
-  local extra
- 
- 


-  dense embedder 
- local backend  factory 
- 
- 
- collection 
- rebuild-required 
-  benchmark 
- 
