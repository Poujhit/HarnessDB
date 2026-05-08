
 OpenViking  API 


```
tests/api_test/
 admin/
 api/
 conftest.py
 filesystem/
 health_check/
 pytest.ini
 requirements.txt
 resources/
 retrieval/
 scenarios/
 services/
 sessions/
 system/
 tools/
```



1. Python 3.10+
2. OpenViking Server  1933


```bash
cd tests/api_test
pip install -r requirements.txt
```



 CI 

```bash
cd tests/api_test
./local-test.sh
```


1.  Python 
2.  OpenViking
3. 
4.  OpenViking Server
5.  API 
6. 


```bash
python -m pytest . -v

python -m pytest admin/ -v
python -m pytest filesystem/ -v
python -m pytest sessions/ -v

python -m pytest health_check/test_server_health_check.py -v

python -m pytest . -v --html=api-test-report.html --self-contained-html
```




|  |  |  |
|---------|------|--------|
| `SERVER_HOST` | OpenViking Server  | 127.0.0.1 |
| `SERVER_PORT` | OpenViking Server  | 1933 |
| `OPENVIKING_API_KEY` | API  | test-root-api-key |
| `VLM_API_KEY` | VLM  | - |
| `EMBEDDING_API_KEY` | Embedding  | - |



```bash
export SERVER_PORT=1934
export VLM_API_KEY=your-vlm-key
export EMBEDDING_API_KEY=your-embedding-key
python -m pytest retrieval/ -v
```



`.github/workflows/api_test.yml` - API 


-  
-   PR 
-  
-  Secrets  API 


 Secrets

1.  **Settings**  **Secrets and variables**  **Actions**
2.  **New repository secret**
3.  Secrets

| Secret  |  |
|------------|------|
| `VLM_API_KEY` | VLM  API  |
| `EMBEDDING_API_KEY` | Embedding  API  |



|  |  |  |
|------|----------|------|
| admin | 6 |  |
| filesystem | 10 |  |
| health_check | 1 |  |
| resources | 3 |  |
| retrieval | 4 |  |
| sessions | 6 |  |
| system | 4 |  |


1. ****`.env`  `ov.conf`  `.gitignore` 
2. ****`retrieval/`  `scenarios/`  VLM  Embedding API 
3. **CI **CI 


- OpenViking API `docs/zh/api/`
- CI/CD `.github/workflows/api_test.yml`
