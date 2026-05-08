
**Author:** OpenViking Team
**Status:** Draft
**Date:** 2026-04-29

---


 Vikingbot feedback observability Phase 1  `openviking-server

 Phase 1 

1. OpenAPI  `response_id`
2. session JSONL  assistant message  `response_id`
3. Langfuse  generation / tool span metadata  `response_id`
4. `response_completed`  channel  OpenAPI 

---




```bash
openviking-server --with-bot
```



- OpenViking Server  `1933`
-  `vikingbot gateway`
- Bot API  OpenViking Server  `/bot/v1`

 HTTP 

- `http://127.0.0.1:1933/bot/v1`

 `vikingbot gateway` 

---




1. OpenViking  `--with-bot`
2. bot 
3.  Langfuse `bot-langfuse`  `ov.conf`  Langfuse

Langfuse 

```json
{
  "bot": {
    "langfuse": {
      "enabled": true,
      "secret_key": "your-secret-key",
      "public_key": "your-public-key",
      "base_url": "http://localhost:3000"
    }
  }
}
```



```bash
openviking-server --with-bot
```

---




```bash
openviking-server --with-bot
```



```text
Bot API proxy enabled, forwarding to http://127.0.0.1:18790
Starting vikingbot gateway...
Vikingbot gateway started (PID: ...)
OpenViking HTTP Server is running on 127.0.0.1:1933
```



---



 Bot API 

```bash
curl -sS http://127.0.0.1:1933/bot/v1/health
```

 HTTP 200

 `--with-bot`  bot gateway 




```bash
curl -sS -X POST "http://127.0.0.1:1933/bot/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "phase1-verify-session",
    "user_id": "phase1-verify-user",
    "message": " response_id"
  }'
```



```json
{
  "session_id": "phase1-verify-session",
  "response_id": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "message": "...",
  "events": [
    {
      "type": "response",
      "data": {
        "content": "...",
        "response_id": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
      },
      "timestamp": "..."
    }
  ]
}
```



1.  `response_id`
2. `events`  `type == "response"` `data.response_id` 
3.  `response_id`  `events[*].data.response_id` 

 `message` `response_id` Phase 1  API 




```bash
curl -N -X POST "http://127.0.0.1:1933/bot/v1/chat/stream" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "phase1-verify-stream",
    "user_id": "phase1-verify-user",
    "stream": true,
    "message": " stream response_id"
  }'
```

 SSE  `response` 

```json
{
  "type": "response",
  "data": {
    "content": "...",
    "response_id": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
  },
  "timestamp": "..."
}
```



1.  `response`  `data.response_id`
2.  `response_completed` 


Phase 1  `response_id`  assistant message 

bot data 

```text
~/.openviking/data/bot
```

session 

```text
~/.openviking/data/bot/sessions
```

 `ov.conf`  `storage.workspace`

```text
{storage.workspace}/bot/sessions
```

 session

```bash
rg "phase1-verify-session|response_id" ~/.openviking/data/bot/sessions
```

 session 

```bash
ls ~/.openviking/data/bot/sessions
```

 assistant message

```json
{
  "role": "assistant",
  "content": "...",
  "timestamp": "...",
  "response_id": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "token_usage": {
    "prompt_tokens": 123,
    "completion_tokens": 45,
    "total_tokens": 168
  }
}
```



1. `role == "assistant"`  `response_id`
2.  `response_id`  HTTP  `response_id` 

 session  `response_id` API 


 Langfuse

 5.2  Langfuse UI trace / generation metadata



- `response_id`
- `has_tools`
- `finish_reason`



1. generation metadata  `response_id`
2. Langfuse  `response_id`  HTTP 




```bash
curl -sS -X POST "http://127.0.0.1:1933/bot/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "phase1-verify-tool",
    "user_id": "phase1-verify-user",
    "message": ""
  }'
```

 Langfuse  tool span metadata



- `response_id`
- `duration_ms`
- `success`



1. tool span metadata  `response_id`
2. generation  tool span  `response_id`


`response_completed`  OpenAPI  channel 



1.  5.2  5.3  HTTP 
2. 
   - `response`
   - `reasoning`
   - `tool_call`
   - `tool_result`
3. 
   - `response_completed`

 CLI chatEmail  Mochat  channel

1. 
2. 
3.  `response_completed`  JSON 



-  `response_completed`  bus 
-  OpenAPI 
- 

---


 Phase 1 

1. `/bot/v1/chat`  `response_id`
2.  `response`  `data.response_id` 
3. session JSONL  assistant message  `response_id`
4. Langfuse generation metadata  `response_id`
5. Langfuse tool span metadata  `response_id`
6. OpenAPI  channel  `response_completed`

---





1.  `openviking-server --with-bot`
2.  `Bot API proxy enabled`
3.  bot gateway 
4.  `18790`

 `18790`  `vikingbot` `openviking-server

```text
Error: vikingbot gateway port 18790 is already in use.
  A previous process is still bound - refusing to start a duplicate.
```




1.  Phase 1 
2.  `/bot/v1/chat` 
3. 




1.  session 
2.  `storage.workspace`
3.  session 




1.  `bot-langfuse` 
2. `ov.conf`  `bot.langfuse.enabled`  `true`
3. 
4.  Langfuse  bot 

---




1.  `/bot/v1/chat`  `response_id`
2.  session JSONL  assistant message  `response_id`
3.  OpenAPI  `response_completed`

 Phase 1 response identity + response facts 
