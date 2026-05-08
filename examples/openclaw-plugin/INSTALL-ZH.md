
OpenViking  `@openclaw/openviking`  OpenClaw  RAG 

 agentagent  JSON 


`@openclaw/openviking`  OpenClaw 



```bash
clawhub install openviking
```

 `openviking`  AgentSkill OpenClaw 



```bash
openclaw plugins install @openclaw/openviking
```


|  |  |
| --- | --- |
| Node.js | >= 22 |
| OpenClaw | >= 2026.4.8 |

 OpenViking  OpenViking server OpenViking `baseUrl`  HTTP  `http://127.0.0.1:1933`

OpenClaw 

- `2026.4.8`  OpenClaw 
- `2026.5.3` OpenClaw  TypeScript  JavaScript 
- `2026.5.4` / JavaScript `.ts` 


```bash
node -v
openclaw --version
```



```bash
pip install openviking --upgrade --force-reinstall
openviking-server init
openviking-server doctor
openviking-server
```



```bash
mkdir -p ~/.openviking/data/log
nohup openviking-server > ~/.openviking/data/log/openviking.log 2>&1 &
```


```bash
openviking-server --host 0.0.0.0 --port 1933
```



```bash
curl http://127.0.0.1:1933/health
```




```bash
openclaw plugins install @openclaw/openviking
```


```bash
openclaw plugins install clawhub:@openclaw/openviking
```



```bash
openclaw openviking setup
```


```bash
openclaw openviking setup --base-url <OPENVIKING_URL> --api-key <API_KEY> --json
```


```bash
openclaw openviking setup --base-url http://127.0.0.1:1933 --api-key sk-xxx --json
```



```bash
openclaw openviking setup --base-url <OPENVIKING_URL> --api-key <API_KEY> --allow-offline --json
```


```bash
openclaw openviking setup \
  --base-url <OPENVIKING_URL> \
  --api-key <ROOT_API_KEY> \
  --account-id <ACCOUNT_ID> \
  --user-id <USER_ID> \
  --json
```


```bash
openclaw openviking setup --base-url <OPENVIKING_URL> --api-key <API_KEY> --force-slot --json
```


```bash
openclaw openviking setup --base-url <OPENVIKING_URL> --api-key <API_KEY> --agent-prefix <PREFIX> --json
```


```bash
openclaw gateway restart
```



```bash
openclaw openviking status --json
```


| --- | --- |
| `configured` | `true` |
| `slotActive` | `true` |


```bash
openclaw config get plugins.entries.openviking.config
openclaw config get plugins.slots.contextEngine
```




| --- | --- | --- |



```text
plugins.entries.openviking.config
```


| --- | --- | --- |


```bash
openclaw openviking setup --reconfigure
```


```bash
openclaw config get plugins.entries.openviking.config
```



| --- | --- | --- |


```bash
openclaw config set plugins.entries.openviking.config.baseUrl http://your-server:1933
openclaw config set plugins.entries.openviking.config.apiKey your-api-key
openclaw config set plugins.entries.openviking.config.agent_prefix your-prefix
```


```bash
openclaw plugins update openviking
openclaw gateway restart
openclaw openviking status --json
```



```bash
openclaw plugins uninstall openviking
openclaw config set plugins.slots.contextEngine legacy
openclaw gateway restart
```




```bash
python examples/openclaw-plugin/health_check_tools/ov-healthcheck.py
```





```bash
npm install -g openclaw-openviking-setup-helper
ov-install
```


| --- | --- |
| `--api-key KEY` | OpenViking API key |






```bash
rm -rf ~/.openclaw/extensions/openviking/

openclaw plugins install @openclaw/openviking

openclaw openviking setup --reconfigure
openclaw gateway restart
openclaw openviking status --json
```




```bash
openclaw plugins uninstall memory-openviking 2>/dev/null || true

openclaw config set plugins.slots.memory none
rm -rf ~/.openclaw/extensions/memory-openviking/

openclaw plugins install @openclaw/openviking
openclaw openviking setup --base-url <OPENVIKING_URL> --api-key <API_KEY> --json
openclaw gateway restart
openclaw openviking status --json
```


```bash
bash examples/openclaw-plugin/upgrade_scripts/cleanup-memory-openviking.sh
```

