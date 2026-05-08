
## Context

****Claude.ai / Claude Desktop / ChatGPT  OAuth 2.1  MCP  [MCP-Key2OAuth](https:

1. ****   CF Worker + 2  KV namespace
2. ****  `@cloudflare/workers-oauth-provider` + KV  CF Workers CF 
3. ****   API Key Worker  Key 

**** OpenViking  OAuth 2.1MCP  API Key  UX

****

- ** `mcp.server.auth` SDK**SDK  RFC 6749 / 7591 / 8414 DCRauthorize token endpointmetadataPKCE S256 redirect_uri 
- **Token  opaque + SQLite JWT**Access / refresh / auth_code / OTP  `secrets.token_urlsafe()`  SHA-256  SQLite **OpenViking **
- ** redirect_uri ** SDK  strict-equal  code injection
- **Phase 1  device-flow  OTP **authorize page **** 6  console**** "console page " tab  RFC 8628 

---


```

                    OpenViking 1933                              
                                                                 
               
   mcp.server.auth        openviking.server.oauth            
   (SDK, )          ( + )                
               
   /.well-known/          /.well-known/                      
     oauth-auth-server      oauth-protected-                 
   /register (DCR)          resource (PRM 9728)              
   /authorize             /oauth/authorize/page              
   /token                 /oauth/authorize/page/             
   /revoke                  status ()                    
      /api/v1/auth/oauth-                
                             verify ()                 
                           /api/v1/auth/otp                   
                             (legacy push)                     
                                    
                                                                
             load_access_token()      DELETE/INSERT            
               
   auth.py                workspace/oauth.db                 
   resolve_identity        oauth_clients                     
    ovat_             oauth_codes (otp+code)            
   provider            oauth_refresh_tokens              
    ResolvedIdentity      oauth_access_tokens               
       oauth_pending_authorizations       
                              (display_code, verified, ...)     
                                     

                                 verify (Bearer)

                    OpenViking Console 8020                      
  Settings  "Authorize an MCP client"                       
   -  6  display_code   /console/api/v1/ov/auth/      
     oauth-verify (proxy  1933 /api/v1/auth/oauth-verify)       
   sessionStorage  API Key (key=ov_console_api_key)      

```

---



 `AuthMode.OAUTH`OAuth  `AuthMode.API_KEY`  `oauth.enabled = true` `Authorization: Bearer <token>`  OAuth 

-  token  `ovat_`    `provider.load_access_token()` **fail-closed** API Key 
-    APIKeyManager 

`ResolvedIdentity`  `from_oauth: bool` `get_request_context`  OAuth  ROOT-tenant-headers claims  account/user


OAuth token = API Key  REST  `/mcp`

- ****opaque token  `(account_id, user_id, role)`
- **** `(account, user)`    user  API Key  user  OAuth token `OAuthStore.revoke_user_tokens()`
- Phase 2  OAuth scope 


|  |  |  | TTL |  |
|---|---|---|---|---|
| access_token | `secrets.token_urlsafe(40)` | `ovat_` | 1h | SQLite (SHA-256 ) |
| refresh_token | `secrets.token_urlsafe(40)` | `ovrt_` | 30d | SQLite (SHA-256 ) |
| authorization_code | `secrets.token_urlsafe(40)` | `ovac_` | 5min | SQLite (SHA-256 ) |
| display_code () | 6 + |  | 10min | pending_authorizations |
| OTPlegacy push |  |  | 5min | oauth_codes |

 fast-path discriminator  `auth.py`  `ovat_`  bearer  DB  API Key 


 4 

1. `OPENVIKING_PUBLIC_BASE_URL`  override
2. `oauth.issuer` 
3. `X-Forwarded-Proto` + `X-Forwarded-Host`
4.  scheme + `Host` 

 localhost  (1)  (2) SDK  issuer  HTTPS loopback


 SDK  S256`plain` `code_verifier`  43128SDK  `TokenHandler` `/authorize`  `OAuthClientMetadata.validate_redirect_uri`  strict-equal`/token`  code injectionRFC 6749  SDK 


`/mcp`  `_IdentityASGIMiddleware` 
```
WWW-Authenticate: Bearer resource_metadata="https://<host>/.well-known/oauth-protected-resource"
```
URL  4  4 RFC 9728 

---


```
1.  https:
2. Claude POST /mcp  401 + WWW-Authenticate: Bearer resource_metadata="..."
3. Claude GET /.well-known/oauth-protected-resource       issuer
4. Claude GET /.well-known/oauth-authorization-server     endpoint        [SDK]
5. Claude POST /register {redirect_uris}                  client_id      [SDK]
6. Claude  /authorize  SDK    provider.authorize() 
   server  display_code (e.g. "AB3X7K") + pending  302  
   /oauth/authorize/page?pending=...                                          [SDKOV]
7. Page  "AB3X7K" +  https://my.ov/console
    JS  /oauth/authorize/page/status?pending=...
8.  console (sessionStorage )  Settings 
   "Authorize an MCP client"  AB3X7K   Authorize
9. Console JS POST /console/api/v1/ov/auth/oauth-verify {code, decision}
    proxy
   1933 POST /api/v1/auth/oauth-verify
    server  pending by display_code  mark verified,  caller 
10. Page  status=approved  response.redirect_url  auth_code
11. Page JS window.location.replace(redirect_url)  Claude  ?code=...&state=...
12. Claude POST /token (PKCE)  ovat_ + ovrt_                                [SDK]
13. Claude POST /mcp (Authorization: Bearer ovat_...)                    [SDKauth.py]
```

**** 7  page JS  `sessionStorage.ov_console_api_key`  console  +  "Quick authorize"  console    10 ****nginx  8020  1933 `/console/...`  8020`/...`  1933

---



|  |  |  |
|---|---|---|
| `openviking/server/oauth/storage.py` | SQLite 5  + CRUD + GC + verify/find_pending_by_display_code | ~620 |
| `openviking/server/oauth/provider.py` | `OAuthAuthorizationServerProvider` Protocol  SDK  `AuthorizationCode/RefreshToken/AccessToken`  `(account, user, role)``authorize()`  display_code | ~280 |
| `openviking/server/oauth/router.py` | PRMauthorize page (HTML+JS)page/status `/api/v1/auth/oauth-verify`legacy `/api/v1/auth/otp` | ~440 |
| `openviking/server/oauth/otp.py` | `generate_otp` / `hash_secret`stdlib | ~30 |
| `openviking_cli/utils/config/oauth_config.py` | `OAuthConfig` pydantic | ~70 |


|  |  |
|---|---|
| `openviking/server/auth.py` | `_try_resolve_oauth_token` `ovat_`  `provider.load_access_token`  `ResolvedIdentity(from_oauth=True)` |
| `openviking/server/identity.py` | `ResolvedIdentity.from_oauth: bool` |
| `openviking/server/mcp_endpoint.py` | 401  `WWW-Authenticate` `_scope_to_origin` 4  env |
| `openviking/server/app.py` | lifespan  `OAuthStore` + GC `create_app`  `mcp.server.auth.routes.create_auth_routes()`  SDK routes +  routerissuer  `OPENVIKING_PUBLIC_BASE_URL` env |
| `openviking_cli/utils/config/open_viking_config.py` |  `OAuthConfig` |
| `openviking/console/app.py` |  `POST /console/api/v1/ov/auth/otp`  `POST /console/api/v1/ov/auth/oauth-verify`  |
| `openviking/console/static/index.html` | Settings  "Authorize an MCP client" device flow  legacy "Get OTP"  |
| `openviking/console/static/app.js` |  handler verify keydown=Enter  |


- `openviking/server/oauth/jwt.py` HS256
- `tests/server/oauth/test_jwt.py`

---


|  |  |  |  |  |
|---|---|---|---|---|
| `/.well-known/oauth-authorization-server` | GET | SDK |  | RFC 8414 |
| `/.well-known/oauth-protected-resource` | GET | OpenViking |  | RFC 9728 issuer  bearer_methods |
| `/register` | POST | SDK |  | DCR (RFC 7591)SDK  client_id/secret `provider.register_client()` |
| `/authorize` | GET/POST | SDK  provider.authorize() |  | SDK  client + redirect_uri + PKCE `provider.authorize()`  display_code + pending_id 302  `/oauth/authorize/page?pending=...` |
| `/oauth/authorize/page` | GET | OpenViking |  |  display_code + console  +  quick-authorize  sessionStorage  API keyJS  status |
| `/oauth/authorize/page/status` | GET | OpenViking |  |  `{status: pending\|approved\|expired, redirect_url?}`status=approved  auth_code  pending |
| `/token` | POST | SDK | client auth | SDK  PKCE / redirect_uri / client `provider.exchange_authorization_code()`  `exchange_refresh_token()` |
| `/revoke` | POST | SDK | client auth | SDK  `provider.revoke_token()` |
| `POST /api/v1/auth/oauth-verify` | POST | OpenViking |  API Key`Depends(get_request_context)` |  `{code, decision: approve\|deny}`approve  caller  pendingdeny  pending |
| `POST /api/v1/auth/otp` | POST | OpenViking |  API Key | **legacy push flow** OTP  CLI/ |

---



|  |  |  |
|---|---|---|
| API + MCP + OAuth | `openviking-server [--host --port --config --workers]` | 1933 |
| Web Console | `python -m openviking.console.bootstrap [--host --port --openviking-url --write-enabled]` | 8020 |

> Console  `openviking-console` entry point `python -m`


|  |  |  |
|---|---|---|
|  | `ov.conf:storage.workspace` `./data` | `oauth.db`  `<workspace>/oauth.db` |
| OAuth  | `ov.conf:oauth.enabled = true` |  false OAuth  |
| Issuer URL | `OPENVIKING_PUBLIC_BASE_URL` env > `ov.conf:oauth.issuer` |  localhost  HTTPS |
| TTL | `ov.conf:oauth.{access,refresh,auth_code,otp}_ttl_seconds` |  1h / 30d / 5min / 5min |
| Console  | `--openviking-url` `http:


```nginx
server {
  listen 443 ssl;
  server_name my.ov;

  # 8020 console
  location /console {
    proxy_pass http://127.0.0.1:8020;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header X-Forwarded-Host  $host;
  }

  location / {
    proxy_pass http://127.0.0.1:1933;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header X-Forwarded-Host  $host;
  }
}
```

 console  OAuth page page "quick-authorize" `deploy/` 

---


- `OAuthConfig`  `OpenVikingConfig` disabled
- `OAuthStore` 5  + CRUD +  + revoke_user_tokens
- `oauth/otp.py` OTP 
- `app.py` lifespan  store + provider + GC

- `auth.py` `_try_resolve_oauth_token`  `ovat_`  OAuth 
- `ResolvedIdentity.from_oauth`  + `get_request_context`  ROOT-tenant 
- `mcp_endpoint.py` 401  `WWW-Authenticate`  4  origin 

- `OpenVikingOAuthProvider`8  Protocol 
-  authorize HTML  + display_code  + JS 
- `POST /api/v1/auth/oauth-verify`device flow 
- `POST /api/v1/auth/otp`legacy push flow
- `GET /.well-known/oauth-protected-resource`RFC 9728
- `app.py`  `create_auth_routes()`  SDK 

- console proxy  `oauth-verify` / `otp` 
- Settings  "Authorize an MCP client" device flow
- legacy "Get OTP"  details 
-  quick-authorize page JS  sessionStorage

- 4  origin  `_public_origin` (router)  `_scope_to_origin` (mcp_endpoint) 
- SDK issuer 

1. **Claude.ai / Claude Desktop / Cursor ** server benchmark 
2. **`deploy/nginx.conf.example`** +  quick-authorize 
3. **`openviking-console` entry point script** 8020  `openviking-console`

- OAuth scope `mcp` / `fs.read` / `fs.write` / `admin`
- GitHub / Google `identity_links` 
-  OTP SMTP 
- `ov otp` Rust CLI 

---


```bash
pytest tests/server/oauth/ -v
pytest tests/server/test_auth.py tests/server/test_mcp_endpoint.py -v
```

```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"redirect_uris":["http://127.0.0.1:9999/cb"],"client_name":"test","token_endpoint_auth_method":"none"}' \
  http://127.0.0.1:1933/register

# 2. PKCE
VERIFIER=$(openssl rand -base64 64 | tr -d '=+/' | head -c 64)
CHALLENGE=$(printf "%s" "$VERIFIER" | openssl dgst -sha256 -binary | basenc --base64url | tr -d '=')


curl -X POST -H "X-Api-Key: $ROOT_KEY" -H "Content-Type: application/json" \
  -d '{"code":"AB3X7K","decision":"approve"}' \
  http://127.0.0.1:1933/api/v1/auth/oauth-verify


curl -X POST -d "grant_type=authorization_code&code=ovac_...&client_id=...&code_verifier=$VERIFIER&redirect_uri=..." \
  http://127.0.0.1:1933/token
#  {"access_token":"ovat_...","refresh_token":"ovrt_...","expires_in":3600}

curl -X POST -H "Authorization: Bearer ovat_..." \
  http://127.0.0.1:1933/mcp -d '{"jsonrpc":"2.0","method":"tools/list","id":1}'
```

- `oauth.enabled=false``auth.py`  `oauth_provider is None`OAuth 
- `oauth.enabled=true``Authorization: Bearer <api_key>` `ovat_`  APIKeyManager

---


****
- `openviking/server/oauth/{provider,storage,router,otp,__init__}.py`
- `openviking_cli/utils/config/oauth_config.py`
- `tests/server/oauth/test_{storage,router,auth_integration,mcp_www_authenticate}.py`

****
- `openviking/server/auth.py``_try_resolve_oauth_token`
- `openviking/server/mcp_endpoint.py``WWW-Authenticate` + `_scope_to_origin`
- `openviking/server/identity.py``from_oauth` 
- `openviking/server/app.py`lifespan + `create_auth_routes` + env-aware issuer
- `openviking_cli/utils/config/open_viking_config.py` `OAuthConfig`
- `openviking/console/app.py`proxy `/auth/otp`, `/auth/oauth-verify`
- `openviking/console/static/{index.html,app.js}`device flow  +  quick-authorize

****
- `openviking/server/identity.py:AuthMode/Role/ResolvedIdentity`
- `openviking_cli/utils/config/storage_config.py:StorageConfig.workspace`
- `mcp.server.auth.*` SDK

---


|  |  |
|---|---|
|  `issuer` HTTPS  | `OPENVIKING_PUBLIC_BASE_URL` env  `oauth.issuer`  localhost  |
|  quick-authorize  |  sessionStorage** "Authorize" ** |
| display_code  | 6   32  = ~1B TTL 10minpending  IP  |
| Refresh token  | `store.revoke_user_tokens(account, user)`  user  OAuth state |
| Token  =  REST API |  Phase 1 Phase 2  scope  |
| API Key   OAuth token  |  `(account, user)` user  `revoke_user_tokens` cascade |
| Console  OAuth page  |  nginx "console  OTPpage " |
