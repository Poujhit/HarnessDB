
**Author:** OpenViking Team
**Status:** Draft
**Date:** 2026-04-30

---


 Vikingbot feedback observability Phase 2 

1. `POST /bot/v1/feedback`  OpenViking Server 
2.  `response_id`  assistant message
3. feedback  session JSONL  `metadata.feedback_events`
4. bus  analytics-only  `feedback_submitted` 
5. `feedback_submitted`  channel

 `openviking-server

---




```bash
openviking-server --with-bot
```



- OpenViking Server 
-  vikingbot gateway
- Bot API  OpenViking Server  `/bot/v1`



- `http://127.0.0.1:<server-port>/bot/v1`

 `http:

---


 2026-04-30




```bash
./.venv/bin/python -m pytest -o addopts='' bot/tests/test_openapi_auth.py -k feedback
```

`3 passed`



1.  `/bot/v1/feedback`  `accepted=true`
2. bus  `OutboundEventType.FEEDBACK_SUBMITTED`
3. session JSONL metadata  `feedback_events[0]`
4.  `response_id`  `404 Response not found`
5.  OpenAPIChannel  session cache agent loop  assistant response `/feedback`  session `Response not found`


 `openviking-server

```bash
curl -sS http://127.0.0.1:30300/bot/v1/health
```



1. OpenViking Server  `/bot/v1`
2. `--with-bot` 


 `openviking-server



```bash
OPENVIKING_CLI_CONFIG_FILE=ov_conf/ovcli.conf openviking-server --with-bot --config ov_conf/ov.conf
```



1. `POST /bot/v1/chat`  `response_id`
2. `POST /bot/v1/feedback`  OpenViking Server 
3.  `response_id` OpenViking Server  message  `{"detail":"Response not found"}`
4. `./data/bot/sessions/cli__default__phase2-feedback-session-3.jsonl`  metadata  `feedback_events`



1. `/chat`  `response_id=71283018f5e1416ab5f22b11eccd6176`
2. `/feedback` 

```json
{
  "accepted": true,
  "response_id": "71283018f5e1416ab5f22b11eccd6176",
  "session_id": "phase2-feedback-session-3",
  "feedback_type": "thumb_up",
  "feedback_delay_sec": 9.228,
  "timestamp": "2026-04-30T11:32:43.355564"
}
```

3. session JSONL metadata 

```json
{
  "metadata": {
    "feedback_events": [
      {
        "response_id": "71283018f5e1416ab5f22b11eccd6176",
        "feedback_type": "thumb_up",
        "feedback_text": "helpful",
        "feedback_delay_sec": 9.228
      }
    ]
  }
}
```

---



 `~/.openviking/ovcli.conf`  `url44`

```text
ValueError: Invalid CLI config in /home/yangshunyao/.openviking/ovcli.conf:
Unknown config field 'ovcli.url44' (did you mean 'ovcli.url'?)
```

 `openviking-server

```bash
OPENVIKING_CLI_CONFIG_FILE=ov_conf/ovcli.conf openviking-server --with-bot --config ov_conf/ov.conf
```

 bot  bot  OpenViking client  `ov_conf/ovcli.conf`


 vikingbot gateway  `POST /bot/v1/feedback` OpenViking Server  `openviking/server/routers/bot.py` 

1. `/health`
2. `/chat`
3. `/chat/stream`

 `http:

 `/feedback` 




1. OpenAPIChannel  `SessionManager`
2. agent loop  `SessionManager`
3.  `/feedback`  session  OpenAPIChannel
4.  assistant response OpenAPIChannel 

 `Response not found`

 `/feedback` handler 

---



```bash
OPENVIKING_CLI_CONFIG_FILE=ov_conf/ovcli.conf openviking-server --with-bot --config ov_conf/ov.conf
```



```text
Bot API proxy enabled, forwarding to http://127.0.0.1:18790
Starting vikingbot gateway...
Vikingbot gateway started (PID: ...)
OpenViking HTTP Server is running on 127.0.0.1:30300
```


```bash
curl -sS http://127.0.0.1:30300/bot/v1/health
```

 HTTP 200


 repo  colocated `ovcli.conf` 

```bash
curl -sS -X POST "http://127.0.0.1:30300/bot/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "phase2-feedback-session",
    "user_id": "phase2-feedback-user",
    "message": " feedback"
  }'
```



```json
{
  "session_id": "phase2-feedback-session",
  "response_id": "...",
  "message": "..."
}
```


 `response_id` 

```bash
curl -sS -X POST "http://127.0.0.1:30300/bot/v1/feedback" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "phase2-feedback-session",
    "response_id": "<response_id>",
    "feedback_type": "thumb_up",
    "feedback_text": "helpful"
  }'
```



```json
{
  "accepted": true,
  "response_id": "<response_id>",
  "session_id": "phase2-feedback-session",
  "feedback_type": "thumb_up",
  "feedback_delay_sec": 1.234,
  "timestamp": "..."
}
```


```bash
curl -sS -X POST "http://127.0.0.1:30300/bot/v1/feedback" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "phase2-feedback-session",
    "response_id": "missing-response",
    "feedback_type": "thumb_down"
  }'
```

bot gateway  HTTP 404OpenViking Server 

```json
{
  "status": "error",
  "error": {
    "code": "NOT_FOUND",
    "message": "{\"detail\":\"Response not found\"}"
  }
}
```


session 

```text
{storage.workspace}/bot/sessions
```



```text
./data/bot/sessions
```

 session  metadata

```json
{
  "metadata": {
    "feedback_events": [
      {
        "response_id": "<response_id>",
        "feedback_type": "thumb_up",
        "feedback_text": "helpful"
      }
    ]
  }
}
```




1. bus  `channel_key`  `event_type` 
2. `feedback_submitted`  analytics-only 
3. chat / email / mochat  channel 



1. OpenAPI `/feedback`  `feedback_submitted` 
2.  channel  analytics 

---





1.  `openviking-server --with-bot`
2.  `ov.conf`  `server.port` 
3. `18790`  vikingbot 


 bot 

```text
{storage.workspace}/bot/logs/vikingbot.log
```



```text
Invalid CLI config in /home/yangshunyao/.openviking/ovcli.conf
Unknown config field 'ovcli.url44'
```

 agent  `/feedback` 


 OpenViking Server  `/bot/v1/feedback`

 bot gateway  `POST /bot/v1/feedback` HTTP  404 bot gateway  server proxy 




1. `response_id`  `session_id`  assistant response
2. feedback  assistant response 
3. session  metadata  assistant message  `cli__default__<session>.jsonl`

---


Phase 2 

1. `/bot/v1/feedback` 
2. 404  stale-cache 
3. `openviking-server
4.  `/chat -> /feedback`  session JSONL  `metadata.feedback_events`
5.  OpenViking Server  `/bot/v1/feedback` 
6. `response_outcome_evaluated`  Phase 2 
