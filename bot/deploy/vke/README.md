
 Vikingbot VKE


- [](
- [](
  - [1. ](
  - [2.  VKE ](
  - [3. ](
  - [4.  TOS ](
  - [5. ](
  - [6. ](
- [](
- [](
- [](
- [](
- [](

---


```

                       VKE                             
    
                     Namespace: default                     
        
                  Deployment: vikingbot                   
            
        Pod (2 replicas)                               
                
          Container: vikingbot                       
          - Port: 18791 (gateway)                   
          - Volume: /root/.vikingbot                 
                
            
        
                                                               
        
      Service: vikingbot (ClusterIP)                    
      - Port: 80  TargetPort: 18791                   
        
                                                               
        
      PVC: vikingbot-data (10Gi)                        
       PV: vikingbot-tos-pv (TOS)                  
        
    
                                                               
    
    TOS Bucket: vikingbot_data                            
    

```

---



- https://www.volcengine.com/
- 
- 
  - ** VKE**
  - ** CR**
  - ** TOS**

---


1. 
2.  ** VKE**  ****
3.  ****
4. 
   - ****vikingbot
   - **Kubernetes ** 1.24+
   - ****containerd
   - ****Flannel  Calico
   - **Service CIDR**
5. 
   - **** 24G ecs.g1.large
   - **** 2 
   - ****40Gi SSD
6. 

> **** 10-15 

---


1.  ** CR**  ****
2.  ****
   - `vikingbot`
   - 
3.  ****
4.  ****
   - `vikingbot`
   -  `vikingbot`
   - Vikingbot 

---


 TOS 

1.  ** TOS**  ****
2.  ****
3. 
   - ****`vikingbot-data`
   - **** VKE  cn-beijing
   - ****
   - ****
4.  **** 

---



1.  **API **
2.  ****
3. 
4.  **AccessKey ID**  **Secret Access Key**

> ****Secret Access Key 


1.  ** VKE**  ****
2.  ****
3.  ****  ****  Kubeconfig
4.  `~/.kube/config` `KUBECONFIG` 


```bash
kubectl get nodes
```

---




- **Docker**
- **kubectl** Kubernetes 
- **Python 3**


```bash
docker --version
kubectl version --client
python3 --version
```

---



```bash
mkdir -p ~/.config/vikingbot
cp deploy/vke/vke_deploy.example.yaml ~/.config/vikingbot/vke_deploy.yaml
```


```bash
vim ~/.config/vikingbot/vke_deploy.yaml
```



```yaml
volcengine_access_key: AKLTxxxxxxxxxx
volcengine_secret_key: xxxxxxxxxx
volcengine_region: cn-beijing

vke_cluster_id: ccxxxxxxxxxx

image_registry: vikingbot-cn-beijing.cr.volces.com
image_namespace: vikingbot
image_repository: vikingbot
image_tag: latest

registry_username: ""
registry_password: ""

storage_type: tos

tos_bucket: vikingbot_data
tos_path: /.vikingbot/
tos_region: cn-beijing
```


```bash
cd /path/to/vikingbot
chmod +x deploy/vke/deploy.sh
deploy/vke/deploy.sh
```


1.  Docker 
2.  CR
3.  K8s SecretPVPVCDeploymentService
4. 

---



|  |  |  |  |
|--------|------|------|------|
| `volcengine_access_key` |  AccessKey ID |  | `AKLTxxxx` |
| `volcengine_secret_key` |  Secret Access Key |  | `xxxx` |
| `volcengine_region` |  |  | `cn-beijing` |
| `vke_cluster_id` | VKE  ID |  | `ccxxxx` |
| `image_registry` |  |  | `vikingbot-cn-beijing.cr.volces.com` |
| `image_namespace` |  |  | `vikingbot` |
| `image_repository` |  |  | `vikingbot` |
| `image_tag` |  |  | `latest` |
| `use_timestamp_tag` |  |  | `false` |
| `registry_username` |  |  | |
| `registry_password` |  |  | |
| `storage_type` | `local`  `tos` |  | `local` |
| `tos_bucket` | TOS  | storage_type=tos | `vikingbot_data` |
| `tos_path` | TOS  | storage_type=tos | `/.vikingbot/` |
| `tos_region` | TOS  | storage_type=tos | `cn-beijing` |
| `k8s_namespace` | K8s  |  | `default` |
| `k8s_replicas` | Pod  |  | `1` |
| `kubeconfig_path` | kubeconfig  |  | `~/.kube/config` |

---





```bash
docker build --platform linux/amd64 -f deploy/Dockerfile -t vikingbot .

docker login vikingbot-cn-beijing.cr.volces.com -u <username> -p <password>

docker tag vikingbot vikingbot-cn-beijing.cr.volces.com/vikingbot/vikingbot:latest

docker push vikingbot-cn-beijing.cr.volces.com/vikingbot/vikingbot:latest
```


 `deploy/vke/k8s/deployment.yaml`

- `__IMAGE_NAME__`
- `__REPLICAS__`
- `__ACCESS_MODES__``ReadWriteOnce`  `ReadWriteMany`
- `__STORAGE_CLASS_CONFIG__`StorageClass 
- `__VOLUME_NAME_CONFIG__`VolumeName 


```bash
AK_B64=$(echo -n "your-access-key" | base64)
SK_B64=$(echo -n "your-secret-key" | base64)

cat <<EOF | kubectl apply -f -
apiVersion: v1
kind: Secret
metadata:
  name: vikingbot-tos-secret
type: Opaque
data:
  AccessKeyId: ${AK_B64}
  SecretAccessKey: ${SK_B64}
EOF
```


```bash
kubectl apply -f deploy/vke/k8s/deployment.yaml
```

---



```bash
kubectl get pods -l app=vikingbot
```


```
NAME                         READY   STATUS    RESTARTS   AGE
vikingbot-746d99fd94-xxxxx   1/1     Running   0          2m
```


```bash
kubectl get svc vikingbot
```


```bash
kubectl logs -l app=vikingbot --tail=100

kubectl logs -f deployment/vikingbot
```


```bash
kubectl rollout status deployment/vikingbot
```


```bash
kubectl port-forward svc/vikingbot 8080:80
```

http://localhost:8080

---



```bash
kubectl describe pod <pod-name>

kubectl logs <pod-name>
```



1. 
2. 
3.  ImagePullSecret


```bash
kubectl get pvc

kubectl get pv

kubectl describe pvc vikingbot-data
```


`/health``18791`

```bash
kubectl exec -it <pod-name> -- bash

curl http://localhost:18791/health
```

---


```bash
kubectl scale deployment vikingbot --replicas=3

kubectl set image deployment/vikingbot vikingbot=vikingbot-cn-beijing.cr.volces.com/vikingbot/vikingbot:new-tag

kubectl rollout restart deployment/vikingbot

kubectl rollout undo deployment/vikingbot

kubectl delete -f deploy/vke/k8s/deployment.yaml
```

---



|  ID |  |
|---------|----------|
| cn-beijing | 2 |
| cn-shanghai | 2 |
| cn-guangzhou | 1 |
| cn-shenzhen | 2 |


```
{namespace}-{region}.cr.volces.com
```

`vikingbot-cn-beijing.cr.volces.com`

---


- [ VKE ](https://www.volcengine.com/docs/6460)
- [ CR ](https://www.volcengine.com/docs/6420)
- [ TOS ](https://www.volcengine.com/docs/6349)
- [Kubernetes ](https://kubernetes.io/docs/)
