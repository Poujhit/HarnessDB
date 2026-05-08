
OpenViking  JSON `ov.conf` EmbeddingVLMRerank



```bash
openviking-server init
openviking-server doctor
```

`openviking-server init`  Embedding  VLM  `OpenAI``Volcengine``Kimi``GLM`  API  VLM VLM API Key Codex  VLM `OpenAI Codex` Codex 


 `~/.openviking/ov.conf`

```json
{
  "storage": {
    "workspace": "./data",
    "vectordb": {
      "name": "context",
      "backend": "local"
    },
    "agfs": {
      "backend": "local"
    }
  },
  "embedding": {
    "dense": {
      "api_base" : "<api-endpoint>",
      "api_key"  : "<your-api-key>",
      "provider" : "<provider-type>",
      "dimension": 1024,
      "model"    : "<model-name>"
    }
  },
  "vlm": {
    "api_base" : "<api-endpoint>",
    "api_key"  : "<your-api-key>",
    "provider" : "<provider-type>",
    "model"    : "<model-name>"
  }
}

```

 `provider`  `openai-codex` Codex OAuth  `vlm.api_key` 


<details>
<summary><b></b></summary>

```json
{
  "embedding": {
    "dense": {
      "api_base" : "https://ark.cn-beijing.volces.com/api/v3",
      "api_key"  : "your-volcengine-api-key",
      "provider" : "volcengine",
      "dimension": 1024,
      "model"    : "doubao-embedding-vision-251215",
      "input": "multimodal"
    }
  },
  "vlm": {
    "api_base" : "https://ark.cn-beijing.volces.com/api/v3",
    "api_key"  : "your-volcengine-api-key",
    "provider" : "volcengine",
    "model"    : "doubao-seed-2-0-pro-260215"
  }
}
```

</details>

<details>
<summary><b>OpenAI </b></summary>

```json
{
  "embedding": {
    "dense": {
      "api_base" : "https://api.openai.com/v1",
      "api_key"  : "your-openai-api-key",
      "provider" : "openai",
      "dimension": 1536,
      "model"    : "text-embedding-3-small"
    }
  },
  "vlm": {
    "api_base" : "https://api.openai.com/v1",
    "api_key"  : "your-openai-api-key",
    "provider" : "openai",
    "model"    : "gpt-5.4"
  }
}
```

</details>

<details>
<summary><b> Embedding + Codex VLM</b></summary>

 `openviking-server init`  Codex / `openviking-server doctor`

```json
{
  "embedding": {
    "dense": {
      "api_base" : "https://ark.cn-beijing.volces.com/api/v3",
      "api_key"  : "your-volcengine-api-key",
      "provider" : "volcengine",
      "dimension": 1024,
      "model"    : "doubao-embedding-vision-251215"
    }
  },
  "vlm": {
    "provider" : "openai-codex",
    "model"    : "gpt-5.4",
    "api_base" : "https://chatgpt.com/backend-api/codex"
  }
}
```

</details>

<details>
<summary><b> Embedding + Kimi Coding VLM</b></summary>

```json
{
  "embedding": {
    "dense": {
      "api_base" : "https://ark.cn-beijing.volces.com/api/v3",
      "api_key"  : "your-volcengine-api-key",
      "provider" : "volcengine",
      "dimension": 1024,
      "model"    : "doubao-embedding-vision-251215"
    }
  },
  "vlm": {
    "provider" : "kimi",
    "model"    : "kimi-code",
    "api_key"  : "your-kimi-subscription-api-key",
    "api_base" : "https://api.kimi.com/coding"
  }
}
```

`kimi`  Kimi Coding  Kimi Coding User-Agent

</details>

<details>
<summary><b> Embedding + GLM Coding Plan VLM</b></summary>

```json
{
  "embedding": {
    "dense": {
      "api_base" : "https://ark.cn-beijing.volces.com/api/v3",
      "api_key"  : "your-volcengine-api-key",
      "provider" : "volcengine",
      "dimension": 1024,
      "model"    : "doubao-embedding-vision-251215"
    }
  },
  "vlm": {
    "provider" : "glm",
    "model"    : "glm-4.6v",
    "api_key"  : "your-zai-api-key",
    "api_base" : "https://api.z.ai/api/coding/paas/v4"
  }
}
```

 OpenViking  `glm-4.6v`  `glm-5v-turbo` 

</details>


### embedding

 Embedding  densesparse  hybrid 

#### Dense Embedding

```json
{
  "embedding": {
    "max_concurrent": 10,
    "max_retries": 3,
    "text_source": "content_only",
    "max_input_tokens": 4096,
    "dense": {
      "provider": "volcengine",
      "api_key": "your-api-key",
      "model": "doubao-embedding-vision-251215",
      "dimension": 1024,
      "input": "multimodal",
      "batch_size": 32
    }
  }
}
```

****

|  |  |  |
|------|------|------|
| `max_concurrent` | int |  Embedding `embedding.max_concurrent``10` |
| `max_retries` | int | Embedding provider `embedding.max_retries``3``0`  |
| `text_source` | str | `content_only` `summary_first` `summary_only` `content_only` |
| `max_input_tokens` | int |  embedding  token `4096` |
| `provider` | str | `"volcengine"``"openai"``"vikingdb"``"jina"``"voyage"``"minimax"``"dashscope"`  `"gemini"` |
| `api_key` | str | API Key |
| `model` | str |  |
| `dimension` | int |  |
| `input` | str | `"text"`  `"multimodal"` |
| `batch_size` | int |  |

`embedding.max_retries`  `429``5xx``400``401``403``AccountOverdue`  `0.5s` `8s`


 embedding provider  `429``5xx`OpenViking  provider embedding  `reset_timeout`  HALF_OPEN `reset_timeout`  `max_reset_timeout`

```json
{
  "embedding": {
    "circuit_breaker": {
      "failure_threshold": 5,
      "reset_timeout": 60,
      "max_reset_timeout": 600
    }
  }
}
```

|  |  |  |
|------|------|------|
| `circuit_breaker.failure_threshold` | int | `5` |
| `circuit_breaker.reset_timeout` | float | `60` |
| `circuit_breaker.max_reset_timeout` | float | `600` |

****

|  |  |  |  |
|------|------|----------|------|
| `doubao-embedding-vision-251215` | 1024 | multimodal |  |
| `doubao-embedding-250615` | 1024 | text |  |

 `input: "multimodal"` OpenViking PNGJPG 

** provider:**
- `openai`: OpenAI Embedding API
- `volcengine`:  Embedding API
- `vikingdb`: VikingDB Embedding API
- `jina`: Jina AI Embedding API
- `voyage`: Voyage AI Embedding API
- `minimax`: MiniMax Embedding API
- `gemini`: Google Gemini Embedding API `google-genai>=1.0.0`
- `dashscope`: DashScopeEmbedding API

**minimax provider :**

```json
{
  "embedding": {
    "dense": {
      "provider": "minimax",
      "api_key": "your-minimax-api-key",
      "model": "embo-01",
      "dimension": 1536,
      "query_param": "query",
      "document_param": "db",
      "extra_headers": {
        "GroupId": "your-group-id"
      }
    }
  }
}
```

**vikingdb provider :**

```json
{
  "embedding": {
    "dense": {
      "provider": "vikingdb",
      "model": "bge_large_zh",
      "ak": "your-access-key",
      "sk": "your-secret-key",
      "region": "cn-beijing",
      "dimension": 1024
    }
  }
}
```

**jina provider :**

```json
{
  "embedding": {
    "dense": {
      "provider": "jina",
      "api_key": "jina_xxx",
      "model": "jina-embeddings-v5-text-small",
      "dimension": 1024
    }
  }
}
```

 Jina :
- `jina-embeddings-v5-text-small`: 677M , 1024 ,  32768 ()
- `jina-embeddings-v5-text-nano`: 239M , 768 ,  8192

** (GGUF/MLX):** Jina ,  [Hugging Face](https:

```json
{
  "embedding": {
    "dense": {
      "provider": "jina",
      "api_key": "local",
      "api_base": "http://localhost:8080/v1",
      "model": "jina-embeddings-v5-text-nano",
      "dimension": 768
    }
  }
}
```

 API Key: https://jina.ai

**gemini provider :**

> ****  `pip install "google-genai>=1.0.0"``pip install "openviking[gemini-async]"`

```json
{
  "embedding": {
    "dense": {
      "provider": "gemini",
      "api_key": "your-google-api-key",
      "model": "gemini-embedding-2-preview",
      "dimension": 3072
    }
  }
}
```

 Gemini :
- `gemini-embedding-2-preview`: 8192 token , 13072  (MRL)
- `gemini-embedding-001`: 2048 token , 13072  (MRL)
- `text-embedding-004`: 2048 token , 768 

: `768``1536`  `3072`: `3072`

 API Key: https://aistudio.google.com/apikey

**DashScopeprovider :**

```json
{
  "embedding": {
    "dense": {
      "provider": "dashscope",
      "api_key": "${DASHSCOPE_API_KEY}",
      "model": "text-embedding-v4",
      "dimension": 1024
    }
  }
}
```

** DashScope :**

|  |  |  |  |
|------|------|----------|------|
| `text-embedding-v3` | 1024 | text |  |
| `text-embedding-v4` | 1024 | text |  |
| `tongyi-embedding-vision-plus` | 1152 | multimodal |  `enable_fusion`  |
| `tongyi-embedding-vision-flash` | 768 | multimodal |  |
| `qwen3-vl-embedding` | 2560 | multimodal |  +  +  |
| `qwen2.5-vl-embedding` | 1024 | multimodal |  +  +  |

****+/:

|  |  |  |  |
|------|------|--------|------|
| `input_type` | str | `"multimodal"`  `"text"` | : `"multimodal"` |
| `enable_fusion` | bool | `false` |  `tongyi-embedding-vision-*`  |
| `res_level` | int | `2` | 1=2=3= |
| `max_video_frames` | int | `16` |  |

****  DashScope `cn``intl` `api_base` :

|  | `api_base` |  |
|------|-----------|------|
|  | `https:
|  | `https:

 URL 

 API Key: https://dashscope.console.aliyun.com/api-key

**** task type:

```json
{
  "embedding": {
    "dense": {
      "provider": "gemini",
      "api_key": "your-google-api-key",
      "model": "gemini-embedding-2-preview",
      "dimension": 3072,
      "query_param": "RETRIEVAL_QUERY",
      "document_param": "RETRIEVAL_DOCUMENT"
    }
  }
}
```

 task type: `RETRIEVAL_QUERY``RETRIEVAL_DOCUMENT``SEMANTIC_SIMILARITY``CLASSIFICATION``CLUSTERING``CODE_RETRIEVAL_QUERY``QUESTION_ANSWERING``FACT_VERIFICATION`

#### Sparse Embedding

> ****  Sparse embedding  `doubao-embedding-vision-251215` 

```json
{
  "embedding": {
    "sparse": {
      "provider": "volcengine",
      "api_key": "your-api-key",
      "model": "doubao-embedding-vision-251215"
    }
  }
}
```

#### Hybrid Embedding



****

```json
{
  "embedding": {
    "hybrid": {
      "provider": "volcengine",
      "api_key": "your-api-key",
      "model": "doubao-embedding-hybrid",
      "dimension": 1024
    }
  }
}
```

** dense + sparse**

```json
{
  "embedding": {
    "dense": {
      "provider": "volcengine",
      "api_key": "your-api-key",
      "model": "doubao-embedding-vision-251215",
      "dimension": 1024
    },
    "sparse": {
      "provider": "volcengine",
      "api_key": "your-api-key",
      "model": "doubao-embedding-vision-251215"
    }
  }
}
```

### vlm

L0/L1 

```json
{
  "vlm": {
    "provider": "volcengine",
    "api_key": "your-api-key",
    "model": "doubao-seed-2-0-pro-260215",
    "api_base": "https://ark.cn-beijing.volces.com/api/v3",
    "max_retries": 3
  }
}
```

****

|  |  |  |
|------|------|------|
| `api_key` | str | API Key |
| `model` | str |  |
| `api_base` | str | API  |
| `thinking` | bool | `false` |
| `max_concurrent` | int |  LLM `100` |
| `max_retries` | int | VLM provider `3``0`  |
| `timeout` | float |  VLM API  HTTP  OpenAI/LiteLLM  DashScope `> 0``60.0` |
| `extra_headers` | object |  HTTP provider `kimi`  |
| `stream` | bool | OpenAI  provider `false` |

`vlm.max_retries`  `429``5xx` `0.5s` `8s`

****

|  |  |
|------|------|
| `doubao-seed-2-0-pro-260215` |  |
| `doubao-pro-32k` |  |

VLM 

1. **L0**~100 token 
2. **L1**~2k token 

 VLML0/L1 

** provider**
- `volcengine` VLM API
- `openai`OpenAI  VLM API
- `openai-codex` ChatGPT/Codex OAuth  Codex VLM
- `kimi`Kimi Coding  provider 
- `glm`Z.AI GLM Coding Plan  OpenAI 

 `openai-codex` `openviking-server init`  `openviking-server doctor` 

** HTTP Headers**

 OpenAI  provider OpenRouter `extra_headers`  HTTP 

```json
{
  "vlm": {
    "provider": "openai",
    "api_key": "your-api-key",
    "model": "gpt-4o",
    "api_base": "https://openrouter.ai/api/v1",
    "extra_headers": {
      "HTTP-Referer": "https://your-site.com",
      "X-Title": "Your App Name"
    }
  }
}
```


- **OpenRouter**:  `HTTP-Referer`  `X-Title` 
- **Kimi Coding**:  user agent 
- ****: 
- **API **: 

****

 SSEServer-Sent Events OpenAI  provider `stream` 

```json
{
  "vlm": {
    "provider": "openai",
    "api_key": "your-api-key",
    "model": "gpt-4o",
    "api_base": "https://api.example.com/v1",
    "stream": true
  }
}
```

> ****: OpenAI SDK  `stream=true`  SSE  SSE  provider  `true`

### feishu

/Lark  URL [](../api/02-resources.md)

```json
{
  "feishu": {
    "app_id": "",
    "app_secret": "",
    "domain": "https://open.feishu.cn",
    "max_rows_per_sheet": 1000,
    "max_records_per_table": 1000
  }
}
```

|  |  |  |
|------|------|------|
| `app_id` | str |  ID `FEISHU_APP_ID`  |
| `app_secret` | str |  `FEISHU_APP_SECRET`  |
| `domain` | str |  API Lark  `https://open.larksuite.com` |
| `max_rows_per_sheet` | int |  sheet  `1000` |
| `max_records_per_table` | int |  `1000` |

****`pip install 'openviking[bot-feishu]'`

**Lark ** Lark URL`*.larksuite.com` `domain`  `https://open.larksuite.com`

### code

 `code_summary_mode` 

```json
{
  "code": {
    "code_summary_mode": "ast"
  }
}
```

```json
{
  "parsers": {
    "code": {
      "code_summary_mode": "ast"
    }
  }
}
```

 `code_summary_mode` 

|  |  |  |
|----|------|------|
| `"ast"` |  100  AST import LLM **** |  |
| `"llm"` |  LLM  | |
| `"ast_llm"` |  AST  LLM  | |

AST PythonJavaScript/TypeScriptRustGoJavaC/C++ fallback  LLM

 [](../concepts/06-extraction.md

### rerank

 Rerank  VikingDB ()Cohere  OpenAI 

** (VikingDB):**

```json
{
  "rerank": {
    "provider": "vikingdb",
    "ak": "your-access-key",
    "sk": "your-secret-key",
    "model_name": "doubao-seed-rerank",
    "model_version": "251028"
  }
}
```

**OpenAI  ( DashScope):**

```json
{
  "rerank": {
    "provider": "openai",
    "api_key": "your-api-key",
    "api_base": "https://dashscope.aliyuncs.com/compatible-api/v1/reranks",
    "model": "qwen3-vl-rerank",
    "threshold": 0.1
  }
}
```

****

|  |  |  |
|------|------|------|
| `provider` | str | `"vikingdb"``"cohere"`  `"openai"` |
| `ak` | str | VikingDB Access Key `vikingdb`  |
| `sk` | str | VikingDB Secret Key `vikingdb`  |
| `model_name` | str |  `vikingdb` `doubao-seed-rerank` |
| `api_key` | str | API Key `openai`  `cohere`  |
| `api_base` | str |  `openai`  |
| `model` | str |  `openai`  |
| `threshold` | float |  `0.0`  `1.0``0.1` |
| `extra_headers` | object |  HTTP OpenAI  provider  |

**:**
- `vikingdb`:  VikingDB Rerank API ( AK/SK)
- `cohere`: Cohere Rerank API
- `openai`: OpenAI  Rerank 

 Rerank

### retrieval



```json
{
  "retrieval": {
    "hotness_alpha": 0.0,
    "score_propagation_alpha": 0.5
  }
}
```

|  |  |  |  |
|------|------|------|--------|
| `hotness_alpha` | float | hotness `0.0`  hotness boost`1.0`  hotness`0.0`  `1.0` | `0.0` |
| `score_propagation_alpha` | float | `0.5`  50/50 `1.0` `0.0` `0.0`  `1.0` | `0.5` |

 `hotness_alpha`  `0.0` `0.0`

### storage

 RAGFSVectorDB


|  |  |  |  |
|------|------|------|--------|
| `workspace` | str |  | "./data" |
| `agfs` | object | RAGFSRust  AGFS | {} |
| `vectordb` | object |  | {} |


```json
{
  "storage": {
    "workspace": "./data",
    "agfs": {
      "backend": "local",
      "timeout": 10
    },
    "vectordb": {
      "backend": "local"
    }
  }
}
```

#### agfs (RAGFS)

|  |  |  |  |
|------|------|------|--------|
| `backend` | str | `"local"``"s3"`  `"memory"` | `"local"` |
| `timeout` | float |  | `10.0` |
| `queue_db_path` | str|  queuefs sqlite  `{storage.workspace}/_system/queue/queue.db` workspace  sqlite  | `null` |
| `s3` | object | S3 backend configuration (when backend is 's3') | - |


****

RAGFS  Rust binding  Rust 



|  |  |  |  |
|------|------|------|--------|
| `bucket` | str | S3  | null |
| `region` | str |  AWS  us-east-1, cn-beijing | null |
| `access_key` | str | S3  ID | null |
| `secret_key` | str |  ID  S3  | null |
| `endpoint` | str |  S3  MinIO  LocalStack  S3  URL`https:
| `prefix` | str |  | "" |
| `use_ssl` | bool |  S3 / SSLHTTPS `endpoint`  | true |
| `use_path_style` | bool | true  MinIO  S3  PathStylefalse  TOS  S3  VirtualHostStyle | true |
| `directory_marker_mode` | str |  marker  `none``empty``nonempty` | `"empty"` |
| `normalize_encoding_chars` | str |  S3 object key  `!HH`  | `"?#%+@"` |

`directory_marker_mode`  RAGFS  S3 

- `empty` RAGFS  0  marker
- `nonempty`  marker TOS  0  marker  S3 
- `none`  RAGFS  S3 prefix  marker 



-  MinIOSeaweedFS  PathStyle  `empty` 
-  TOS  0  marker  VirtualHostStyle  `nonempty`
-  prefix  `none`

`normalize_encoding_chars`  RAGFS  S3 

-  `"?
-  `!HH` `HH` 
-  `normalize_encoding_chars`  Unicode 
-  `""`  object key 

<details>
<summary><b>PathStyle S3</b></summary>
 PathStyle  S3   MinIOSeaweedFS.

```json
{
  "storage": {
    "agfs": {
      "backend": "s3",
      "s3": {
        "bucket": "my-bucket",
        "endpoint": "s3.amazonaws.com",
        "region": "us-east-1",
        "access_key": "your-ak",
        "secret_key": "your-sk",
        "normalize_encoding_chars": "?#%+@"
      }
    }
  }
}
```
</details>


<details>
<summary><b>VirtualHostStyle S3</b></summary>
 VirtualHostStyle  S3   TOS.

```json
{
  "storage": {
    "agfs": {
      "backend": "s3",
      "s3": {
        "bucket": "my-bucket",
        "endpoint": "s3.amazonaws.com",
        "region": "us-east-1",
        "access_key": "your-ak",
        "secret_key": "your-sk",
        "use_path_style": false,
        "directory_marker_mode": "nonempty",
        "normalize_encoding_chars": "?#%+@"
      }
    }
  }
}
```

</details>

#### vectordb



|  |  |  |  |
|------|------|------|--------|
| `backend` | str | VectorDB : 'local', 'http', 'volcengine'VikingDB 'vikingdb' | "local" |
| `name` | str | VectorDB  | "context" |
| `url` | str | 'http'  URL 'http://localhost:5000' | null |
| `project_name` | str |  project | "default" |
| `distance_metric` | str |  'cosine', 'l2', 'ip' | "cosine" |
| `dimension` | int |  | 0 |
| `sparse_weight` | float |  | 0.0 |
| `volcengine` | object | 'volcengine'  VikingDB  | - |
| `vikingdb` | object | 'vikingdb'  | - |


```
{
  "storage": {
    "vectordb": {
      "backend": "local"
    }
  }
}
```

<details>
<summary><b>volcengine vikingDB</b></summary>
 VikingDB

```json
{
  "storage": {
    "vectordb": {
      "name": "context",
      "backend": "volcengine",
      "project": "default",
      "volcengine": {
        "region": "cn-beijing",
        "ak": "your-access-key",
        "sk": "your-secret-key"
      }
  }
}
```
</details>




OpenViking 

|  |  |  |
|---------|------|---------|
| `ov.conf` | SDK  +  | `~/.openviking/ov.conf` |
| `ovcli.conf` | HTTP  CLI  | `~/.openviking/ovcli.conf` |

OpenViking 



```bash
export OPENVIKING_CONFIG_FILE=/path/to/ov.conf
export OPENVIKING_CLI_CONFIG_FILE=/path/to/ovcli.conf

openviking-server --config /path/to/ov.conf
```

### ov.conf

embeddingvlmrerankstorage `ov.conf`SDK 

 memory  `ov.conf`  `memory` 

```json
{
  "memory": {
    "agent_scope_mode": "user+agent"
  }
}
```

|  |  |  |
|------|------|--------|
| `agent_scope_mode` |  `ov.conf`  agent/user  account  namespace policy  | `"user+agent"` |

`agent_scope_mode`  account  namespace policy  `viking:

### ovcli.conf

HTTP `SyncHTTPClient` / `AsyncHTTPClient` CLI 

```json
{
  "url": "http://localhost:1933",
  "api_key": "your-secret-key",
  "account": "acme",
  "user": "alice",
  "agent_id": "my-agent",
  "upload": {
    "ignore_dirs": "node_modules,.cache,.nx",
    "include": "*.md,*.pdf",
    "exclude": "*.tmp,*.log"
  }
}
```

|  |  |  |
|------|------|--------|
| `url` |  |  |
| `api_key` | API Key root key  user key | `null` |
| `account` |  `X-OpenViking-Account`  | `null` |
| `user` |  `X-OpenViking-User`  | `null` |
| `agent_id` | Agent  agent space  | `null` |
| `upload.ignore_dirs` | `add-resource` CSV | `null` |
| `upload.include` | `add-resource` CSV | `null` |
| `upload.exclude` | `add-resource` CSV | `null` |

 `.gitignore` `!` `ignore_dirs/include/exclude` 

 CLI 

```bash
openviking --account acme --user alice --agent-id assistant-2 ls viking://
```

 `add-resource` `ovcli.conf` 

```bash
# ovcli.conf: upload.exclude="*.log"
openviking add-resource ./docs --exclude "*.tmp"
```

 [](./03-deployment.md)


 OpenViking  HTTP  `ov.conf`  `server` 

```json
{
  "server": {
    "host": "127.0.0.1",
    "port": 1933,
    "auth_mode": "api_key",
    "root_api_key": "your-secret-root-key",
    "cors_origins": ["*"]
  }
}
```

|  |  |  |  |
|------|------|------|--------|
| `host` | str |  | `127.0.0.1` |
| `port` | int |  | `1933` |
| `auth_mode` | str | `"api_key"`  `"trusted"` `"api_key"` | `"api_key"` |
| `root_api_key` | str | Root API Key `api_key`  `trusted`  | `null` |
| `cors_origins` | list | CORS  | `["*"]` |

`api_key`  API Key `trusted`  `X-OpenViking-Account` / `X-OpenViking-User` 

 `api_key`  `root_api_key`  Admin API  key `trusted`  user key `USER` `auth_mode = "api_key"`  `root_api_key` 

 [](./03-deployment.md) [](./04-authentication.md)


API 

```json
{
  "encryption": {
    "enabled": true,
    "provider": "local|vault|volcengine_kms"
  }
}
```

|  |  |  |  |
|------|------|------|--------|
| `enabled` | bool |  | `false` |
| `provider` | str | `"local"``"vault"`  `"volcengine_kms"` | - |
| `api_key_hashing.enabled` | bool |  API key  Argon2id  `enabled`  [](./08-encryption.md) | `false` |




```json
{
  "encryption": {
    "enabled": true,
    "provider": "local",
    "local": {
      "key_file": "~/.openviking/master.key"
    }
  }
}
```

|  |  |  |  |
|------|------|------|--------|
| `local.key_file` | str |  | `~/.openviking/master.key` |

### VaultHashiCorp Vault



```json
{
  "encryption": {
    "enabled": true,
    "provider": "vault",
    "vault": {
      "address": "https://vault.example.com:8200",
      "token": "vault-token-xxx",
      "mount_point": "transit",
      "key_name": "openviking-root"
    }
  }
}
```

|  |  |  |  |
|------|------|------|--------|
| `vault.address` | str | Vault  | - |
| `vault.token` | str | Vault  | - |
| `vault.mount_point` | str | Transit  | `"transit"` |
| `vault.key_name` | str |  | `"openviking-root"` |




```json
{
  "encryption": {
    "enabled": true,
    "provider": "volcengine_kms",
    "volcengine_kms": {
      "key_id": "kms-key-id-xxx",
      "region": "cn-beijing",
      "access_key": "AKLTxxxxxxxx",
      "secret_key": "Tmpxxxxxxxx"
    }
  }
}
```

|  |  |  |  |
|------|------|------|--------|
| `volcengine_kms.key_id` | str | KMS  ID | - |
| `volcengine_kms.region` | str |  | `"cn-beijing"` |
| `volcengine_kms.access_key` | str |  Access Key | - |
| `volcengine_kms.secret_key` | str |  Secret Key | - |

 [](../concepts/10-encryption.md) [](./08-encryption.md)


**** `LockAcquisitionError` `lock_timeout` 

```json
{
  "storage": {
    "transaction": {
      "lock_timeout": 5.0,
      "lock_expire": 300.0
    }
  }
}
```

|  |  |  |  |
|------|------|------|--------|
| `lock_timeout` | float | `0` = `> 0` =  `LockAcquisitionError` | `0.0` |
| `lock_expire` | float |  refresh  | `300.0` |

 [](../concepts/09-transaction.md)


```json
{
  "embedding": {
    "max_concurrent": 10,
    "max_retries": 3,
    "text_source": "content_only",
    "max_input_tokens": 4096,
    "dense": {
      "provider": "volcengine",
      "api_key": "string",
      "model": "string",
      "dimension": 1024,
      "input": "multimodal"
    }
  },
  "vlm": {
    "provider": "string",
    "api_key": "string",
    "model": "string",
    "api_base": "string",
    "thinking": false,
    "max_concurrent": 100,
    "max_retries": 3,
    "extra_headers": {},
    "stream": false
  },
  "rerank": {
    "provider": "volcengine|openai",
    "api_key": "string",
    "model": "string",
    "api_base": "string",
    "threshold": 0.1,
    "extra_headers": {}
  },
  "retrieval": {
    "hotness_alpha": 0.0,
    "score_propagation_alpha": 0.5
  },
  "encryption": {
    "enabled": false,
    "provider": "local|vault|volcengine_kms",
    "local": {
      "key_file": "~/.openviking/master.key"
    },
    "vault": {
      "address": "https://vault.example.com:8200",
      "token": "string",
      "mount_point": "transit",
      "key_name": "openviking-root"
    },
    "volcengine_kms": {
      "key_id": "string",
      "region": "cn-beijing",
      "access_key": "string",
      "secret_key": "string"
    }
  },
  "storage": {
    "workspace": "string",
    "agfs": {
      "backend": "local|s3|memory",
      "timeout": 10
    },
    "transaction": {
      "lock_timeout": 0.0,
      "lock_expire": 300.0
    },
    "vectordb": {
      "backend": "local|remote",
      "url": "string",
      "project": "string"
    }
  },
  "code": {
    "code_summary_mode": "ast"
  },
  "server": {
    "host": "string",
    "port": 1933,
    "root_api_key": "string",
    "cors_origins": ["string"]
  }
}
```


- `storage.vectordb.sparse_weight` dense + sparse/ hybrid  > 0  sparse 



```
Error: Invalid API key
```

 API Key 


```
Error: Vector dimension mismatch
```

 `dimension` 


```
Error: VLM request timeout
```

- 
- 
-  `vlm.max_retries`
- 
-  `vlm.max_concurrent`


```
Error: Rate limit exceeded
```


-  `embedding.max_concurrent` / `vlm.max_concurrent`
-  `429`  `max_retries` `0`


- [](./02-volcengine-purchase-guide.md) - API Key 
- [API ](../api/01-overview.md) - 
- [](./03-deployment.md) - Server 
- [](../concepts/03-context-layers.md) - L0/L1/L2
