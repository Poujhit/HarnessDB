
`ov-healthcheck.py`  OpenClaw + OpenViking  Gateway  OpenViking 


```bash
python examples/openclaw-plugin/ov-healthcheck.py
```

 Python  token  `openclaw.json` 



Phase 1  Gateway  `/v1/responses` **** `openclaw.json` 

```json
{
  "gateway": {
    "http": {
      "endpoints": {
        "chatCompletions": {
          "enabled": true
        },
        "responses": {
          "enabled": true
        }
      }
    }
  }
}
```

 Gateway 

```bash
openclaw gateway restart
```

Phase 1 

```
[FAIL] Chat turn 1 failed (POST http://127.0.0.1:18789/v1/responses failed with HTTP 404: Not Found)
```




```
OpenViking Plugin Healthcheck
Gateway: http://127.0.0.1:18789
OpenViking: http://127.0.0.1:1933
...

[PASS] OpenClaw config discovered (...)
[PASS] plugins.slots.contextEngine is openviking
[PASS] Gateway health check succeeded
[PASS] OpenViking health check succeeded

Phase 1: real conversation
[PASS] Chat turn 1 succeeded (reply_len=151)
[PASS] Chat turn 2 succeeded (reply_len=131)
[PASS] Chat turn 3 succeeded (reply_len=115)
[PASS] Chat turn 4 succeeded (reply_len=77)

Phase 2: OpenViking session inspection
[PASS] Probe session located in OpenViking (...)
[PASS] Captured session context contains the probe marker
[PASS] Captured session context contains seeded facts (go,postgresql,redis,70)

Phase 3: commit, context, and memory checks
[PASS] OpenViking commit accepted (accepted)
Waiting up to 300s for commit, archive, and memory extraction...
[PASS] Session commit_count is greater than zero (1)
[PASS] Memory extraction produced results (total=1)
[PASS] Context endpoint returned latest_archive_overview

Phase 4: follow-up through Gateway
[PASS] Same-session follow-up recalled earlier facts (go,postgresql,redis,70)
[PASS] Fresh-session recall returned seeded stack facts (...)

Phase 5: cleanup
[PASS] Deleted synthetic session (...)
[PASS] Deleted synthetic memory (viking://user/default/memories/...)

Summary
PASS=20 WARN=0 FAIL=0 SKIP=0

Healthcheck passed.
```

Phase 3  commit  300 commit  LLM 

 `[OPENVIKING-HEALTHCHECK]`  probe Kafka topiccallback host  debug tag  probe  artifacts  synthetic session run  probe  leaf memory `profile.md`preferences`.abstract.md`  synthetic  memory `--keep-artifacts` 




**Probe **   `probe-a1b2c3d4` OpenViking  session

**Phase 1**   Gateway `/v1/responses`  4  probe Kafka topic`[OPENVIKING-HEALTHCHECK]`  probe 

**Phase 2**  `--capture-wait` OpenViking sessions API session  context  probe  `afterTurn`  Gateway  OpenViking

**Phase 3Commit **   OpenViking API  commit `--commit-wait` 
- `commit_count > 0`  commit 
- `latest_archive_overview`   
- `memories_extracted > 0`  



**Phase 4**   Gateway 
1.  session `go``postgresql``redis``70` session 
2.  session  user ID probe  Kafka topic  callback host `autoRecall`  session 

**Phase 5**   synthetic OpenViking session user space  run  probe  synthetic memorymemory root  user space  healthcheck  memory 

****   2 


- `PASS`  
- `INFO`  
- `WARN`  
- `FAIL`   0


|  |  |  |
|------|--------|------|
| `--gateway <url>` |  | Gateway  |
| `--openviking <url>` |  | OpenViking  |
| `--token <token>` |  | Gateway bearer token |
| `--openviking-api-key <key>` |  | OpenViking API key |
| `--agent-id <id>` | `default` | OpenViking agent id |
| `--user-id <id>` |  |  user id |
| `--openclaw-config <path>` |  | `openclaw.json`  |
| `--chat-timeout <>` | `120` |  Gateway  |
| `--commit-wait <>` | `300` |  commit |
| `--capture-wait <>` | `4` |  OpenViking  |
| `--delay <>` | `1` |  |
| `--session-scan-limit <n>` | `0` |  session 0 =  |
| `--insecure` |  |  SSL  |
| `--keep-artifacts` |  |  synthetic session  memory |
| `--strict-warnings` |  |  WARN  0 |
| `--json-out <path>` |  |  JSON  |
| `--verbose` / `-v` |  |  |


### `Gateway health check failed`

```bash
openclaw gateway status
curl http:
openclaw logs --follow
```

### `OpenViking health check failed`

```bash
curl http:
cat ~/.openviking/ov.conf
```

 `storage.workspace/log/openviking.log`

### `Chat turn 1 failed (POST /v1/responses failed with HTTP 404: Not Found)`

 Phase 1 Gateway  `/v1/responses`  `/v1/chat/completions` **** `openclaw.json`  `gateway.http.endpoints` 

```json
{
  "gateway": {
    "http": {
      "endpoints": {
        "chatCompletions": { "enabled": true },
        "responses": { "enabled": true }
      }
    }
  }
}
```

 Gateway

```bash
openclaw gateway restart
```

### `Probe session not found in OpenViking`

 OpenViking

```bash
openclaw config get plugins.slots.contextEngine
openclaw config get plugins.entries.openviking.config
openclaw logs --follow
```

`autoCapture` 

### `Session commit_count is still zero after waiting`

Commit  LLM 

1.  commit `curl http:
2.  `--commit-wait 600` 
3.  `storage.workspace/log/openviking.log`
4.  LLM 

### `Context endpoint has no archive overview after waiting`

 commit  commit 

```bash
curl "http:
```

 OpenViking 

### `Fresh-session recall was inconclusive`

`autoRecall` 

### `Direct backend memory search returned no results`

 `INFO` fresh-session recall 


1.  `gateway.http.endpoints`
2.  `plugins.slots.contextEngine`  `openviking`
3.  Gateway `/health`
4.  OpenViking `/health`
5.  `openclaw logs --follow`
6.  OpenViking 
7. 
