
OpenViking  OAuth 2.1 OAuth    MCP
Claude.ai / Claude Desktop / ChatGPT / Cursor
 DCRauthorize
tokenmetadata `mcp.server.auth` SDK  OAuth 2.1
 MCP  OAuth 


> **** HTTPSOAuth 2.1 MCP SDK localhost  issuer
> ** HTTPS**[](12-public-access.md)
> Caddy  nginx  HTTPS

1. ** HTTPS**  [](12-public-access.md)
   `https://ov.your-domain.com`Caddy + `.env` + `docker compose up`

2. ** `~/.openviking/ov.conf`  OAuth**

   ```json
   { "oauth": { "enabled": true } }
   ```

3. ****`docker compose restart openviking`

4. **** Claude.ai  Connectors  Add  
   `https:
    `https:
   Settings  "Authorize an MCP client"   Authorize
   Claude.ai

 HTTPS 
 curl 

---


 MCP  OAuth 2.1 API Key
[MCP-Key2OAuth](https://github.com/t0saki/MCP-Key2OAuth) Cloudflare Worker
 OAuth  API Key bearer

- CF Worker + 2  KV namespace
-  API Key 
-  API Key 

API Key OAuth 

---


OpenViking  **device-flow ** OTP  RFC 8628
"console   page " push MCP 


```
1.  MCP   POST /mcp                                        401 + WWW-Authenticate
2.  MCP   GET  /.well-known/oauth-protected-resource      (RFC 9728)
3.  MCP   GET  /.well-known/oauth-authorization-server    (RFC 8414)
4.  MCP   POST /register                                   (RFC 7591)
5.  MCP   GET  /authorize?...                             ()
6.           /oauth/authorize/page?pending=...
                     6  "AB3X7K"
7.         OpenViking Web Console
               Settings  "Authorize an MCP client"   AB3X7K   Authorize
8.       pending  verified console 
              account / user / role
9.         /oauth/authorize/page/status "approved"
               MCP  redirect_uri  auth code
10. MCP  POST /token (PKCE S256)                           access_token (ovat_...)
                                                                  + refresh_token (ovrt_...)
11. MCP  POST /mcp (Authorization: Bearer ovat_...)         
```

6  authorize ** console **
""

 console  OAuth page  console
session "Quick authorize"   ****

"push " OTP  `POST /api/v1/auth/otp`  CLI 
console  "Generate OTP" 

---


 OAuth  `127.0.0.1` MCP SDK 
`http:
Claude.ai / Claude Desktop ** HTTPS**
 [MCP Inspector](https://github.com/modelcontextprotocol/inspector)


1. ** `~/.openviking/ov.conf`  OAuth**

   ```json
   {
     "oauth": {
       "enabled": true
     }
   }
   ```

2. ****

   ```bash
   docker compose up -d
   ```

    Docker

   ```bash
   openviking-server
   python -m openviking.console.bootstrap --write-enabled
   ```

3. ** console** <http:
   `:8020/console` API Key  Settings   Save"Authorize an MCP
   client" 

4. ** MCP ** MCP Inspector
   `http:
   authorize  6  console    Authorize  
   token

 Claude.ai / Claude Desktop [](12-public-access.md)

---


OAuth 2.1  localhost  issuer ** HTTPS**
[](12-public-access.md) Caddynginxdocker compose
CDN 

1. [   HTTPS](12-public-access.md
    `https:
2.  OAuth`ov.conf`  `{ "oauth": { "enabled": true } }`
3. `docker compose restart openviking`
4.  `.env`  `OPENVIKING_PUBLIC_BASE_URL=https://your-domain.com`
    OAuth  `WWW-Authenticate`  issuer

HTTPS + OAuth 

---


### Claude.ai (Web)

1. Settings  Connectors  **Add connector**
2.  `https:
3. Claude  6 
4.  <https:
5.  Settings  "Authorize an MCP client"    **Authorize**
6.  Claudetoken 

### Claude Desktop / Claude Code

Claude Desktop Claude Code  API Key 

```bash
claude mcp add --transport http openviking https://my.ov/mcp \
  --header "Authorization: Bearer <api-key>"
```

 Claude Code  OAuth Claude.ai 

### ChatGPT (Codex / Plus / Enterprise)

Settings  Beta features  Custom Connectors MCP URLChatGPT 
`/.well-known/...`  OAuth  authorize  token 

### Cursor

Cursor  401 + `WWW-Authenticate: Bearer resource_metadata=...` 
 OAuth  Cursor  MCP  URL 

---


 MCP 

```bash
curl -X POST -H "Content-Type: application/json" \
     -d '{"redirect_uris":["http://127.0.0.1:9999/cb"],"client_name":"test","token_endpoint_auth_method":"none"}' \
     https://my.ov/register
#  {"client_id":"...", ...}

VERIFIER=$(openssl rand -base64 64 | tr -d '=+/' | head -c 64)
CHALLENGE=$(printf "%s" "$VERIFIER" | openssl dgst -sha256 -binary | basenc --base64url | tr -d '=')

echo "https://my.ov/authorize?response_type=code&client_id=$CID&redirect_uri=http://127.0.0.1:9999/cb&code_challenge=$CHALLENGE&code_challenge_method=S256&state=xyz"

curl -X POST -H "X-Api-Key: $API_KEY" -H "Content-Type: application/json" \
     -d '{"code":"AB3X7K","decision":"approve"}' \
     https://my.ov/api/v1/auth/oauth-verify


curl -X POST \
     -d "grant_type=authorization_code&code=ovac_...&client_id=$CID&code_verifier=$VERIFIER&redirect_uri=http://127.0.0.1:9999/cb" \
     https://my.ov/token
#  {"access_token":"ovat_...","refresh_token":"ovrt_...","expires_in":3600}

curl -X POST -H "Authorization: Bearer ovat_..." \
     -d '{"jsonrpc":"2.0","method":"tools/list","id":1}' \
     https://my.ov/mcp
```

---


`ov.conf` 

```jsonc
{
  "oauth": {
    "enabled": false,
    "issuer": null,
    "access_token_ttl_seconds": 3600,
    "refresh_token_ttl_seconds": 2592000,
    "auth_code_ttl_seconds": 300,
    "otp_ttl_seconds": 300,
    "db_filename": "oauth.db"
  }
}
```



|  |  |
|---|---|
| `OPENVIKING_PUBLIC_BASE_URL` |  origin override issuer / PRM / `WWW-Authenticate` |
| `OPENVIKING_CONFIG_FILE` | `ov.conf`  `--config` |

---


| Token |  |  | TTL |  |
|---|---|---|---|---|
| Access token | `secrets.token_urlsafe(40)` | `ovat_` | 1  | SQLite (SHA-256 ) |
| Refresh token | `secrets.token_urlsafe(40)` | `ovrt_` | 30  | SQLite (SHA-256 ) |
| Authorization code | `secrets.token_urlsafe(40)` | `ovac_` | 5  | SQLite (SHA-256 ) |
| Display code | 6  O/0/I/1 |  | 10  | SQLite (`oauth_pending_authorizations`) |

 token  opaque JWT****
 SHA-256  SQLite token  `UPDATE`


 token  `(account_id, user_id, role)` OAuth
token  =  API Key ****


 token  API Key  SHA-256  OAuth bearer
 key 

- ****  API Key`regenerate_key` OAuth
  access / refresh token  bearer 
  401
- **** `remove_user` `None` OAuth
  token 
- **ROOT** key  **trusted-mode**  OAuth per-user
  key `/api/v1/auth/otp`  `/api/v1/auth/oauth-verify` 
  400 

 `sha256(stored_key_value)`API Key  key
 SHA-256 Argon2id  SHA-256 stored
/

---



Claude.ai  GET `/.well-known/oauth-protected-resource`
404OAuth 

```bash
curl -i https://my.ov/.well-known/oauth-protected-resource
```

 `authorization_servers`  JSON 404
`oauth.enabled = false` `/.well-known/...`  1933

### "Issuer URL must be HTTPS"

MCP SDK  `127.0.0.1` / `localhost`  `http:

-  `OPENVIKING_PUBLIC_BASE_URL=https://my.ov`
-  `ov.conf`  `oauth.issuer`  `https://...`
-  `http://127.0.0.1:1933`


 6 ****console 
 `O``0``I``1`


Refresh token  refresh  refresh ****
 bug token RFC 9700 4.14
 authorize 


 `app.state`  `oauth_provider`   
`oauth.enabled = true`

```bash
curl -i https://my.ov/mcp -d '{}' -H 'Content-Type: application/json' | grep -i www-authenticate
```

---


- [](12-public-access.md)  HTTPSCaddynginxdocker compose
- [MCP   Authorization](https://modelcontextprotocol.io/specification/2025-03-26/server/authorization)
- [RFC 8414  OAuth 2.0 Authorization Server Metadata](https://datatracker.ietf.org/doc/html/rfc8414)
- [RFC 9728  OAuth 2.0 Protected Resource Metadata](https://datatracker.ietf.org/doc/html/rfc9728)
- [RFC 7591  Dynamic Client Registration](https://datatracker.ietf.org/doc/html/rfc7591)
- [RFC 7636  PKCE](https://datatracker.ietf.org/doc/html/rfc7636)
- [OpenViking MCP ](06-mcp-integration.md)
