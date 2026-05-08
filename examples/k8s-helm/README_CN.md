# OpenViking Helm Chart

 Helm Chart  Kubernetes  OpenViking RAG


[OpenViking](https:


- Kubernetes 1.24+
- Helm 3.8+
-  API Key embedding  VLM 



```bash
helm repo add openviking https://volcengine.github.io/openviking
helm repo update
```


```bash
git clone https://github.com/volcengine/OpenViking.git
cd OpenViking/deploy/helm

helm install openviking ./openviking

helm install openviking ./openviking -f my-values.yaml
```


```bash
helm install openviking ./openviking \
  --set cloudProvider=gcp \
  --set openviking.config.embedding.dense.api_key=YOUR_API_KEY

helm install openviking ./openviking \
  --set cloudProvider=aws \
  --set openviking.config.embedding.dense.api_key=YOUR_API_KEY
```



 Chart  LoadBalancer 

|  |  |
|----------|--------|
| Google Cloud Platform | `cloudProvider: gcp` |
| Amazon Web Services | `cloudProvider: aws` |
| / | `cloudProvider: ""` |


|  |  |  |
|------|------|--------|
| `cloudProvider` |  LoadBalancer  | `""` |
| `replicaCount` |  | `1` |
| `image.repository` |  | `ghcr.io/astral-sh/uv` |
| `image.tag` |  | `python3.12-bookworm` |
| `service.type` | Kubernetes  | `LoadBalancer` |
| `service.port` |  | `1933` |
| `openviking.config.server.api_key` |  API Key | `null` |
| `openviking.config.embedding.dense.api_key` |  API Key | `null` |


`ov.conf`  OpenViking  `openviking.config`  `values.yaml`


Embedding  API Key

```yaml
openviking:
  config:
    embedding:
      dense:
        api_key: "your-api-key-here"
        api_base: "https://ark.cn-beijing.volces.com/api/v3"
        model: "doubao-embedding-vision-251215"
```




```yaml
openviking:
  config:
    vlm:
      api_key: "your-api-key-here"
      api_base: "https://ark.cn-beijing.volces.com/api/v3"
      model: "doubao-seed-2-0-pro-260215"
```



Chart  `emptyDir`  Pod ****


 PVC 

```yaml
openviking:
  dataVolume:
    enabled: true
    usePVC: true
    size: 50Gi
    storageClassName: standard
    accessModes:
      - ReadWriteOnce
```



 API Key  OpenViking 

```yaml
openviking:
  config:
    server:
      api_key: "your-secure-api-key"
      cors_origins:
        - "https://your-domain.com"
```


 Kubernetes Secrets 

```bash
kubectl create secret generic openviking-config \
  --from-literal=ov.conf='{"server":{"api_key":"secret"}}'

helm install openviking ./openviking \
  --set existingSecret=openviking-config
```


 Horizontal Pod Autoscaler

```yaml
autoscaling:
  enabled: true
  minReplicas: 2
  maxReplicas: 10
  targetCPUUtilizationPercentage: 80
  targetMemoryUtilizationPercentage: 80
```




```yaml
resources:
  limits:
    cpu: 2000m
    memory: 4Gi
  requests:
    cpu: 500m
    memory: 1Gi
```





```bash
export OPENVIKING_IP=$(kubectl get svc openviking -o jsonpath='{.status.loadBalancer.ingress[0].ip}')

cat > ~/.openviking/ovcli.conf <<EOF
{
  "url": "http://$OPENVIKING_IP:1933",
  "api_key": null,
  "output": "table"
}
EOF

openviking health
```


```python
import openviking as ov

# kubectl get svc openviking

client = ov.OpenViking(url="http://<load-balancer-ip>:1933", api_key="your-key")
client.initialize()

client.add_resource(path="./document.pdf")
client.wait_processed()

results = client.find("your search query")
print(results)

client.close()
```



 Pod 
```bash
kubectl logs -l app.kubernetes.io/name=openviking
```



```bash
kubectl get secret openviking-config -o jsonpath='{.data.ov\.conf}' | base64 -d
```



```bash
kubectl get svc openviking -w
```

 `values.yaml` 


```bash
helm uninstall openviking
```

 PVC
```bash
kubectl delete pvc openviking-data
```


 [OpenViking ](https:


 Helm Chart  Apache License 2.0  OpenViking 