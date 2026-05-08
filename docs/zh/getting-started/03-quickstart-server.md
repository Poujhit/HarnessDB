
 OpenViking  HTTP 


-  OpenViking`pip install openviking --upgrade --force-reinstall`
-  [](02-quickstart.md) 


 `ov.conf`  [](02-quickstart.md)

 `openviking-server init`



```bash
openviking-server doctor
```

`openviking-server doctor`  provider 

```bash
openviking-server

openviking-server --config /path/to/ov.conf

openviking-server --port 1933
```



```
INFO:     Uvicorn running on http://0.0.0.0:1933
```


```bash
curl http://localhost:1933/health
# {"status": "ok"}
```

`openviking-server doctor` `curl /health` 


```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933")
```


 `api_key`OpenViking  API Key 

** `user_key`**

 `user_key` `add_resource``find``ls`  API

```python
import openviking as ov

client = ov.SyncHTTPClient(
    url="http://localhost:1933",
    api_key="<user-key>",
    agent_id="my-agent",
)
```

> `user_key`  Admin API  [](../../guides/04-authentication.md)

** `root_key`**

`root_key`  `root_key`  API**** `account`  `user`

```python
import openviking as ov

client = ov.SyncHTTPClient(
    url="http://localhost:1933",
    api_key="<root-key>",
    account="acme",
    user="alice",
)
```

>   `root_key`  `add_resource``find`  API  `account`/`user`
> `ROOT requests to tenant-scoped APIs must include X-OpenViking-Account and X-OpenViking-User headers`

trusted CLI  [](../../guides/04-authentication.md)

** `user_key`**

```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933")

try:
    client.initialize()

    # Add a resource
    result = client.add_resource(
        "https://raw.githubusercontent.com/volcengine/OpenViking/refs/heads/main/README.md"
    )
    root_uri = result["root_uri"]

    # Wait for processing
    client.wait_processed()

    # Search
    results = client.find("what is openviking", target_uri=root_uri)
    for r in results.resources:
        print(f"  {r.uri} (score: {r.score:.4f})")

finally:
    client.close()
```


 CLI  `~/.openviking/ovcli.conf`

```json
{
  "url": "http://localhost:1933",
  "api_key": "your-key"
}
```

 CLI 

```bash
# Check system health
openviking observer system

# Add a resource to memory
openviking add-resource https://raw.githubusercontent.com/volcengine/OpenViking/refs/heads/main/README.md

# List all synchronized resources
openviking ls viking://resources

# Query
openviking find "what is openviking"
```



```bash
export OPENVIKING_CLI_CONFIG_FILE=/path/to/ovcli.conf
```


 URL  `path`  `POST /api/v1/resources/temp_upload`  `temp_file_id`  API`temp_upload`  `upload_mode=shared` Python HTTP client / CLI  `ovcli.conf`  `upload.mode = "shared"`  HTTP  `.zip` 

```bash
# Add a resource
curl -X POST http://localhost:1933/api/v1/resources \
  -H "Content-Type: application/json" \
  -d '{"path": "https://raw.githubusercontent.com/volcengine/OpenViking/refs/heads/main/README.md"}'

# List resources
curl "http://localhost:1933/api/v1/fs/ls?uri=viking://resources/"

# Semantic search
curl -X POST http://localhost:1933/api/v1/search/find \
  -H "Content-Type: application/json" \
  -d '{"query": "what is openviking"}'
```


 Context Memory  Agent  ** (ECS)**  **veLinux** 


[ ECS ](https:

|  |  |  |
| :--- | :--- | :--- |
| **** | **veLinux 2.0 (CentOS )** |   |
| **** | ** c3a** (2 vCPU, 4GiB ) |  |
| **** | ** 256 GiB** |  |
| **** |  |  (eg. TCP 1933) |


 `/data` 

```bash
mkdir -p /data

cp /etc/fstab /etc/fstab.bak
DISK_UUID=$(blkid -s UUID -o value /dev/vdb)

if [ -z "$DISK_UUID" ]; then
    echo "ERROR: /dev/vdb UUID not found"
else
    echo "UUID=${DISK_UUID} /data ext4 defaults,nofail 0 0" >> /etc/fstab
    mount -a
    echo ""
    df -Th /data
fi
```


```
yum install -y curl git tree

curl -LsSf https://astral.sh/uv/install.sh | sh

echo 'source $HOME/.cargo/env' >> ~/.bashrc

source ~/.bashrc

uv --version

cd /data

uv venv ovenv --python 3.11

source /data/ovenv/bin/activate

echo "Ready"
echo "Python path: $(which python)"
echo "Python version: $(python --version)"
```

-  OpenViking

```
uv tool install openviking --upgrade
```




 AI 




****

```
mkdir -p ~/.openviking
```
****

```
vim ~/.openviking/ov.conf
```

```
{
  "embedding": {
    "dense": {
      "api_base" : "<api-endpoint>",   // API endpoint address (e.g., [https://ark.cn-beijing.volces.com/api/v3](https://ark.cn-beijing.volces.com/api/v3))
      "api_key"  : "<your-api-key>",   // Model service API Key
      "provider" : "<provider-type>",  // Provider type (volcengine or openai)
      "dimension": 1024,               // Vector dimension
      "model"    : "<model-name>",     // Embedding model name (e.g., doubao-embedding-vision-251215)
      "input"    : "multimodal"        // if use doubao-embedding-vision-251215, should be multimodal
    }
  },
  "vlm": {
    "api_base"   : "<api-endpoint>",     // API endpoint address (e.g., [https://ark.cn-beijing.volces.com/api/v3](https://ark.cn-beijing.volces.com/api/v3))
    "api_key"    : "<your-api-key>",     // Model service API Key
    "provider"   : "<provider-type>",    // Provider type (volcengine or openai)
    "max_retries": 2,
    "model"      : "<model-name>"        // VLM model name (e.g., doubao-seed-2-0-pro-260215 or gpt-4-vision-preview)
  }
}
```
-  vim  i  Esc  :wq 

****


- 
```
source /data/ovenv/bin/activate
```
- 
```
mkdir -p /data/log/
```
- 
```
nohup openviking-server > /data/log/openviking.log 2>&1 &

```
 systemctl 
 /data 

****

-  
```
ps aux | grep openviking-server
```

-  
```
tail -f /data/log/openviking.log
```
** (CLI)**

 openviking  CLI ,  ovcli.conf 

- 
```
vim ~/.openviking/ovcli.conf
```
-  IP  IP
```
{
  "url": "http://XXX.XXX.XXX.XXX:1933",
  "api_key": "your-key"
}
```
- 
```
openviking observer system
```
- 
```
openviking add-resource https://raw.githubusercontent.com/ZaynJarvis/doc-eval/refs/heads/main/text.md

openviking ls viking://resources

openviking find "who is Alice"
```



- [](../guides/03-deployment.md) - 
- [API ](../api/01-overview.md) -  API 
- [](../guides/04-authentication.md) -  API Key 
