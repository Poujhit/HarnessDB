
OpenCode  OpenViking  OpenViking

[INSTALL-ZH.md](./INSTALL-ZH.md)


 OpenCode  OpenViking agent



- agent
- OpenViking 
-  OpenViking  OpenCode  `memcommit` 

 OpenCode 


-  OpenCode agent
  - `memsearch`
  - `memread`
  - `membrowse`
  - `memcommit`
-  OpenCode  OpenViking 
-  OpenViking
-  `commit` 
- 




- `openviking-memory.ts`OpenCode 
- `openviking-config.example.json`
- `.gitignore`


- OpenCode
- OpenViking HTTP 
-  OpenViking API 



```bash
openviking-server --config ~/.openviking/ov.conf
```


OpenCode 

```bash
~/.config/opencode/plugins
```



```bash
mkdir -p ~/.config/opencode/plugins
cp examples/opencode-memory-plugin/openviking-memory.ts ~/.config/opencode/plugins/openviking-memory.ts
cp examples/opencode-memory-plugin/openviking-config.example.json ~/.config/opencode/plugins/openviking-config.json
cp examples/opencode-memory-plugin/.gitignore ~/.config/opencode/plugins/.gitignore
```

 `~/.config/opencode/plugins/openviking-config.json`

OpenCode  `~/.config/opencode/plugins`  `*.ts`  `*.js`  `~/.config/opencode/opencode.json`  `plugin` 



 API 

```bash
export OPENVIKING_API_KEY="your-api-key-here"
export OPENVIKING_ACCOUNT="default"
export OPENVIKING_USER="opencode"
```




```json
{
  "endpoint": "http://localhost:1933",
  "apiKey": "",
  "account": "default",
  "user": "opencode",
  "enabled": true,
  "timeoutMs": 30000,
  "autoCommit": {
    "enabled": true,
    "intervalMinutes": 10
  }
}
```

`account`  `user`  `X-OpenViking-Account`  `X-OpenViking-User`  API 

 `OPENVIKING_API_KEY``OPENVIKING_ACCOUNT`  `OPENVIKING_USER` 




- `openviking-config.json`
- `openviking-memory.log`
- `openviking-session-map.json`




### `memsearch`





- `query`
- `target_uri?` URI  `viking://user/memories/`
- `mode?``auto | fast | deep`
- `limit?`
- `score_threshold?`

### `memread`

 `viking:



- `uri` URI
- `level?``auto | abstract | overview | read`

### `membrowse`

 OpenViking 



- `uri` URI
- `view?``list | tree | stat`
- `recursive?` `view: "list"`
- `simple?` `view: "list"`

### `memcommit`





- `session_id?` OpenViking  ID

 `task_id` `memories_extracted`  `archived`




```typescript
const results = await memsearch({
  query: "user coding preferences",
  target_uri: "viking://user/memories/",
  mode: "auto"
})

const content = await memread({
  uri: results[0].uri,
  level: "auto"
})
```



```typescript
const tree = await membrowse({
  uri: "viking://resources/",
  view: "tree"
})
```



```typescript
const result = await memcommit({})
```


-  OpenCode  `*.ts` 
- 
-  OpenViking /


-  `~/.config/opencode/plugins/openviking-memory.ts`
-  `openviking-server` 
-  `OPENVIKING_API_KEY`  `openviking-config.json`
-  OpenViking  `vlm`  `embedding` 
