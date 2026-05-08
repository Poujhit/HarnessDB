
OpenClaw  OpenViking 





 OpenClaw

```bash
openclaw --version
```


 OpenViking 

```bash
openclaw plugins list
```


** OpenClaw CLI **

 HTTP API  OpenClaw  `~/.openclaw/openclaw.json` 

```json
{
  "gateway": {
    "http": {
      "endpoints": {
        "responses": {
          "enabled": true
        }
      }
    }
  }
}
```

 OpenClaw Gateway

```bash
openclaw gateway restart
```


 OpenClaw Gateway 

```bash
openclaw gateway status

openclaw gateway
```



```bash
./setup.sh

./run.sh -r
```


```bash
python -m venv venv

source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

pip install -r requirements.txt
pip install pytest-html

pytest test_cli_pytest.py -v --html=reports/test_report.html --self-contained-html
```


```
oc2ov_test/
 config/
    __init__.py
    settings.py
 tests/
    __init__.py
    base_test.py
    base_cli_test.py
    p0/
    crud/
    complex/
 utils/
    __init__.py
    openclaw_client.py
    openclaw_cli_client.py
    logger.py
    assertions.py
 logs/
 reports/
 venv/
 conftest.py
 test_cli_pytest.py
 test_pytest.py
 test_cli_single.py
 quick_test.py
 run_tests.py
 setup.sh
 run.sh
 requirements.txt
 pyproject.toml
 README.md
 ASSERTIONS_GUIDE.md
```


 `config/settings.py`

```python
OPENCLAW_CONFIG = {
    "url": "http://127.0.0.1:18789/v1/responses",
    "auth_token": "Bearer YOUR_AUTH_TOKEN_HERE",
    "agent_id": "main",
    "model": "YOUR_MODEL_NAME_HERE",
    "timeout": 120
}

TEST_CONFIG = {
    "wait_time": 10,
    "log_dir": os.path.join(BASE_DIR, "logs"),
    "report_dir": os.path.join(BASE_DIR, "reports")
}
```




```bash
pytest test_cli_pytest.py -v --html=reports/test_report_cli.html --self-contained-html

pytest test_cli_pytest.py::TestMemoryWriteGroupA::test_memory_write_basic_info -v

python test_cli_single.py
```


```bash
pytest test_pytest.py -v --html=reports/test_report.html --self-contained-html
```


```bash
./run.sh -h

./run.sh -r

./run.sh -p

./run.sh -c

./run.sh -x

./run.sh -v

./run.sh -v -r
```


 `reports/` 

```bash
# macOS
open reports/test_report_cli.html

# Linux
xdg-open reports/test_report_cli.html

# Windows
start reports/test_report_cli.html
```


-  OpenClaw OpenViking 
-  
-  
-  /


 OpenClaw 


```python
self.assertKeywordsInResponse(
    response,
    ["", "30", ""],
    require_all=True
)
```


```python
self.assertAnyKeywordInResponse(
    response,
    [["", ""], ["30", "25"]]
)
```


```python
self.assertSimilarity(
    response,
    "30",
    min_similarity=0.7
)
```

**[ASSERTIONS_GUIDE.md](./ASSERTIONS_GUIDE.md)**



- `TestMemoryWriteGroupA` - A
- `TestMemoryWriteGroupB` - B


- `TestMemoryRead` - 
- `TestMemoryUpdate` - 
- `TestMemoryDelete` - 


- `TestComplexScenarioMultiUsers` - 
- `TestComplexScenarioIncrementalInfo` - 
- `TestComplexScenarioSpecialCharacters` - 


1.  `tests/` 
2.  `BaseOpenClawCLITest`  CLI 
3.  `self.send_and_log()` 
4.  `self.wait_for_sync()` 
5. 
6.  `test_cli_pytest.py` 



```python
from tests.base_cli_test import BaseOpenClawCLITest

class TestMyNewFeature(BaseOpenClawCLITest):
    """
    
    
    """
    
    def test_something(self):
        """"""
        self.logger.info("")
        self.send_and_log("")
        self.wait_for_sync()
        
        response = self.send_and_log("")
        self.assertKeywordsInResponse(response, [""])
```


 `logs/test_run.log`


1. **** CLI  `session-id`
2. **** `config/settings.py`  `wait_time`
3. ****CLI  300 
4. **** OpenClaw Gateway  `openclaw gateway status` 
5. **** "session file locked"  session-id



**** CLI  HTTP API CLI  `--session-id` 


****
1.  `config/settings.py`  `timeout` 
2.  `wait_time` 
3.  OpenClaw 


****
1. 
2.  session-id
3.  OpenClaw Gateway


 Python 

- `venv/` -  .gitignore
- `setup.sh` - 
- `run.sh` - 


