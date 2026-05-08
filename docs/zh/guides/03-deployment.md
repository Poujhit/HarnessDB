
OpenViking  HTTP 


```bash
openviking-server init


openviking-server doctor

openviking-server

openviking-server --config /path/to/ov.conf

curl http://localhost:1933/health
# {"status": "ok"}
```


|  |  |  |
|------|------|--------|
| `--config` |  | `~/.openviking/ov.conf` |
| `--host` |  | `127.0.0.1` |
| `--port` |  | `1933` |

****

```bash
openviking-server

openviking-server --port 8000

openviking-server --config /path/to/ov.conf --host 127.0.0.1 --port 8000
```


 `ov.conf`  [](01-configuration.md)

`ov.conf`  `server` 

```json
{
  "server": {
    "host": "0.0.0.0",
    "port": 1933,
    "root_api_key": "your-secret-root-key",
    "cors_origins": ["*"]
  },
  "storage": {
    "workspace": "./data",
    "agfs": { "backend": "local" },
    "vectordb": { "backend": "local" }
  }
}
```



 RAGFS  VectorDB `ov.conf` 

```json
{
  "storage": {
    "workspace": "./data",
    "agfs": { "backend": "local" },
    "vectordb": { "backend": "local" }
  }
}
```

```bash
openviking-server
```


 Linux  Systemd  OpenViking OpenViking 


 `/etc/systemd/system/openviking.service` 

```ini
[Unit]
Description=OpenViking HTTP Server
After=network.target

[Service]
Type=simple
User=your-username
Group=your-group
WorkingDirectory=/var/lib/openviking
ExecStart=/path/to/your/python/bin/openviking-server
Restart=always
RestartSec=5
Environment="OPENVIKING_CONFIG_FILE=/etc/openviking/ov.conf"

[Install]
WantedBy=multi-user.target
```


 OpenViking 

```bash
sudo systemctl daemon-reload

sudo systemctl start openviking.service

sudo systemctl enable openviking.service

sudo systemctl status openviking.service

sudo journalctl -u openviking.service -f
```


### Python SDK

```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933", api_key="your-key", agent_id="my-agent")
client.initialize()

results = client.find("how to use openviking")
client.close()
```

### CLI

CLI  `ovcli.conf`  `~/.openviking/ovcli.conf` 

```json
{
  "url": "http://localhost:1933",
  "api_key": "your-key"
}
```

 `OPENVIKING_CLI_CONFIG_FILE` 

```bash
export OPENVIKING_CLI_CONFIG_FILE=/path/to/ovcli.conf
```

### curl

```bash
curl http://localhost:1933/api/v1/fs/ls?uri=viking:// \
  -H "X-API-Key: your-key"
```


### Docker

OpenViking  Docker  GitHub Container Registry`ov.conf``ovcli.conf`  `/app/.openviking` 

```bash
docker run -d \
  --name openviking \
  -p 1933:1933 \
  -p 8020:8020 \
  -v ~/.openviking:/app/.openviking \
  --restart unless-stopped \
  ghcr.io/volcengine/openviking:latest
```

Docker 
- OpenViking HTTP  `1933` `0.0.0.0`
- OpenViking Console `8020`
- `vikingbot` gateway

 `0.0.0.0`Docker **** `ov.conf`  `root_api_key`

```json
{
  "server": {
    "root_api_key": "your-secret-root-key"
  }
}
```

 `OPENVIKING_SERVER_HOST` 


```bash
docker stop openviking
docker pull ghcr.io/volcengine/openviking:latest
docker rm -f openviking
```

 `vikingbot`

```bash
docker run -d \
  --name openviking \
  -p 1933:1933 \
  -p 8020:8020 \
  -v ~/.openviking:/app/.openviking \
  --restart unless-stopped \
  ghcr.io/volcengine/openviking:latest \
  --without-bot
```

```bash
docker run -d \
  --name openviking \
  -e OPENVIKING_WITH_BOT=0 \
  -p 1933:1933 \
  -p 8020:8020 \
  -v ~/.openviking:/app/.openviking \
  --restart unless-stopped \
  ghcr.io/volcengine/openviking:latest
```


 RailwayFly.ioHeroku  PaaS `ov.conf`entrypoint   

** A `OPENVIKING_CONF_CONTENT` ** entrypoint  server  `OPENVIKING_CONFIG_FILE` `/app/.openviking/ov.conf`

```bash
docker run -d \
  --name openviking \
  -p 1933:1933 \
  -p 8020:8020 \
  -e OPENVIKING_CONF_CONTENT="$(cat ~/.openviking/ov.conf)" \
  --restart unless-stopped \
  ghcr.io/volcengine/openviking:latest
```

** B `docker exec` **  `ov.conf` `exec`  setup wizard `OPENVIKING_CONFIG_FILE`  server 

```bash
docker exec -it openviking openviking-server init
```

`ov.conf` entrypoint  server  console

 Docker Compose `docker-compose.yml`

```bash
docker compose up -d
```


- `http:
- API `http://localhost:1933`
- Console `http://localhost:8020`

 HTTPS  [](12-public-access.md)

 OpenViking 
`docker build --build-arg OPENVIKING_VERSION=0.3.12 -t openviking:latest .`

### Kubernetes + Helm

 Helm chart `examples/k8s-helm/`

```bash
helm install openviking ./examples/k8s-helm \
  --set openviking.config.embedding.dense.api_key="YOUR_API_KEY" \
  --set openviking.config.vlm.api_key="YOUR_API_KEY"
```

 TOS + VikingDB +  [](../../../examples/cloud/GUIDE.md)


|  |  |  |
|------|------|------|
| `GET /health` |  |    `{"status": "ok"}` |
| `GET /ready` |  |    AGFSVectorDBAPIKeyManager |

```bash
curl http://localhost:1933/health

curl http://localhost:1933/ready
# {"status": "ready", "checks": {"agfs": "ok", "vectordb": "ok", "api_key_manager": "ok"}}
```

 Kubernetes  `/health` `/ready` 


- [](12-public-access.md) - HTTPSCaddynginx
- [](04-authentication.md) - API Key 
- [OAuth ](11-oauth.md) -  MCP  OAuth 2.1
- [](05-observability.md) - 
- [API ](../api/01-overview.md) -  API 
