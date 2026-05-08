
 OpenViking 


OpenViking 

|  |  |  |
|---------|------|---------|
| VLM |  | `doubao-seed-2-0-pro-260215` |
| Embedding |  | `doubao-embedding-vision-251215` |


- 
- 



 [](https://www.volcengine.com/)

1. "/"
2. /
3. 
4. 



 AI 


1. [](https://console.volcengine.com/)
2. ""
3. [](https://console.volcengine.com/ark/region:ark+cn-beijing/model)
4. ""


[API Key ](https://console.volcengine.com/ark/region:ark+cn-beijing/apiKey)

 API Key

1.  **"API Key "**
2.  **" API Key"**
3. API Key

<div align="center">
<img src="../../images/create_api_key.gif" width="80%">
</div>



[](https://console.volcengine.com/ark/region:ark+cn-beijing/model)

1.  **""**
2.  **""** 
3.  **Doubao-Seed-1.8** 
4. ""
5. 

<div align="center">
<img src="../../images/activate_vlm_model.gif" width="80%">
</div>

 ID`doubao-seed-2-0-pro-260215`


[](https://console.volcengine.com/ark/region:ark+cn-beijing/model)

1.  **""** 
2.  **""** 
3.  **Doubao-Embedding-Vision** 
4. ""
5. 

<div align="center">
<img src="../../images/activate_emb_model.gif" width="80%">
</div>

 ID`doubao-embedding-vision-251215`



 `~/.openviking/ov.conf` 

```json
{
  "vlm": {
    "provider": "<provider-type>",
    "api_key": "<your-api-key>",
    "model": "<model-id>",
    "api_base": "<api-endpoint>",
    "temperature": <temperature-value>,
    "max_retries": <retry-count>
  },
  "embedding": {
    "dense": {
      "provider": "<provider-type>",
      "api_key": "<your-api-key>",
      "model": "<model-id>",
      "api_base": "<api-endpoint>",
      "dimension": <vector-dimension>,
      "input": "<input-type>"
    }
  }
}
```



|  |  |  |  |
|------|------|------|------|
| `provider` | string |  |  `"volcengine"` |
| `api_key` | string |  |  API Key |
| `model` | string |  |  ID `doubao-seed-2-0-pro-260215` |
| `api_base` | string |  | API - |
| `temperature` | float |  |  0-1 0.1 |
| `max_retries` | int |  |  3 |


|  |  |  |  |
|------|------|------|------|
| `provider` | string |  |  `"volcengine"` |
| `api_key` | string |  |  API Key |
| `model` | string |  |  ID `doubao-embedding-vision-251215` |
| `api_base` | string |  | API - |
| `dimension` | int |  |  1024  768 |
| `input` | string |  | `"multimodal"` `"text"``"multimodal"` |


 `~/.openviking/ov.conf`

```json
{
  "vlm": {
    "provider": "volcengine",
    "api_key": "sk-1234567890abcdef1234567890abcdef",
    "model": "doubao-seed-2-0-pro-260215",
    "api_base": "https://ark.cn-beijing.volces.com/api/v3",
    "temperature": 0.1,
    "max_retries": 3
  },
  "embedding": {
    "dense": {
      "provider": "volcengine",
      "api_key": "sk-1234567890abcdef1234567890abcdef",
      "model": "doubao-embedding-vision-251215",
      "api_base": "https://ark.cn-beijing.volces.com/api/v3",
      "dimension": 1024,
      "input": "multimodal"
    }
  }
}
```

>  **** `api_key`  3  API Key



```python
import openviking as ov
import asyncio

async def test():
    client = ov.AsyncOpenViking(path="./test_data")
    await client.initialize()

    result = await client.add_resource(
        "https://example.com",
        reason=""
    )
    print(f" : {result['root_uri']}")

    await client.close()

asyncio.run(test())
```




1.  **""** 
2.  **Token **
3.  **""** 



|  |  |
|---------|---------|
| VLM | / Token  |
| Embedding |  |




-  Token
-  OpenViking 
- [](https://www.volcengine.com/docs/82379/1399514)




```
Error: Invalid API Key
```

****
1.  API Key  `sk-` 
2.  API Key 
3.  API Key


```
Error: Model not activated
```

****
1. 
2. ""
3. 


```
Error: Connection timeout
```

****
1. 
2.  `api_base` 
3. 
4. 


- [](https://www.volcengine.com/docs)
- [ API ](https://www.volcengine.com/docs/82379)
- [OpenViking GitHub Issues](https://github.com/volcengine/OpenViking/issues)


- [](./01-configuration.md) - 
- [](../getting-started/02-quickstart.md) -  OpenViking



|  | API Base |
|------|----------|
|  | `https://ark.cn-beijing.volces.com/api/v3` |
|  | `https://ark.cn-shanghai.volces.com/api/v3` |


|  |  |  |
|---------|---------|---------|
| Doubao-Seed-1.8 | `doubao-seed-2-0-pro-260215` | 2025-12-28 |
| Doubao-Embedding-Vision | `doubao-embedding-vision-251215` | 2025-06-15 |

> 
