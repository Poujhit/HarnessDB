
 OpenViking  [OpenClaw](https:

 `openviking` context engine  OpenClaw 

[examples/openclaw-plugin](https://github.com/volcengine/OpenViking/tree/main/examples/openclaw-plugin)


|  |  |
| --- | --- |
| Node.js | >= 22 |
| OpenClaw | >= 2026.3.7 |

 OpenViking  HTTP  [](../guides/03-deployment.md)

```bash
node -v
openclaw --version
```

> ** `memory-openviking` ** 
>
> ```bash
> curl -fsSL https://raw.githubusercontent.com/volcengine/OpenViking/main/examples/openclaw-plugin/upgrade_scripts/cleanup-memory-openviking.sh -o cleanup-memory-openviking.sh
> bash cleanup-memory-openviking.sh
> ```


```bash
openclaw plugins install clawhub:@openclaw/openviking
```



```bash
openclaw openviking setup
```

 OpenViking  API Key `$OPENCLAW_STATE_DIR/openclaw.json``~/.openclaw/openclaw.json`

 gateway

```bash
openclaw gateway restart
```


`ov-install` 

```bash
npm install -g openclaw-openviking-setup-helper
ov-install
```



```bash
ov-install --workdir ~/.openclaw-second

ov-install -y --version 0.2.9
```



```bash
npm install -g openclaw-openviking-setup-helper@latest && ov-install -y
```


|                        |                                                             |
| -------------------------- | --------------------------------------------------------------- |
| `--workdir PATH`           | OpenClaw                                                |
| `--version VER`            |  `0.2.9`   `v0.2.9`                          |
| `--current-version`        |                                         |
| `--plugin-version REF`     |  tag commit                         |
| `--github-repo owner/repo` |  `volcengine/OpenViking`                  |
| `--update`                 |                                                       |
| `-y`                       |                                         |


 `plugins.entries.openviking.config` setup 

```bash
openclaw config get plugins.entries.openviking.config
```

|            |                   |                                                   |
| -------------- | ----------------------- | ----------------------------------------------------- |
| `baseUrl`      | `http:
| `apiKey`       | empty                   |  OpenViking API Key                             |
| `agent_prefix` | `default`               |  OpenClaw  agent                 |



```bash
openclaw config set plugins.entries.openviking.config.baseUrl http://your-server:1933
openclaw config set plugins.entries.openviking.config.apiKey your-api-key
openclaw config set plugins.entries.openviking.config.agent_prefix your-prefix
```


 `contextEngine` 

```bash
openclaw config get plugins.slots.contextEngine
```

 `openviking` 

 OpenClaw 

```bash
openclaw logs --follow
```

OpenViking 

```bash
cat ~/.openviking/data/log/openviking.log
```



```bash
ov-install --current-version
```


 Gateway  OpenViking 

```bash
python examples/openclaw-plugin/health_check_tools/ov-healthcheck.py
```

 Gateway  OpenViking  session commit [HEALTHCHECK.md](https://github.com/volcengine/OpenViking/blob/main/examples/openclaw-plugin/health_check_tools/HEALTHCHECK.md)


```bash
curl -fsSL https://raw.githubusercontent.com/volcengine/OpenViking/main/examples/openclaw-plugin/upgrade_scripts/uninstall-openclaw-plugin.sh -o uninstall-openviking.sh
bash uninstall-openviking.sh
```

 OpenClaw  `--workdir ~/.openclaw-second`


- [](https:
- [](https:
- [Agent ](https:
