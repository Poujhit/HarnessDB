

 OpenViking 


- 
-  Go / Rust / C++ / CMake
-  providermodelapi_baseapi_keyworkspace
- 

## SOP





- 
-  OpenViking
- 
- 


1.  Python 
2. 
3.  `~/.openviking/ov.conf`
4.  `openviking-server doctor`
5.  `openviking-server`


- 
-  Ollama
- 


1.  `openviking-server init`
2.  `openviking-server doctor`
3.  `openviking-server`


-  Docker 
-  Python 
-  volume 


1.  `ov.conf`
2.  `openviking-server init`
3.  `docker-compose.yml` 
4.  `/health`


-  Windows 
-  Windows 


1.  wheel
2.  Windows  `OPENVIKING_CONFIG_FILE`
3.  `openviking-server doctor`
4.  `openviking-server`
5.  wheel  Windows 


- 
- 
-  wheel
- 


- Go 1.22+
- Rust 1.91.1+
- C++ 
- CMake





1. 
   - `openai`
   - `azure`
   - `volcengine`
   - `openai-codex`
   - `ollama`

2. 
   - embedding 
   - VLM 
   - API Key / 

3. `storage.workspace` 


##### openai
- embedding 
- VLM 
-  `https://api.openai.com/v1`
- API Key 

##### azure
- embedding deployment name
- VLM deployment name
- Azure API Base
- Azure API Key
-  `api_version = 2025-01-01-preview`

##### volcengine
- embedding 
- VLM 
-  `https://ark.cn-beijing.volces.com/api/v3`
- API Key 

##### openai-codex
-  `openviking-server init`  Codex OAuth
- VLM 
- embedding  provider 

##### ollama
-  `openviking-server init`
-  Ollama
-  embedding / VLM 


 Docker
-  `docker run`  `docker compose`
-  `~/.openviking/ov.conf`
-  `~/.openviking`  `/app/.openviking`
-  `OPENVIKING_CONF_CONTENT`  JSON 


 Windows
-  PowerShell  cmd.exe
-  wheel 
-  CMake  MinGW


 `~/.openviking/ov.conf`


```json
{
  "storage": {
    "workspace": "..."
  },
  "embedding": {
    "dense": {
      "provider": "...",
      "api_base": "...",
      "api_key": "...",
      "model": "..."
    }
  },
  "vlm": {
    "provider": "...",
    "api_base": "...",
    "api_key": "...",
    "model": "..."
  }
}
```


 provider README 
- `dimension`
- `api_version`
- `max_concurrent`
- `temperature`
- `max_retries`


- 
- 
-  README  JSON
-  API 



```bash
pip install openviking --upgrade --force-reinstall
```

 `~/.openviking/ov.conf`

```bash
openviking-server doctor
openviking-server
```


```bash
openviking-server init
openviking-server doctor
openviking-server
```





```bash
docker run --rm \
  -p 1933:1933 \
  -p 8020:8020 \
  -v ~/.openviking:/app/.openviking \
  ghcr.io/volcengine/openviking:latest
```


-  `/app/.openviking/ov.conf`
-  `HOME=/app`
-  `~/.openviking`  `/app/.openviking` CLI  workspace 


 compose
- `ghcr.io/volcengine/openviking:latest`
- `1933:1933``8020:8020`
- volume`~/.openviking:/app/.openviking`



```bash
docker compose up -d
```


 `ov.conf`

1. 
2. 

```bash
docker exec -it openviking openviking-server init
```

Dockerfile  `OPENVIKING_CONF_CONTENT`  JSON




```bash
curl http://localhost:1933/health
```


 wheel 

```bat
pip install openviking --upgrade --force-reinstall
```

 shell 

##### PowerShell

```powershell
$env:OPENVIKING_CONFIG_FILE = "$HOME/.openviking/ov.conf"
```

##### cmd.exe

```bat
set "OPENVIKING_CONFIG_FILE=%USERPROFILE%\.openviking\ov.conf"
```



```bat
openviking-server doctor
openviking-server
```

 CLI 

##### PowerShell

```powershell
$env:OPENVIKING_CLI_CONFIG_FILE = "$HOME/.openviking/ovcli.conf"
```

##### cmd.exe

```bat
set "OPENVIKING_CLI_CONFIG_FILE=%USERPROFILE%\.openviking\ovcli.conf"
```


 Go / Rust / C++ / CMake




- `~/.openviking/ov.conf` 
-  `--config` 
-  JSON


-  JSON 
-  `openviking-server doctor`



-  embedding  VLM 
-  `provider` / `model` / `api_key`
- `openai-codex`  VLM embedding 


- 
- 
-  `openai-codex` VLMembedding 



- API Base 
- API Key / 
-  `openai-codex` `openviking-server init`  OAuth
-  Ollama


-  provider 
-  Ollama 

```bash
openviking-server init
```

- 

```bash
openviking-server doctor
```



- 
- AGFS / RAGFS 
- 


- 

```bash
pip install openviking --upgrade --force-reinstall
```

- 
- 



-  wheel
- 
- 


-  Go / Rust / C++ / CMake
- Windows  CMake  MinGW
- 



1.  Python /  wheel
2. 
3.  PowerShell  cmd.exe 
4.  CMake / MinGW


-  wheel
- 



- `~/.openviking`  `/app/.openviking`
-  `/app/.openviking/ov.conf`
- 
- `curl http:
-  `openviking-server init`


-  volume 
-  provider





-  provider
-  Ollama + `openviking-server init`
-  `openai-codex` VLMembedding 

- [OpenViking GitHub ](https://github.com/volcengine/OpenViking)
