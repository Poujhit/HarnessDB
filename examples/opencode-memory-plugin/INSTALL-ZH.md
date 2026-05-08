
 OpenViking  OpenCode  OpenViking Session 

 OpenCode 

- `memsearch`
- `memread`
- `membrowse`
- `memcommit`

---


 OpenCode  tool  OpenViking  Agent 



- Agent  `memsearch``memread``membrowse``memcommit` 
-  Agent OpenViking 
-  OpenCode session  OpenViking session

 memory 

---




-  OpenCode
-  OpenViking HTTP Server
-  OpenViking API Key

 OpenViking 

```bash
openviking-server --config ~/.openviking/ov.conf
```



```bash
curl http://localhost:1933/health
```

---


OpenCode 

```bash
~/.config/opencode/plugins
```


```bash
mkdir -p ~/.config/opencode/plugins
```


 OpenViking 

```bash
cp examples/opencode-memory-plugin/openviking-memory.ts ~/.config/opencode/plugins/openviking-memory.ts
cp examples/opencode-memory-plugin/openviking-config.example.json ~/.config/opencode/plugins/openviking-config.json
cp examples/opencode-memory-plugin/.gitignore ~/.config/opencode/plugins/.gitignore
```



```text
~/.config/opencode/plugins/
 .gitignore
 openviking-config.json
 openviking-memory.ts
```




```bash
~/.config/opencode/plugins/openviking-config.json
```



```json
{
  "endpoint": "http://localhost:1933",
  "apiKey": "",
  "enabled": true,
  "timeoutMs": 30000,
  "autoCommit": {
    "enabled": true,
    "intervalMinutes": 10
  }
}
```



- `endpoint`: OpenViking 
- `apiKey`: 
- `enabled`: 
- `timeoutMs`: 
- `autoCommit.intervalMinutes`:  session 


 `~/.config/opencode/opencode.json`

 OpenCode  `~/.config/opencode/plugins/`  `*.ts` / `*.js` `openviking-memory.ts` 


 key 

```bash
export OPENVIKING_API_KEY="your-api-key-here"
```

 `zsh` `~/.zshrc`

```bash
echo 'export OPENVIKING_API_KEY="your-api-key-here"' >> ~/.zshrc
source ~/.zshrc
```

---


 OpenCode 



-  OpenViking  health check
-  OpenCode session  OpenViking session
-  assistant  OpenViking
-  `commit`



```text
 memsearch 
```



```text
 memcommit
```

---




- `~/.config/opencode/plugins/openviking-config.json`
- `~/.config/opencode/plugins/openviking-memory.log`
- `~/.config/opencode/plugins/openviking-session-map.json`

 `.gitignore` 

 `openviking-memory.ts` 

---





```bash
ls ~/.config/opencode/plugins/
```



- `openviking-memory.ts`
- `openviking-config.json`

### 2. `Authentication failed`

 API Key 

- `OPENVIKING_API_KEY` 
- 
- `endpoint`  OpenViking 

### 3. `Service unavailable`

 OpenViking 

```bash
curl http://localhost:1933/health
```



```bash
openviking-server --config ~/.openviking/ov.conf
```


 commit task 



- OpenViking 
- 
- `openviking-memory.log`  task failure




- OpenViking  `vlm`  `embedding` 
-  memory 

---


- [README.md](./README.md): English overview
- [openviking-memory.ts](./openviking-memory.ts): plugin implementation
- [openviking-config.example.json](./openviking-config.example.json): config template
