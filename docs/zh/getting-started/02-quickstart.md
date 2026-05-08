
5  OpenViking


 OpenViking 

- **Python **3.10 
- ****LinuxmacOSWindows
- ****


OpenViking  Python Package  Docker 


```bash
pip install openviking --upgrade --force-reinstall
```


 OpenViking  Docker

1. ****
    OpenViking  `ov.conf`     
   ```bash
   mkdir -p ~/.openviking
   touch ~/.openviking/ov.conf
   ```

2. ** Docker Compose **
    `docker-compose.yml` 
   ```yaml
   services:
     openviking:
       image: ghcr.io/volcengine/openviking:latest
       container_name: openviking
       ports:
         - "1933:1933"
         - "8020:8020"
       volumes:
         - ~/.openviking:/app/.openviking
       restart: unless-stopped
   ```
   
   ```bash
   docker-compose up -d
   ```

    OpenViking API `1933`Console `8020` `vikingbot` gateway `vikingbot` Compose  `command: ["--without-bot"]` `environment: ["OPENVIKING_WITH_BOT=0"]`

    bind mount `OPENVIKING_CONF_CONTENT`  JSON `docker exec`  `openviking-server init` [](../guides/03-deployment.md

> ** Mac  (Connection reset )**
>
> OpenViking  `127.0.0.1` Mac  Docker `localhost:1933` 
> 
> ** socat **
>  `docker-compose.yml`  `socat` 
> ```yaml
> services:
>   openviking:
>     image: ghcr.io/volcengine/openviking:latest
>     ports:
>       - "8020:8020"
>       - "1933:1934"
>     volumes:
>       - ~/.openviking:/app/.openviking
>     command: /bin/sh -c "apt-get update && apt-get install -y socat && socat TCP-LISTEN:1934,fork,reuseaddr TCP:127.0.0.1:1933 & openviking-server"
> ```
>  Mac 


OpenViking 
- **VLM **
- **Embedding **

OpenViking 
- ****[](../guides/02-volcengine-purchase-guide.md)
- **OpenAI ** GPT-4V  VLM  OpenAI Embedding 
- **OpenAI Codex** ChatGPT/Codex OAuth  Codex  VLM
- **** OpenAI API 





```bash
openviking-server init
openviking-server doctor
```

 `~/.openviking/ov.conf`

```json
{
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

`provider``model``api_base`  `api_key`  VLM  provider  OAuth  API key

 [ - ](../guides/01-configuration.md

 `openviking-server init` provider


 `~/.openviking/ov.conf` OpenViking 



```bash
export OPENVIKING_CONFIG_FILE=/path/to/your/ov.conf
```



 `example.py`

```python
import openviking as ov

# Initialize OpenViking client with data directory
client = ov.OpenViking(path="./data")

try:
    # Initialize the client
    client.initialize()

    # Add resource (supports URL, file, or directory)
    # Local directory scans respect .gitignore by default.
    add_result = client.add_resource(
        path="https://raw.githubusercontent.com/volcengine/OpenViking/refs/heads/main/README.md"
    )
    root_uri = add_result['root_uri']

    # Explore the resource tree structure
    ls_result = client.ls(root_uri)
    print(f"Directory structure:\n{ls_result}\n")

    # Use glob to find markdown files
    glob_result = client.glob(pattern="**/*.md", uri=root_uri)
    if glob_result['matches']:
        content = client.read(glob_result['matches'][0])
        print(f"Content preview: {content[:200]}...\n")

    # Wait for semantic processing to complete
    print("Wait for semantic processing...")
    client.wait_processed()

    # Get abstract and overview of the resource
    abstract = client.abstract(root_uri)
    overview = client.overview(root_uri)
    print(f"Abstract:\n{abstract}\n\nOverview:\n{overview}\n")

    # Perform semantic search
    results = client.find("what is openviking", target_uri=root_uri)
    print("Search results:")
    for r in results.resources:
        print(f"  {r.uri} (score: {r.score:.4f})")

    # Close the client
    client.close()

except Exception as e:
    print(f"Error: {e}")
```


```bash
python example.py
```


```
Directory structure:
...

Content preview: ...

Wait for semantic processing...
Abstract:
...

Overview:
...

Search results:
  viking://resources/... (score: 0.8523)
  ...
```





