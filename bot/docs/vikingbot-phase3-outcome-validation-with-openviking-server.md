
**Author:** OpenViking Team
**Status:** Draft
**Date:** 2026-04-30

---


 Vikingbot feedback observability Phase 3  response outcome 

1.  assistant response  session  `response_outcome_evaluated`
2.  outcome  `positive_feedback`  `negative_feedback`
3.  user turn  assistant response  `reasked`
4. session JSONL metadata  `response_outcomes`
5. Langfuse  outcome  trace event  observation score
6. `response_outcome_evaluated`  analytics-only  OpenAPI  channel

 outcome evaluator judge 

---




```bash
OPENVIKING_CLI_CONFIG_FILE=ov_conf/ovcli.conf openviking-server --with-bot --config ov_conf/ov.conf
```



- OpenViking Server 
-  vikingbot gateway
- Bot API  OpenViking Server  `/bot/v1`



- `http://127.0.0.1:30300/bot/v1`

 `http://127.0.0.1:18790`

---


 2026-04-30




```bash
./.venv/bin/python -m pytest -o addopts='' bot/tests/test_outcome_evaluator.py
./.venv/bin/python -m pytest -o addopts='' bot/tests/test_agent_loop_outcome.py
./.venv/bin/python -m pytest -o addopts='' bot/tests/test_langfuse_outcome_metadata.py
./.venv/bin/python -m pytest -o addopts='' bot/tests/test_openapi_auth.py -k feedback
```



1. outcome evaluator  `resolved`
2.  `thumb_up`  `positive_feedback`
3.  `thumb_down`  `negative_feedback`
4.  user turn  assistant response  `reasked`
5. outcome  `session.metadata["response_outcomes"]`
6. bus  `OutboundEventType.RESPONSE_OUTCOME_EVALUATED`
7. Langfuse  `response_outcome_evaluated` event  `response_outcome_label` score




1. `response_outcome_evaluated`  analytics-only 
2. chat / email / mochat  channel 
3. OpenAPI `/chat`  `/feedback`  `response_outcome_evaluated` 




1. `/chat -> /feedback` outcome  `positive_feedback`  `negative_feedback`
2. `/chat -> follow-up user turn` assistant response outcome  `reasked`

 Phase 3  +  outcome 

---


 Phase 3  evaluator

1. session message 
2. `session.metadata["feedback_events"]`



1. `thumb_down` -> `negative_feedback`
2. `thumb_up` -> `positive_feedback`
3.  10  user turn -> `reasked`
4.  user turn -> `resolved`
5.  follow-up  -> `follow_up_without_feedback`
6.  -> `follow_up`

 outcome payload 

- `response_id`
- `resolved_in_one_turn`
- `reask_within_10m`
- `clarification_turns`
- `follow_up_without_feedback`
- `outcome_label`
- `evaluated_at`
- `evidence`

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




```bash
curl -sS -X POST "http://127.0.0.1:30300/bot/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "phase3-outcome-feedback-session",
    "user_id": "phase3-outcome-user",
    "message": " phase3 positive outcome"
  }'
```



```json
{
  "session_id": "phase3-outcome-feedback-session",
  "response_id": "<response_id>",
  "message": "..."
}
```

 `response_id` 

```bash
curl -sS -X POST "http://127.0.0.1:30300/bot/v1/feedback" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "phase3-outcome-feedback-session",
    "response_id": "<response_id>",
    "feedback_type": "thumb_up",
    "feedback_text": "helpful"
  }'
```

 `/feedback` 

```json
{
  "accepted": true,
  "response_id": "<response_id>",
  "session_id": "phase3-outcome-feedback-session",
  "feedback_type": "thumb_up",
  "feedback_delay_sec": 1.234,
  "timestamp": "..."
}
```

 session JSONL  metadata

```json
{
  "metadata": {
    "feedback_events": [
      {
        "response_id": "<response_id>",
        "feedback_type": "thumb_up",
        "feedback_text": "helpful"
      }
    ],
    "response_outcomes": {
      "<response_id>": {
        "response_id": "<response_id>",
        "outcome_label": "positive_feedback",
        "resolved_in_one_turn": true,
        "reask_within_10m": false
      }
    }
  }
}
```

 response 

```bash
curl -sS -X POST "http://127.0.0.1:30300/bot/v1/feedback" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "phase3-outcome-feedback-session-neg",
    "response_id": "<another_response_id>",
    "feedback_type": "thumb_down",
    "feedback_text": "not helpful"
  }'
```

 `response_outcomes["<another_response_id>"].outcome_label == "negative_feedback"`




```bash
curl -sS -X POST "http://127.0.0.1:30300/bot/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "phase3-outcome-reask-session",
    "user_id": "phase3-outcome-user",
    "message": " phase3 reasked"
  }'
```

 `response_id=<response_id_1>`

 10  `session_id`  follow-up user message

```bash
curl -sS -X POST "http://127.0.0.1:30300/bot/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "phase3-outcome-reask-session",
    "user_id": "phase3-outcome-user",
    "message": ""
  }'
```

 user turn  assistant response  outcome

 session JSONL  metadata

```json
{
  "metadata": {
    "response_outcomes": {
      "<response_id_1>": {
        "response_id": "<response_id_1>",
        "outcome_label": "reasked",
        "reask_within_10m": true,
        "resolved_in_one_turn": false,
        "clarification_turns": 1,
        "follow_up_without_feedback": false
      }
    }
  }
}
```

 `/chat`  response  outcome  `reasked`


 Langfuse

 5.3  5.4  Langfuse UI  trace / generation

1. trace  event`response_outcome_evaluated`
2.  generation / observation  score`response_outcome_label`



1. Phase 3 outcome  `/chat` 
2. Langfuse v3  generation  metadata
3. event + score outcome generation  metadata



- trace event `response_outcome_evaluated`
- score `response_outcome_label`
- score  `positive_feedback``negative_feedback``reasked`

 event 

```json
{
  "name": "response_outcome_evaluated",
  "metadata": {
    "response_id": "<response_id>",
    "outcome_label": "positive_feedback",
    "response_outcome_evaluated": {
      "response_id": "<response_id>",
      "outcome_label": "positive_feedback"
    }
  }
}
```

 score 

```json
{
  "name": "response_outcome_label",
  "value": "positive_feedback",
  "data_type": "CATEGORICAL"
}
```

 follow-up  event 

```json
{
  "name": "response_outcome_evaluated",
  "metadata": {
    "response_id": "<response_id_1>",
    "outcome_label": "reasked",
    "response_outcome_evaluated": {
      "response_id": "<response_id_1>",
      "outcome_label": "reasked",
      "reask_within_10m": true
    }
  }
}
```

 score 

```json
{
  "name": "response_outcome_label",
  "value": "reasked",
  "data_type": "CATEGORICAL"
}
```




1. `/bot/v1/chat` 
2. `/bot/v1/feedback`  feedback ack
3. `response_outcome_evaluated`  OpenAPI 
4. chat / email / mochat  channel  analytics 



1. `/chat`  `response_outcome_evaluated` 
2. `/feedback`  `accepted``response_id``session_id``feedback_type``feedback_delay_sec``timestamp` 
3.  assistant reply outcome JSON

---


 Phase 3 

1. `/bot/v1/chat`  `response_id`
2.  response  `thumb_up` session JSONL `metadata.response_outcomes[response_id].outcome_label == "positive_feedback"`
3.  response  `thumb_down` session JSONL `metadata.response_outcomes[response_id].outcome_label == "negative_feedback"`
4.  session  follow-up user turn  response  outcome  `reasked`
5. Langfuse trace  `response_outcome_evaluated` event observation  `response_outcome_label` score
6. OpenAPI  channel  `response_outcome_evaluated`

---





1.  `openviking-server --with-bot`
2.  `ov_conf/ov.conf` 
3. `18790`  vikingbot 




1.  `response_id`  `session_id`
2. session  metadata  `feedback_events`
3.  Phase 3 outcome evaluator 




1. follow-up  `session_id`
2.  assistant message  `response_id`
3. follow-up  assistant response  10 
4.  response  `thumb_up`  `thumb_down` 




1.  `bot-langfuse`
2. `ov_conf/ov.conf`  Langfuse 
3.  generation metadata  `response_id`
4.  trace  event generation metadata
5.  observation / generation  score
6. outcome  session JSONL  `metadata.response_outcomes`

---


Phase 3 

1. `response_outcome_evaluated` 
2. outcome  feedback  user turn 
3.  session JSONL  `metadata.response_outcomes`
4. Langfuse  trace event  observation score  outcome generation  metadata
5.  analytics-only
6.  judge / 
