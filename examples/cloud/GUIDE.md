
 OpenViking  TOS+ VikingDB+ 




```
  OpenViking Server (1933)
                 AGFS  TOS (S3 )
                 VectorDB  VikingDB ()
                 Embedding   API (doubao-embedding-vision)
                 VLM   API (doubao-seed)
```

> ****TOS  VikingDB region `cn-beijing``cn-shanghai``cn-guangzhou`  `cn-beijing` 


- [](https://console.volcengine.com/)
-  OpenViking`pip install openviking
- Python 3.11+

---



TOS  OpenViking AGFS 

1.  [](https://console.volcengine.com/)
2.  ** TOS**  
3. 
   -  `openvikingdata`
   -  `cn-beijing` VikingDB 
   - 
   - 
4.  S3  endpoint `storage.agfs.s3` 

> ****AGFS  S3  TOSendpoint  S3  `tos-s3-`  TOS  endpoint  [TOS ](https:
>
> |  | S3  endpoint |
> |------|-----------------|
> | cn-beijing | `https://tos-s3-cn-beijing.volces.com` |
> | cn-shanghai | `https://tos-s3-cn-shanghai.volces.com` |
> | cn-guangzhou | `https://tos-s3-cn-guangzhou.volces.com` |


VikingDB 

1.  [](https:
2.  TOS 
3.  CollectionOpenViking 
4.  `storage.vectordb.volcengine.region`OpenViking  VikingDB 


AK/SK  TOS  VikingDB 

1.  [](https:
2.  AK/SK
3. 
   - `TOSFullAccess`
   - `VikingDBFullAccess`
4.  **AccessKey**
   - `Access Key ID` AK
   - `Secret Access Key` SK
5.  AK/SK 
   - `storage.vectordb.volcengine.ak` / `sk`
   - `storage.agfs.s3.access_key` / `secret_key`


 Embedding  VLM 

1.  [](https://console.volcengine.com/ark)
2.   **API Key **   API Key
3.  API Key
4.  **** 
   - `doubao-embedding-vision-251215` Embedding
   - `doubao-seed-2-0-pro-260215`VLM 
5.  API Key  `embedding.dense.api_key`  `vlm.api_key`

---



```bash
cp examples/cloud/ov.conf.example examples/cloud/ov.conf
```


 `examples/cloud/ov.conf`

|  |  |  |
|--------|--------|------|
| `<your-root-api-key>` |  |  |
| `<your-volcengine-ak>` | IAM Access Key ID |  AK TOS / VikingDB |
| `<your-volcengine-sk>` | IAM Secret Access Key |  SK |
| `<your-tos-bucket>` | TOS  |  `openvikingdata` |
| `<your-ark-api-key>` |  API Key |  Embedding  VLM |

 `cn-beijing`

|  |  |
|------|------|
| `storage.vectordb.volcengine.region` | VikingDB  `cn-beijing``cn-shanghai``cn-guangzhou` |
| `storage.agfs.s3.region` | TOS  |
| `storage.agfs.s3.endpoint` | TOS  S3  endpoint 1.1  |



```json
{
  "server": {
    "root_api_key": "my-strong-secret-key-2024"
  },
  "storage": {
    "vectordb": {
      "volcengine": {
        "region": "cn-beijing",
        "ak": "AKLTxxxxxxxxxxxx",
        "sk": "T1dYxxxxxxxxxxxx"
      }
    },
    "agfs": {
      "s3": {
        "bucket": "openvikingdata",
        "region": "cn-beijing",
        "access_key": "AKLTxxxxxxxxxxxx",
        "secret_key": "T1dYxxxxxxxxxxxx",
        "endpoint": "https://tos-s3-cn-beijing.volces.com"
      }
    }
  },
  "embedding": {
    "dense": {
      "api_key": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
    }
  },
  "vlm": {
    "api_key": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
  }
}
```

> ****`ov.conf`  `.gitignore` 

---


|  |  |  |  |  |  |
|------|:---:|:---:|:---:|:---:|------|
| **Docker** |  |  |  |  |  |
| systemd |  |  |  |  | VM  Docker |
| Kubernetes + Helm |  |  |  +  |  |  K8s  |

> ****
> ```bash
> pip install openviking --upgrade --force-reinstall
>
>
> mkdir -p ~/.openviking && cp examples/cloud/ov.conf ~/.openviking/ov.conf
> openviking-server
>
>
> OPENVIKING_CONFIG_FILE=examples/cloud/ov.conf openviking-server
> ```


 VM 

1.  OpenViking

```bash
pip install openviking --upgrade --force-reinstall
```

2. 

```bash
sudo mkdir -p /etc/openviking
sudo cp ~/.openviking/ov.conf /etc/openviking/ov.conf
sudo chmod 600 /etc/openviking/ov.conf
```

3.  systemd service 

```bash
sudo tee /etc/systemd/system/openviking.service > /dev/null << 'EOF'
[Unit]
Description=OpenViking Server
After=network.target

[Service]
Type=simple
Environment=OPENVIKING_CONFIG_FILE=/etc/openviking/ov.conf
ExecStart=/usr/local/bin/openviking-server
Restart=on-failure
RestartSec=5s
StandardOutput=journal
StandardError=journal
NoNewPrivileges=true
PrivateTmp=true

[Install]
WantedBy=multi-user.target
EOF
```

4. 

```bash
sudo systemctl daemon-reload
sudo systemctl start openviking
sudo systemctl status openviking
```

5. 

```bash
sudo systemctl enable openviking
```



```bash
sudo systemctl stop openviking
sudo systemctl restart openviking
journalctl -u openviking -f
```


 `docker run`  `docker compose` 

**docker run**

```bash
#

docker run -d \
  --name openviking \
  -p 1933:1933 \
  -v ~/.openviking/ov.conf:/app/ov.conf \
  -v /var/lib/openviking/data:/app/data \
  --restart unless-stopped \
  ghcr.io/volcengine/openviking:latest
```

>  `~/.openviking/ov.conf` 



```bash
docker logs openviking
docker logs -f openviking
docker stop openviking
docker restart openviking
docker rm -f openviking
```

**docker compose**

 `docker-compose.yml`  `/var/lib/openviking/ov.conf` 

```bash
sudo mkdir -p /var/lib/openviking
sudo cp ~/.openviking/ov.conf /var/lib/openviking/ov.conf

docker compose up -d
```

>  `/var/lib/openviking/ov.conf` `docker-compose.yml`  `volumes` 



```bash
docker compose stop
docker compose restart
docker compose logs -f
```

> `docker build -t openviking:latest .`


Helm chart  `values.yaml`  embedding  vlm  storageserver 

 values  `my-values.yaml`

```yaml
openviking:
  config:
    server:
      root_api_key: "my-strong-secret-key-2024"
    storage:
      workspace: /app/data
      vectordb:
        name: context
        backend: volcengine
        project: default
        volcengine:
          region: cn-beijing
          ak: "AKLTxxxxxxxxxxxx"
          sk: "T1dYxxxxxxxxxxxx"
      agfs:
        backend: s3
        timeout: 10
        s3:
          bucket: "openvikingdata"
          region: cn-beijing
          access_key: "AKLTxxxxxxxxxxxx"
          secret_key: "T1dYxxxxxxxxxxxx"
          endpoint: "https://tos-s3-cn-beijing.volces.com"
          prefix: openviking
          use_ssl: true
          use_path_style: false
    embedding:
      dense:
        model: "doubao-embedding-vision-251215"
        api_key: "your-ark-api-key"
        api_base: "https://ark.cn-beijing.volces.com/api/v3"
        dimension: 1024
        provider: volcengine
        input: multimodal
    vlm:
      model: "doubao-seed-2-0-pro-260215"
      api_key: "your-ark-api-key"
      api_base: "https://ark.cn-beijing.volces.com/api/v3"
      temperature: 0.0
      max_retries: 3
      provider: volcengine
      thinking: false
    auto_generate_l0: true
    auto_generate_l1: true
    default_search_mode: thinking
    default_search_limit: 3
    enable_memory_decay: true
    memory_decay_check_interval: 3600
```



```bash
helm install openviking ./examples/k8s-helm -f my-values.yaml
```

 `--set`  CI/CD

```bash
helm install openviking ./examples/k8s-helm \
  --set openviking.config.server.root_api_key="my-strong-secret-key-2024" \
  --set openviking.config.embedding.dense.api_key="YOUR_ARK_API_KEY" \
  --set openviking.config.vlm.api_key="YOUR_ARK_API_KEY" \
  --set openviking.config.storage.vectordb.backend="volcengine" \
  --set openviking.config.storage.vectordb.volcengine.ak="YOUR_AK" \
  --set openviking.config.storage.vectordb.volcengine.sk="YOUR_SK" \
  --set openviking.config.storage.agfs.backend="s3" \
  --set openviking.config.storage.agfs.s3.bucket="openvikingdata" \
  --set openviking.config.storage.agfs.s3.access_key="YOUR_AK" \
  --set openviking.config.storage.agfs.s3.secret_key="YOUR_SK" \
  --set openviking.config.storage.agfs.s3.endpoint="https://tos-s3-cn-beijing.volces.com"
```

---



```bash
curl http://localhost:1933/health
```


 AGFSTOS VikingDB 

```bash
curl http://localhost:1933/ready
```



| checks  |  |  |
|-------------|---------|---------|
| `agfs` | TOS  |  bucketendpointAK/SK  |
| `vectordb` | VikingDB  |  regionAK/SK |
| `api_key_manager` | root_api_key  |  `server.root_api_key`  |

---


OpenViking  `root_api_key` 


 `root_api_key` 

```bash
curl -X POST http://localhost:1933/api/v1/admin/accounts \
  -H "X-API-Key: YOUR_ROOT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "account_id": "my-team",
    "admin_user_id": "admin"
  }'
```

 API Key****

```json
{
  "status": "ok",
  "result": {
    "account_id": "my-team",
    "admin_user_id": "admin",
    "user_key": "abcdef1234567890..."
  }
}
```




```bash
curl -X POST http://localhost:1933/api/v1/admin/accounts/my-team/users \
  -H "X-API-Key: ADMIN_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "alice",
    "role": "user"
  }'
```

 API Key

```json
{
  "status": "ok",
  "result": {
    "user_id": "alice",
    "user_key": "fedcba0987654321..."
  }
}
```


```bash
curl http://localhost:1933/api/v1/admin/accounts/my-team/users \
  -H "X-API-Key: ADMIN_API_KEY"
```

---


`examples/cloud/`  demo 


 `demo-team` alice bob API Key  `user_keys.json` 

```bash
uv run examples/cloud/setup_users.py --url http://localhost:1933 --root-key <your-root-api-key>
```


Alice         

```bash
uv run examples/cloud/alice.py
```

 `user_keys.json`  API Key

```bash
uv run examples/cloud/alice.py --url http://localhost:1933 --api-key <alice_key>
```


Bob   Alice         

 alice.py  Bob  Alice 

```bash
uv run examples/cloud/bob.py
```


```bash
openviking-server &

curl http://localhost:1933/ready

uv run examples/cloud/setup_users.py --root-key <your-root-api-key>

uv run examples/cloud/alice.py

uv run examples/cloud/bob.py
```

---



 stdout `docker logs`  K8s 

```bash
docker logs -f openviking
```

 `log.level` `DEBUG` / `INFO` / `WARN` / `ERROR`


- `GET /health`
- `GET /ready` AGFSVikingDBAPIKeyManager 
- `GET /api/v1/system/status`


- **TOS ** TOS 
- **** PVC PersistentVolume

---



`status=203/EXEC`  systemd  `ExecStart`  venv / conda  OpenViking `openviking-server`  `/usr/local/bin/` 



```bash
which openviking-server

sudo sed -i 's|ExecStart=.*|ExecStart=///openviking-server|' /etc/systemd/system/openviking.service

sudo systemctl daemon-reload
sudo systemctl restart openviking
sudo systemctl status openviking
```

### docker: command not found

 Docker [Docker ](https:

```bash
sudo systemctl start docker
```

 `docker run` 


- **endpoint ** S3  endpoint `tos-s3-`  endpoint`tos-cn-` 
- **** `storage.agfs.s3.region`  `storage.agfs.s3.endpoint` 
- **bucket ** TOS 
- **AK/SK ** IAM  `TOSFullAccess` 


- **** VikingDB 
- **** `storage.vectordb.volcengine.region` 
- **AK/SK ** `storage.vectordb.volcengine.ak/sk`  IAM 
- **** IAM  `VikingDBFullAccess` 


- **** ****  `doubao-embedding-vision-251215` 
- **API Key ** `embedding.dense.api_key` 
- **API Base ** `https://ark.cn-beijing.volces.com/api/v3`

### helm: command not found

 Helm

```bash
curl https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash
```



```bash
helm version
```

### Kubernetes cluster unreachable

```
Error: INSTALLATION FAILED: Kubernetes cluster unreachable: Get "http://localhost:8080/version": dial tcp [::1]:8080: connect: connection refused
```

 Kubernetes  k3s 

```bash
curl -sfL https://get.k3s.io | sh -

export KUBECONFIG=/etc/rancher/k3s/k3s.yaml

echo 'export KUBECONFIG=/etc/rancher/k3s/k3s.yaml' >> ~/.bashrc

kubectl get nodes
```

 `Ready`  `helm install` 


```
Error: INSTALLATION FAILED: path "./examples/k8s-helm" not found
```

 OpenViking  `helm install` 

```bash
cd /path/to/OpenViking
helm install openviking ./examples/k8s-helm -f my-values.yaml
```


-  `kubectl logs <pod-name>`
-  values  storageembeddingvlm  3  Helm 
-  `openviking.config`  JSON Helm  ov.conf
