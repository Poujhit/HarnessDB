
 Vikingbot  Docker 


 Docker

- **macOS**:  [Docker Desktop](https://www.docker.com/products/docker-desktop)
- **Windows**:  [Docker Desktop](https://www.docker.com/products/docker-desktop)
- **Linux**:  [Docker ](https://docs.docker.com/engine/install/)

 Docker 
```bash
docker --version
```





```bash
mkdir -p ~/.vikingbot/

docker run -d \
    --name vikingbot \
    --restart unless-stopped \
    --platform linux/amd64 \
    -v ~/.vikingbot:/root/.vikingbot \
    -p 18791:18791 \
    vikingbot-cn-beijing.cr.volces.com/vikingbot/vikingbot:latest \
    gateway

docker logs --tail 50 -f vikingbot
```

 `Ctrl+C` 





```bash
./deploy/docker/deploy.sh
```

arm64/amd64



```bash
./deploy/docker/build-image.sh
```


```bash
./deploy/docker/deploy.sh
```


```bash
./deploy/docker/stop.sh
```







```bash
./deploy/docker/deploy.sh

./deploy/docker/deploy.sh
```




```bash
PLATFORM=linux/arm64 ./deploy/docker/build-image.sh

PLATFORM=linux/amd64 ./deploy/docker/build-image.sh

MULTI_ARCH=true ./deploy/docker/build-image.sh
```


```bash
PLATFORM=linux/arm64 ./deploy/docker/deploy.sh

PLATFORM=linux/amd64 ./deploy/docker/deploy.sh
```


|  |  |
|------|------|
| `build-image.sh` |  Docker  |
| `deploy.sh` | + |
| `stop.sh` |  |
| `image_upload.sh` |  |
| `image_upload.example.yaml` |  |
| `README.md` |  |


 `docker-compose.yml`

```bash
docker-compose up -d

docker-compose logs -f

docker-compose down
```


### build-image.sh

|  |  |  |
|------|--------|------|
| `IMAGE_NAME` | `vikingbot` |  |
| `IMAGE_TAG` | `latest` |  |
| `DOCKERFILE` | `deploy/Dockerfile` | Dockerfile  |
| `NO_CACHE` | `false` |  |
| `PLATFORM` |  |  (linux/amd64, linux/arm64) |
| `MULTI_ARCH` | `false` |  |

****

```bash
IMAGE_TAG=v1.0.0 ./deploy/docker/build-image.sh

NO_CACHE=true ./deploy/docker/build-image.sh

PLATFORM=linux/arm64 ./deploy/docker/build-image.sh

MULTI_ARCH=true ./deploy/docker/build-image.sh
```

### deploy.sh

|  |  |  |
|------|--------|------|
| `CONTAINER_NAME` | `vikingbot` |  |
| `IMAGE_NAME` | `vikingbot` |  |
| `IMAGE_TAG` | `latest` |  |
| `HOST_PORT` | `18791` |  |
| `CONTAINER_PORT` | `18791` |  |
| `COMMAND` | `gateway` |  |
| `AUTO_BUILD` | `true` |  |
| `PLATFORM` |  |  |

****

```bash
HOST_PORT=8080 ./deploy/docker/deploy.sh

AUTO_BUILD=false ./deploy/docker/deploy.sh

PLATFORM=linux/arm64 ./deploy/docker/deploy.sh
```

### stop.sh

|  |  |  |
|------|--------|------|
| `CONTAINER_NAME` | `vikingbot` |  |
| `REMOVE_IMAGE` | `false` |  |
| `REMOVE_VOLUME` | `false` |  |

****

```bash
REMOVE_IMAGE=true REMOVE_VOLUME=true ./deploy/docker/stop.sh
```


`~/.vikingbot/config.json`

 API keys

```json
{
  "providers": {
    "openrouter": {
      "apiKey": "sk-or-xxx"
    }
  },
  "agents": {
    "defaults": {
      "model": "openrouter/anthropic/claude-3.5-sonnet"
    }
  },
  "gateway": {
    "host": "0.0.0.0",
    "port": 18791
  }
}
```

**** Console Web UI  **18791** 18790


http://localhost:18791


```bash
docker logs -f vikingbot

docker exec -it vikingbot bash

docker exec vikingbot vikingbot status

docker restart vikingbot
```


|  |  |  |  |
|------|------|----------|----------|
| Apple Silicon (M1/M2/M3) | arm64 |  | `PLATFORM=linux/arm64` |
| Intel Mac | amd64 |  | `PLATFORM=linux/amd64` |
| Linux PC/Server | amd64 |  | `PLATFORM=linux/amd64` |
| Linux ARM Server | arm64 |  | `PLATFORM=linux/arm64` |
| Windows (WSL2) | amd64 |  | `PLATFORM=linux/amd64` |


 Docker  VKE ** Dockerfile**`deploy/Dockerfile`

- VKE  `deploy/vke/vke_deploy.py`
-  `deploy/docker/deploy.sh`
- `deploy/Dockerfile`

Dockerfile 


 Windows/Mac/Linux  `build-multiarch.sh`


1.  Docker  Docker Hub, ACR, Harbor 
2. 


```bash
REGISTRY=your-registry.com PUSH=true ./deploy/docker/build-multiarch.sh
```


|  |  |  |
|------|------|------|
| `REGISTRY` |  | `registry.example.com` |
| `IMAGE_NAME` |  | `vikingbot` |
| `IMAGE_TAG` |  | `latest` |
| `PUSH` |  | `true` / `false` |
| `PLATFORMS` |  | `linux/amd64,linux/arm64` |




```bash
PLATFORM=linux/arm64 ./deploy/docker/deploy.sh

PLATFORM=linux/amd64 ./deploy/docker/deploy.sh

./deploy/docker/deploy.sh
```


```bash
docker manifest inspect your-registry.com/vikingbot:latest
```
