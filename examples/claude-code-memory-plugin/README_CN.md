# OpenViking Memory Plugin for Claude Code

 Claude Code  [OpenViking](https:

>  Claude Code  marketplace 



```bash
bash <(curl -fsSL https://raw.githubusercontent.com/volcengine/OpenViking/main/examples/claude-code-memory-plugin/setup-helper/install.sh)
```

 macOS  Linux****** OpenViking Cloud**`https:





[](../../docs/zh/getting-started/02-quickstart.md)  API key `1933`



```bash
curl http://localhost:1933/health
```


 `~/.openviking/ovcli.conf` `ov` CLI 

```json
{
  "url": "https://your-openviking-server.example.com",
  "api_key": "<your-api-key>",
  "account": "my-team",
  "user": "alice",
  "agent_id": "claude-code"
}
```

`http:

 `ov.conf` [](


 `examples/.claude-plugin/marketplace.json`  marketplace  OpenViking 

```bash
claude plugin marketplace add "$(pwd)/examples"
claude plugin install claude-code-memory-plugin@openviking-plugins-local
```

>  user scope  ** `--scope user`** Claude Code 2.0.x 2.0.76 flag  `--scope`  local scope `claude plugin enable claude-code-memory-plugin@openviking-plugins-local
>
> marketplace  Claude Code , `scripts/``hooks/` hook , /  / , `git checkout` , marketplace 


`claude plugin`  Claude Code 2.02025-10 `claude mcp add`  hooks 

```bash
PLUGIN_DIR="$(pwd)/examples/claude-code-memory-plugin"

claude mcp remove openviking -s user 2>/dev/null
claude mcp add --scope user --transport http openviking \
  '${OPENVIKING_URL:-http://127.0.0.1:1933}/mcp' \
  --header 'Authorization: Bearer ${OPENVIKING_API_KEY:-}' \
  --header 'X-OpenViking-Account: ${OPENVIKING_ACCOUNT:-}' \
  --header 'X-OpenViking-User: ${OPENVIKING_USER:-}' \
  --header 'X-OpenViking-Agent: ${OPENVIKING_AGENT_ID:-}'

mkdir -p ~/.claude && [ -f ~/.claude/settings.json ] || echo '{}' > ~/.claude/settings.json
cp -p ~/.claude/settings.json ~/.claude/settings.json.bak.$(date +%s)
sed "s|\${CLAUDE_PLUGIN_ROOT}|$PLUGIN_DIR|g" "$PLUGIN_DIR/hooks/hooks.json" > /tmp/ov-hooks.json
jq --slurpfile h /tmp/ov-hooks.json '.hooks = ((.hooks // {}) * $h[0].hooks)' \
  ~/.claude/settings.json > /tmp/ov-settings.json
jq -e . /tmp/ov-settings.json >/dev/null && mv /tmp/ov-settings.json ~/.claude/settings.json
rm -f /tmp/ov-hooks.json
```

`claude mcp add` **** `${VAR}`   Claude Code  MCP server  shell wrapper  shell  `~/.claude/settings.json` 


```bash
claude
```

 `OPENVIKING_DEBUG=1`  `~/.openviking/logs/cc-hooks.log`


 hook  `ovcli.conf` / `ov.conf`** MCP **Claude Code  `.mcp.json`  `${VAR}`  MCP URL 

****

```
 OpenViking 
  (127.0.0.1, )
       .mcp.json 
 
        shell rc  function 
```

** function  `claude` `ovcli.conf`  env**

```bash
claude() {
  local _ov_conf="${OPENVIKING_CLI_CONFIG_FILE:-$HOME/.openviking/ovcli.conf}"
  if [ -f "$_ov_conf" ] && command -v jq >/dev/null 2>&1; then
    local _ov_url _ov_key
    _ov_url=$(jq -r '.url // empty'     "$_ov_conf" 2>/dev/null)
    _ov_key=$(jq -r '.api_key // empty' "$_ov_conf" 2>/dev/null)
    OPENVIKING_URL="${OPENVIKING_URL:-$_ov_url}" \
    OPENVIKING_API_KEY="${OPENVIKING_API_KEY:-$_ov_key}" \
      command claude "$@"
  else
    command claude "$@"
  fi
}
```

 source rc`source ~/.zshrc`bash  `source ~/.bashrc` `claude``/mcp`  URL 

> ** function  `export`**  export  API Key  shell npm  dump`/proc/<pid>/environ`  `claude` 
>
>  `ovcli.conf` [  CLI ](../../docs/zh/guides/03-deployment.md

** function **

- ** `.mcp.json`**
- ** `.mcp.json`  `~/.claude.json`  MCP ** [MCP ](../../docs/zh/guides/06-mcp-integration.md)

****hookauto-recallauto-capture Node  MCP `search``read``store` `http:





1. ****`OPENVIKING_*`
2. **`ovcli.conf`**  CLI `~/.openviking/ovcli.conf`  `OPENVIKING_CLI_CONFIG_FILE``url``api_key``account``user``agent_id`
3. **`ov.conf`**  `~/.openviking/ov.conf`  `OPENVIKING_CONFIG_FILE` `server.url``server.root_api_key` `claude_code`  [ `claude_code` ](
4. ****`http:

>  ** hooks**  `scripts/config.mjs` hook **** MCP  [ MCP](


 env vars  /  hook  shell rcMCP  hook


|                                           |                                                                 |
|--------------------------------------------------|--------------------------------------------------------------------|
| `OPENVIKING_URL` / `OPENVIKING_BASE_URL`         |  URL `https://remote.example.com`                  |
| `OPENVIKING_API_KEY` / `OPENVIKING_BEARER_TOKEN` | API key `Authorization: Bearer <key>`                      |
| `OPENVIKING_ACCOUNT`                             |  account`X-OpenViking-Account`                         |
| `OPENVIKING_USER`                                |  user`X-OpenViking-User`                               |
| `OPENVIKING_AGENT_ID`                            | Agent  `claude-code``X-OpenViking-Agent`            |


|                                 |         |                                                                 |
|----------------------------------------|---------------|--------------------------------------------------------------------|
| `OPENVIKING_AUTO_RECALL`               | `true`        |                                                    |
| `OPENVIKING_RECALL_LIMIT`              | `6`           |                                              |
| `OPENVIKING_RECALL_TOKEN_BUDGET`       | `2000`        |  token  URI hint                  |
| `OPENVIKING_RECALL_MAX_CONTENT_CHARS`  | `500`         |                                                |
| `OPENVIKING_RECALL_PREFER_ABSTRACT`    | `true`        |  abstract  abstract  body                        |
| `OPENVIKING_SCORE_THRESHOLD`           | `0.35`        | 01                                               |
| `OPENVIKING_MIN_QUERY_LENGTH`          | `3`           |  query                                         |
| `OPENVIKING_LOG_RANKING_DETAILS`       | `false`       |                                            |


|                                 |         |                                                                 |
|----------------------------------------|---------------|--------------------------------------------------------------------|
| `OPENVIKING_AUTO_CAPTURE`              | `true`        |  gate  hookPreCompact / SessionEnd / SubagentStop |
| `OPENVIKING_CAPTURE_MODE`              | `semantic`    | `semantic` `keyword`                   |
| `OPENVIKING_CAPTURE_MAX_LENGTH`        | `24000`       |  sanitized                                 |
| `OPENVIKING_CAPTURE_ASSISTANT_TURNS`   | `true`        |  assistant ( + tool /) `0`    |
| `OPENVIKING_COMMIT_TOKEN_THRESHOLD`    | `20000`       | client-driven commit  pending-token                          |
| `OPENVIKING_RESUME_CONTEXT_BUDGET`     | `32000`       | resume  archive overview  token                        |


|                                 |         |                                                                 |
|----------------------------------------|---------------|--------------------------------------------------------------------|
| `OPENVIKING_TIMEOUT_MS`                | `15000`       |  +  HTTP ms                                    |
| `OPENVIKING_CAPTURE_TIMEOUT_MS`        | `30000`       |  HTTP  `Stop` hook                       |
| `OPENVIKING_WRITE_PATH_ASYNC`          | `true`        |  hook detach  worker CC  commit RTT            |
| `OPENVIKING_BYPASS_SESSION`            | `false`       | `1`/`true`= hook                       |
| `OPENVIKING_BYPASS_SESSION_PATTERNS`   | `""`          | CSV  glob  `session_id`  `cwd`                       |
| `OPENVIKING_MEMORY_ENABLED`            | (auto)        | `0`/`false`/`no`=`1`/`true`/`yes`=               |
| `OPENVIKING_DEBUG`                     | `false`       | `1`/`true`= `~/.openviking/logs/cc-hooks.log`  debug     |
| `OPENVIKING_DEBUG_LOG`                 | `~/.openviking/logs/cc-hooks.log` |                                   |
| `OPENVIKING_CONFIG_FILE`               | `~/.openviking/ov.conf`           |  `ov.conf`                           |
| `OPENVIKING_CLI_CONFIG_FILE`           | `~/.openviking/ovcli.conf`        |  `ovcli.conf`                        |



```bash
OPENVIKING_MEMORY_ENABLED=1 \
OPENVIKING_URL=https://openviking.example.com \
OPENVIKING_API_KEY=sk-xxx \
OPENVIKING_ACCOUNT=my-team \
OPENVIKING_USER=alice \
OPENVIKING_RECALL_LIMIT=8 \
claude
```


1. **`OPENVIKING_MEMORY_ENABLED` **  `0`/`false`/`no` `1`/`true`/`yes` 
2. **`ov.conf`  `claude_code.enabled`**  `false` 
3. ****  `ov.conf`  `ovcli.conf` ****hook 


 `/tmp` PoC  Claude Code 

```bash
export OPENVIKING_BYPASS_SESSION_PATTERNS='/tmp/**,**/scratch/**,/Users/me/Dev/throwaway/*'

OPENVIKING_BYPASS_SESSION=1 claude
```

bypass  hook  OpenViking


 `~/.openviking/ov.conf`  `claude_code`  env var  camelCase `OPENVIKING_RECALL_LIMIT`  `claude_code.recallLimit``OPENVIKING_BYPASS_SESSION_PATTERNS`  `claude_code.bypassSessionPatterns` JSON env vars  env vars + shell rc


`hooks/hooks.json` 

| Hook                |    |                                                                                           |
|---------------------|--------|----------------------------------------------------------------------------------------------|
| `SessionStart`      | `120s` |  resume / compact  archive overview                                |
| `UserPromptSubmit`  | `8s`   | prompt  hook                                                   |
| `Stop`              | `45s`  |  transcript +  turnasync detach  0                          |
| `PreCompact`        | `30s`  |  commitCC  transcript                                                        |
| `SessionEnd`        | `30s`  |  commitasync detach                                                                    |
| `SubagentStart`     | `10s`  |  state                                                                     |
| `SubagentStop`      | `45s`  |  agent transcript  commitasync detach                                                |

`claude_code.captureTimeoutMs`  `Stop` hook  state


 Claude Code  OpenViking  `~/.claude/settings.json`CC  manifest  `statusLine` 



```text
OV    6 mem (0.92)  50ms               6  0.92
OV  slow                                   1s 
OV  offline                               
OV  bypass                                 OPENVIKING_BYPASS_SESSION*
OV    573/20k  2 arch                   +  session  2 
OV    resumed  +3 today               session  3 
```

 +  recipe statusline  [`STATUSLINE.md`](./STATUSLINE.md)



- `auto-recall.mjs` / `auto-capture.mjs` / `session-start.mjs`  `~/.openviking/state/{last-recall,last-capture,last-session-event,daily-stats}.json`
- `scripts/statusline.mjs`  5  `GET /health`
-  1s  CC session 

 / 

- `OPENVIKING_STATUSLINE=off` 
- `NO_COLOR=1`  TTY  ANSI 
- `jq 'del(.statusLine)' ~/.claude/settings.json > t && mv t ~/.claude/settings.json`
-  statusline /  /  compose


 `claude_code.debug: true`  `OPENVIKING_DEBUG=1`hook  `~/.openviking/logs/cc-hooks.log`

- `auto-recall`  +  `ranking_summary`
-  `claude_code.logRankingDetails`  `true`
-  `scripts/debug-recall.mjs` / `scripts/debug-capture.mjs`  hook 


|                                          |                                                   |                                                                                        |
|----------------------------------------------|------------------------------------------------------|-----------------------------------------------------------------------------------------------|
|                                     |  `ov.conf` / `ovcli.conf`                       |  `OPENVIKING_MEMORY_ENABLED=1`  URL/API_KEY                        |
| Hook                            | OpenViking  / URL                       | `curl http:
|  0                         | `ov.conf`  embedding/extraction             |  `embedding` / `vlm`                                                     |
| MCP  `127.0.0.1`        | `.mcp.json`  `${VAR}` ovcli.conf          |  [ MCP](
|  401 / 403                            | API key / account / user                       |  `OPENVIKING_API_KEY``OPENVIKING_ACCOUNT``OPENVIKING_USER` `ov.conf`     |
| `Stop` hook                               |  +                                  |  `writePathAsync: true` `hooks/hooks.json`  `Stop`                |
|  OV                       |                     | `auto-capture`  `<openviking-context>`                      |
|                                       | `logRankingDetails: true`                         |  `false` `debug-recall.mjs` / `debug-capture.mjs`                                  |


Claude Code  `MEMORY.md` ****

|      |  `MEMORY.md`            | OpenViking                                 |
|----------|-----------------------------|-----------------------------------------------|
|      |  markdown               |  +                         |
|      |             |  +  + token                 |
|      |                       |  agent                       |
|      | ~200      |                            |
|      |                     | LLM  /  /                |
|  agent |                     |  session +  agent namespace          |

---


```

                      Claude Code                           
                                                            
  SessionStart   UserPromptSubmit   Stop   PreCompact       
  SessionEnd     SubagentStart      SubagentStop            

                                              
                      
          hook  (.mjs)                        
           transcript +                    
           OV HTTP API                            OpenViking  
                             Server      
                                                      (Python)    
                                     
                         MCP tools (HTTP /mcp)                    
                         search / read / store /                 
                                                
        OV session                    
        context inject                                
```

 MCP server TypeScript  npm Hook  HTTP  OpenViking  `.mjs` MCP  OpenViking  `/mcp` endpoint

 OpenViking session Claude Code OV session ID  `cc-<sha256(cc_session_id)>` resume / compact /  hook  sessionOV  `auto_commit_threshold` 


| Hook                  |                               |                                                                                               |
|-----------------------|--------------------------------------|--------------------------------------------------------------------------------------------------|
| `UserPromptSubmit`    |                           |  OV     token  `<openviking-context>`                                       |
| `Stop`                | Claude                    |  transcript   OV session  pending tokens  commit                  |
| `SessionStart`        |  / resume / compact       | `resume`/`compact`  archive overview                                               |
| `PreCompact`          | Claude Code  transcript       |  CC  transcript  pending                                                   |
| `SessionEnd`          | Claude Code                   |  commit                                                                                  |
| `SubagentStart`       |  session  Task  agent |  agent  OV session ID start state                                              |
| `SubagentStop`        |  agent                          |  agent transcript   session agent  header commit                       |


`Stop``SessionEnd``SubagentStop`  detach-worker  hook drain stdin stdout  `{decision:"approve"}`  Claude Code spawn  detached  HTTP commit OV`PreCompact`  Claude Code  transcript

 `claude_code.writePathAsync`  `false`


`auto-capture`  turn  OV  `<openviking-context>``<system-reminder>``<relevant-memories>``[Subagent Context]` "" OV


 `.mcp.json`  OpenViking  HTTP MCP endpoint `/mcp` 9  Claude 

|            |                                                 |
|----------------|----------------------------------------------------|
| `search`       |  memories / resources / skills         |
| `read`         |  `viking:
| `list`         |  `viking:
| `store`        |                      |
| `add_resource` |  / URL                            |
| `grep`         |  `viking:
| `glob`         |  glob                                |
| `forget`       |  `viking://` URI                           |
| `health`       |  OpenViking                            |

 [MCP ](../../docs/zh/guides/06-mcp-integration.md)


```
claude-code-memory-plugin/
 .claude-plugin/
    plugin.json          # plugin manifest
 hooks/
    hooks.json
 scripts/
    config.mjs
    debug-log.mjs
    auto-recall.mjs      # UserPromptSubmit
    auto-capture.mjs     # Stop
    session-start.mjs    # SessionStart
    session-end.mjs      # SessionEnd
    pre-compact.mjs      # PreCompact
    subagent-start.mjs   # SubagentStart
    subagent-stop.mjs    # SubagentStop
    debug-recall.mjs
    debug-capture.mjs
    lib/
        ov-session.mjs
        async-writer.mjs
 .mcp.json
 package.json
 README.md
```

## License

Apache-2.0   [OpenViking](https://github.com/volcengine/OpenViking)
