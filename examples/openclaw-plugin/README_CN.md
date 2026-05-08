
OpenClaw  OpenViking RAG 


 **OpenClaw **

```
@openclaw/openviking
```

****  `clawhub install openviking`  `openviking` AgentSkill`skills/openviking` 

 **Agent ** agent  [INSTALL-AGENT.md](./INSTALL-AGENT.md)  `openclaw plugins install @openclaw/openviking`


 agent 

>  OpenViking  @openclaw/openviking `http:

Agent       


```bash
openclaw plugins install @openclaw/openviking
openclaw openviking setup --base-url http://my-server:1933 --api-key sk-xxx --json
openclaw gateway restart
openclaw openviking status --json
```

`setup`  context-engine slot 


@openclaw/openviking, openclaw openviking , openviking , OpenViking , install-openviking-memory


- [INSTALL-ZH.md](./INSTALL-ZH.md)
- English install guide: [INSTALL.md](./INSTALL.md)
- Agent [INSTALL-AGENT.md](./INSTALL-AGENT.md)

---


 [OpenViking](https:




- OpenClaw  agent runtimeprompt 
- OpenViking session archive summary 
- `examples/openclaw-plugin` "" OpenClaw 



- `context-engine` `assemble``afterTurn``compact`
- Hook  `session_start``session_end``before_reset`
- Tool  memory/archive  OpenViking resource  skill 
-  OpenViking 


![OpenClaw  OpenViking ](./images/openclaw-plugin-engine-overview.png)



- OpenClaw  agent 
-  HookContext EngineToolsRuntime Manager 
-  HTTP  `OpenVikingClient` client  `X-OpenViking-*` 








- `baseUrl`
- `apiKey`
- `agent_prefix`



### Canonical namespace policy


- `viking://user/memories`
- `viking://agent/memories`




































```text
/ov-import ./README.md --to viking://resources/openviking-readme --wait
/ov-import ./skills/install-openviking-memory --kind skill --wait
/memory-search "OpenViking install" --uri viking://resources/openviking-readme
/memory-search "memory install skill" --uri viking://agent/skills
```















```bash
openclaw openviking status --json
openclaw plugins list
openclaw config get plugins.entries.openviking.config
openclaw config get plugins.slots.contextEngine
```



```bash
openclaw logs --follow
```


```bash
cat ~/.openviking/data/log/openviking.log
```

### Web Console

```bash
python -m openviking.console.bootstrap --host 0.0.0.0 --port 8020 --openviking-url http://127.0.0.1:1933
```

### `ov tui`

```bash
ov tui
```


| --- | --- | --- |

---

