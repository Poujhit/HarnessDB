
OpenViking  [MCP (Model Context Protocol)](https:


1.  OpenViking`pip install openviking` 
2. [](01-configuration.md)
3. `openviking-server` [](03-deployment.md)

MCP  `http:


 OpenViking MCP

|  |  |
|------|----------|
| **Claude Code** | `type: http`  |
| **ChatGPT & Codex** |  MCP  |
| **Claude.ai / Claude Desktop** |  OAuth 2.1 [11-oauth](11-oauth.md) |
| **Manus** |  MCP  |
| **Trae** |  MCP  |


MCP  OpenViking REST API  API-Key  header 

- `X-Api-Key: <your-key>`
- `Authorization: Bearer <your-key>`

 localhost



 MCP  TraeManusCursor  `mcpServers` 

```json
{
  "mcpServers": {
    "openviking": {
      "url": "https://your-server.com/mcp",
      "headers": {
        "Authorization": "Bearer your-api-key-here"
      }
    }
  }
}
```

### Claude Code

Claude Code  `"type": "http"`

```bash
claude mcp add --transport http openviking \
  https://your-server.com/mcp \
  --header "Authorization: Bearer your-api-key-here"
```

 `.mcp.json` 

```json
{
  "mcpServers": {
    "openviking": {
      "type": "http",
      "url": "https://your-server.com/mcp",
      "headers": {
        "Authorization": "Bearer your-api-key-here"
      }
    }
  }
}
```

 `--scope user` 

### Claude.ai / Claude Desktop / ChatGPT / CursorOAuth

 OAuth 2.1 API KeyOpenViking  OAuth 2.1DCR + PKCE + opaque tokenSQLite  console  OTP 

** [OAuth 2.1 ](11-oauth.md)**

- device-flow authorize  6  console 
- HTTP HTTPS Caddy / nginx  docker-compose 
- Claude.ai / Claude Desktop / Cursor / ChatGPT 
- `OPENVIKING_PUBLIC_BASE_URL`  `oauth` 
- Token `ovat_` / `ovrt_` / `ovac_` 

>  [MCP-Key2OAuth](https:



OpenViking MCP  9 

|  |  |  |
|------|------|----------|
| `search` |  | `query`, `target_uri`(), `limit`, `min_score` |
| `read` |  `viking:
| `list` |  `viking:
| `store` |  | `messages``{role, content}`  |
| `add_resource` |  URL  | `path`, `description`() |
| `grep` |  `viking:
| `glob` |  glob  | `pattern`, `uri`() |
| `forget` |  `viking:
| `health` |  OpenViking  |  |



**** `openviking-server` 

**** 

```bash
curl http://localhost:1933/health
```


****  API 

****  MCP  API  OpenViking [](04-authentication.md)


- [MCP ](https://modelcontextprotocol.io/)
- [OpenViking ](01-configuration.md)
- [OpenViking ](03-deployment.md)
