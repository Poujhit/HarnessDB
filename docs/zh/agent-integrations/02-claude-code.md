
 [Claude Code](https:

[examples/claude-code-memory-plugin](https://github.com/volcengine/OpenViking/tree/main/examples/claude-code-memory-plugin)



```bash
bash <(curl -fsSL https://raw.githubusercontent.com/volcengine/OpenViking/main/examples/claude-code-memory-plugin/setup-helper/install.sh)
```

 macOS  Linux****** OpenViking Cloud**`https:





 hooks **** MCP  env vars** `claude` ** export `~/.zshrc`  `~/.bashrc` 

```bash
claude() {
  if [ -f ~/.openviking/ovcli.conf ]; then
    OPENVIKING_URL=$(jq -r '.url' ~/.openviking/ovcli.conf) \
    OPENVIKING_API_KEY=$(jq -r '.api_key' ~/.openviking/ovcli.conf) \
    command claude "$@"
  else
    command claude "$@"
  fi
}
```

 source  bash  `~/.bashrc`

```bash
source ~/.zshrc
type claude
```

 `claude`  `/mcp`  OpenViking  URL 

> ** `ovcli.conf`**  [  CLI ](../guides/03-deployment.md
>
> ****`http:
>
> ** function  `export`**  export  env vars  shell npm  dump`/proc/<pid>/environ`  `claude` 


 OpenViking 

```bash
claude plugin marketplace add "$(pwd)/examples"
claude plugin install claude-code-memory-plugin@openviking-plugins-local
```

>  user scope  ** `--scope`** Claude Code 2.0.x 2.0.76 flag 
>
> marketplace  Claude Code  `scripts/``hooks/` hook  /  /  `git checkout` 
>
> **Claude Code < 2.0** `claude plugin`  2.02025-10 `claude mcp add`  hooks [ README ](https://github.com/volcengine/OpenViking/blob/main/examples/claude-code-memory-plugin/README_CN.md


```bash
claude
```

 `/mcp` OpenViking  URL  `OPENVIKING_DEBUG=1`  `~/.openviking/logs/cc-hooks.log`


 hook  `ovcli.conf`** `.mcp.json` **Claude Code  `.mcp.json`  `${VAR}`  MCP URL 

 `claude`  env vars  hooks  MCP  shell function  `export` API Key  `claude`  [ 1](

****hookauto-recallauto-capture Node  MCP `search``read``store` `http:





1. ****`OPENVIKING_*`
2. **`ovcli.conf`**  `url``api_key``account``user``agent_id`
3. **`ov.conf`**   `server.url``server.root_api_key``claude_code` 
4. ****`http:

>  ** hooks**  `scripts/config.mjs` hook **** MCP  [ function ](


|                                           |         |                                                                     |
|--------------------------------------------------|---------------|------------------------------------------------------------------------|
| `OPENVIKING_URL` / `OPENVIKING_BASE_URL`         |              |  URL                                                          |
| `OPENVIKING_API_KEY` / `OPENVIKING_BEARER_TOKEN` |              | API Key `Authorization: Bearer <key>`                          |
| `OPENVIKING_AUTO_RECALL`                         | `true`        |                                                 |
| `OPENVIKING_RECALL_LIMIT`                        | `6`           |                                                    |
| `OPENVIKING_RECALL_TOKEN_BUDGET`                 | `2000`        |  token  URI                        |
| `OPENVIKING_AUTO_CAPTURE`                        | `true`        |  hooks                                        |
| `OPENVIKING_BYPASS_SESSION`                      | `false`       | `1`/`true`  hook                            |
| `OPENVIKING_BYPASS_SESSION_PATTERNS`             | `""`          | CSV  glob `session_id`  `cwd`                              |
| `OPENVIKING_MEMORY_ENABLED`                      | (auto)        | `0`/`false`=`1`/`true`=                                |
| `OPENVIKING_DEBUG`                               | `false`       |  hook  `~/.openviking/logs/cc-hooks.log`                       |

`OPENVIKING_ACCOUNT``OPENVIKING_USER``OPENVIKING_AGENT_ID`  `X-OpenViking-*` / [ README](https://github.com/volcengine/OpenViking/blob/main/examples/claude-code-memory-plugin/README.md#configuration)


 `/tmp`  Claude Code  PoC

```bash
export OPENVIKING_BYPASS_SESSION_PATTERNS='/tmp/**,**/scratch/**,/Users/me/Dev/throwaway/*'

OPENVIKING_BYPASS_SESSION=1 claude
```

bypass  hook  approve OpenViking 


 Claude Code  OpenViking  `~/.claude/settings.json`CC  manifest  `statusLine` settings

```text
OV    6 mem (0.92)  50ms              6  0.92
OV  slow                                  1s 
OV  offline                              
OV  bypass                                OPENVIKING_BYPASS_SESSION*
OV    573/20k  2 arch                  +  session  2 
OV    resumed  +3 today              session  3 
```

hook  `~/.openviking/state/`statusline  5  `GET /health` 1s  session 

`OPENVIKING_STATUSLINE=off` `jq 'del(.statusLine)' ~/.claude/settings.json`  statusline  /  /  compose

 segment  recipe statusline  [`examples/claude-code-memory-plugin/STATUSLINE.md`](https:


****Claude Code 

|           |  `MEMORY.md`                  | OpenViking                                      |
|---------------|-----------------------------------|----------------------------------------------------|
|           |  markdown                      |  +                                  |
|           |                     |  +  + token                       |
|           |                               |  session agent                        |
|           | ~200              |                                    |
|           |                             | LLM  /  /                      |
| Subagents     |  agent                      |  session + agent                     |


| Hook                  |                                   |                                                                                               |
|-----------------------|-----------------------------------------|---------------------------------------------------------------------------------------------------|
| `UserPromptSubmit`    |                               |  OV     token  `<openviking-context>`                                        |
| `Stop`                | Claude                        |  transcript   OV session  pending tokens  commit                        |
| `SessionStart`        |  /  / compact  session        |  `resume`/`compact`                                           |
| `PreCompact`          | Claude Code  transcript           |  CC  commit                                                             |
| `SessionEnd`          | Claude Code session                  |  commit                                                                      |
| `SubagentStart`       |  agent  Task  subagent      |  subagent  OV session ID                                                  |
| `SubagentStop`        | Subagent                              |  subagent transcript   session subagent  agent  commit                     |

`Stop``SessionEnd``SubagentStop`  detached-worker  OV  RTT `OPENVIKING_WRITE_PATH_ASYNC=false`

`auto-capture`  OV  `<openviking-context>``<system-reminder>``<relevant-memories>``[Subagent Context]` ""


OV  session id  CC  `session_id`

-  session`cc-<ccSessionId>` `cc-7d978bb3-cd9c-4ac6-828d-20965d66b783`
- subagent`cc-<ccSessionId>__agent-<agentId>` `cc-7d978bb3-cd9c-4ac6-828d-20965d66b783__agent-abc123`

 `~/.openviking/state/last-capture.json`  session  `cc_session_id`  `ov_session_id` CC  session id  `~/.claude/projects/<encoded-cwd>/<session_id>.jsonl` 


|                                           |                                                           |                                                                                           |
|----------------------------------------------|--------------------------------------------------------------|----------------------------------------------------------------------------------------------|
|                                     |  `ov.conf` / `ovcli.conf`                              |  [](
| Hook                            | OpenViking  URL                           | `curl "$(jq -r '.url' ~/.openviking/ovcli.conf)/health"`                                      |
| MCP  `127.0.0.1`             | `.mcp.json`  `${VAR}`  `ovcli.conf`           |  [ function ](
|  401 / 403                            | API Key                                    |  `OPENVIKING_API_KEY` `OPENVIKING_ACCOUNT` / `OPENVIKING_USER`           |
| `Stop` hook                               |  +                                          |  `OPENVIKING_WRITE_PATH_ASYNC=true` `hooks/hooks.json`  `Stop`          |


- [ README](https:
- [](https:
- [MCP ](../guides/06-mcp-integration.md)  MCP 
- [  CLI](../guides/03-deployment.md
