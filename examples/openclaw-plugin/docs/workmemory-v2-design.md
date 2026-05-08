

 OpenViking Working Memory v2 WM v2

---



|  |  |
|---|---|
|  | `pending_tokens` O(1)  |
|  WM | tool_call + JSON schema +  Guards |
|  | `keep_recent_count` |


|  |  |
|---|---|
|  WM  | `keep_recent_count=0` |


|  |  |
|---|---|
| WM overview  |  7  +  |
|  archive_id  | `ov_archive_expand`  / API  completed archive  |
|  archive  | `ov_archive_search`  grep  + archive  |


|  |  |
|---|---|
|  Guards | 5  |

---



** 1archive  working memory**

archive  `.overview.md` ** 7 **Session Title / Current State / Task & Goals / Key Facts & Decisions / Files & Context / Errors & Corrections / Open IssuesLLM 

LLM  `KEEP` / `UPDATE` / `APPEND`  `KEEP`  token 

 3 

- `assemble()`  `latest_archive_overview`
- `getSessionContext()` 
- `archive_NNN/.overview.md`

** 2 LLM **

LLM  guard  1.4

** 3**

- `keep_recent_count=0` 
-  overview  overview  WM 7  header legacy  WM tool_call  commit 


WM  Markdown  7  section

```markdown
# Working Memory

## Session Title
_ 5-10 _

## Current State
__

## Task & Goals
__

## Key Facts & Decisions
__

## Files & Context
_ /  / _

## Errors & Corrections
__

## Open Issues
__
```

 ~2000 tokens WM  ~12000 tokensprompt  guard   25 bullets   1500 tokens  consolidation 


WM  **tool_callfunction calling+ JSON schema** LLM  `update_working_memory`  JSON  7 JSON schema  schema 


```python
WM_SEVEN_SECTIONS = [
    "Session Title", "Current State", "Task & Goals",
    "Key Facts & Decisions", "Files & Context",
    "Errors & Corrections", "Open Issues",
]

WM_UPDATE_TOOL = {
    "type": "function",
    "function": {
        "name": "update_working_memory",
        "parameters": {
            "type": "object",
            "required": ["sections"],
            "additionalProperties": False,
            "properties": {
                "sections": {
                    "type": "object",
                    "required": list(WM_SEVEN_SECTIONS),
                    "additionalProperties": False,
                    "properties": {name: _WM_SECTION_OP_SCHEMA
                                   for name in WM_SEVEN_SECTIONS},
                }
            },
        },
    },
}
```

`_WM_SECTION_OP_SCHEMA` `oneOf` 

- `{"op": "KEEP"}`  
- `{"op": "UPDATE", "content": "..."}`  
- `{"op": "APPEND", "items": ["...", "..."]}`  

`op`  `"type": "string", "enum": ["KEEP"]`  JSON Schema `additionalProperties: false` + `required`  LLM  schema 


 `_merge_wm_sections(old_wm, ops)`  `WM_SEVEN_SECTIONS`  7 

- **KEEP**  
- **UPDATE**   LLM  content  guard 
- **APPEND**   + LLM  items `- item`
-  /  op   KEEP

`session.py: _merge_wm_sections()` + `_parse_wm_sections()`


Guards  LLM ** LLM  UPDATE**

7 

|  |  | Guard |  |
|---|---|---|---|
| Session Title | **** | `_wm_enforce_title_stability` | UPDATE  title meaningful-word overlap < 1   KEEP |
| Current State | **** |  | LLM  UPDATE |
| Task & Goals | **** |  | LLM  UPDATE |
| Key Facts & Decisions | **** | `_wm_enforce_key_facts_consolidation` | bullet count   15%  lexical anchor coverage  70% items  APPEND |
| Files & Context | **** | `_wm_enforce_files_no_regression` | UPDATE   KEEP + APPEND  |
| Errors & Corrections | **** | `_wm_enforce_append_only` | UPDATE  APPEND |
| Open Issues | **** | `_wm_enforce_open_issues_resolved` | silently drop  item   `[restored]`  |

Errors  append-onlyUPDATE  APPENDKey Facts LLM  UPDATE 

`session.py: _wm_enforce_*()` 5  `tests/unit/session/test_wm_v2_guards.py` 107  5  guard + growth +  schema


`SessionMeta`  `pending_tokens: int`  `keep_recent_count: int` `.meta.json`

- `add_message`  token  `pending_tokens`
- `commit`  `pending_tokens` 
- `GET /sessions/{id}`  metaO(1)

 clamp`pending_tokens`  `keep_recent_count`  `max(0, ...)``CommitRequest.keep_recent_count`  router  `ge=0, le=10_000` 

`session.py: add_message()` + `SessionMeta``routers/sessions.py: CommitRequest`


commit  N 

-  `keep_recent_count`  commit API body 
- `afterTurn`  10`compact`  0
- OV  `tool_use` / `tool_result` ToolPart 

`session.py: commit_async(keep_recent_count)``routers/sessions.py: CommitRequest``context-engine.ts``client.ts`

---



commit 

```
[] afterTurn
   extractNewTurnMessages  
   addSessionMessage   POST /sessions/{id}/messages
       : append msg +  pending_tokens + save meta
   GET /sessions/{id}   pending_tokensO(1)
   pending_tokens >= commitTokenThreshold?
        
        YES  commitSession(wait=false, keepRecentCount=cfg.commitKeepRecentCount)
              
              [ commit_async]
              
               Phase 1
                   split_idx = total - keep_recent_count
                    messages[:split_idx]  archive_NNN/
                    messages[split_idx:]
                   pending_tokens = 0,  meta
              
               Phase 2asyncio.create_task 
                  request_wait_tracker.register_request / wait_for_request /
                  cleanup  enqueue 
                     WM: _get_latest_completed_archive_overview()
                     WM?
                      YES  ov_wm_v2_update prompt + tool_call
                              guards 
                              _merge_wm_sections 
                      NO   ov_wm_v2 prompt 
                     archive_NNN/.overview.md + .abstract.md + .meta.json
                     long-term memorycompressor_v2 archive_uri  memory_diff.json
                     embedding / semantic wait_for_request
                     .done archive 
```

Phase 2 

- **** overview  WM 7  header`any(f"
- **Section reminders**`_build_wm_section_reminders()`  WM  update prompt  `wm_section_reminders` 
- ****tool_call   `_fallback_generate_wm_creation`  WM JSON parse    recovery   guard  KEEPVLM    summary
- **Phase 2 **`register_request` + `wait_for_request(timeout=_PHASE2_QUEUE_WAIT_TIMEOUT_SECONDS=1800s)`  `compressor` / `memory_updater`  `register_*_root`  embedding / semantic  await `tracker.complete()`  `.done`  / **** commit  memory 


```
[] compact
   commitSession(wait=true, keepRecentCount=0)
         Phase 1:   archive, messages.clear()
         Phase 2:  WM  /  
           getSessionContext   WM
```


instruction / archive / session 

```
 System Prompt 
 systemPromptAddition       
   1. [Session History Summary]       
   2. Active messages         
   3.  active messages            
   4.                    
 +  system prompt                           


 Layer 1: Archive Memory (8K tokens) 
  [user] [Session History Summary]              
  # Working Memory                              
  ## Session Title                              
  ## Current State                              
  ## Task & Goals                               
  ## Key Facts & Decisions                      
  ## Files & Context                            
  ## Errors & Corrections                       
  ## Open Issues                                


 Layer 2: Session Context 
  server  ctx.messages:               
  -  archive  pending messages          
  -  live session messages                  


 Layer 3: Reserved (20K tokens) 
  LLM                                   

```



- `pre_archive_abstracts`  API `buildArchiveMemory()`  `latest_archive_overview`
-  archive  `archive_id`  `ov_archive_expand`  `ov_archive_search`  archive grep 

---


OpenViking  archive 

### 3.1 `ov_archive_expand`

- ****`ov_archive_expand` `archiveId: string`
- ** API**`GET /api/v1/sessions/{session_id}/archives/{archive_id}`server  `{archive_id, abstract, overview, messages}`
- ** LLM**archive header`
- ** description **`"Retrieve original messages from a compressed session archive. Use when a session summary lacks specific details such as exact commands, file paths, code snippets, or config values. Check [Archive Index] to find the right archive ID."`

### 3.2 `ov_archive_search`

- ****`ov_archive_search` `query: string` +  `archiveId: string`
- ****`client.grepSessionArchives(sessionId, pattern, options)`
- ** API**`POST /api/v1/search/grep`body `{uri, pattern, case_insensitive}``uri`  `viking:
- ** LLM** 12  1500  archive  `archive_005`
- ****
  -  archive
  -  archive 
  - case-insensitive
- ** description **`"Keyword-grep across all archived original conversation messages of the current session. Use this whenever the [Session History Summary] does not contain the specific detail the user is asking about. Extract 2-3 concrete entity words from the question (names, places, objects, dates) and search each separately. Only conclude information is unavailable after trying at least 2 different keyword variations."`

---


|  |  |
|---|---|
| WM 7  schema | `openviking/session/session.py: WM_SEVEN_SECTIONS / _WM_SECTION_OP_SCHEMA / WM_UPDATE_TOOL` |
|  | `openviking/session/session.py: _merge_wm_sections() / _parse_wm_sections()` |
| 5  Guards | `openviking/session/session.py: _wm_enforce_*()` |
| Phase 2  | `openviking/session/session.py: _run_memory_extraction()` |
|  / pending_tokens | `openviking/session/session.py: SessionMeta / add_message()` |
| commit API + keep_recent_count clamp | `openviking/server/routers/sessions.py: CommitRequest` |
| WM v2 prompt  | `prompts/templates/compression/ov_wm_v2.yaml``ov_wm_v2_update.yaml` |
|  commit / afterTurn / compact | `examples/openclaw-plugin/context-engine.ts` |
|  ov_archive_search  | `examples/openclaw-plugin/index.ts: ov_archive_search` |
|  ov_archive_expand  | `examples/openclaw-plugin/index.ts: ov_archive_expand` |
|  | `tests/unit/session/test_wm_v2_guards.py``test_working_memory_growth.py``test_working_memory_v2.py` 107  |

---

> ****2026-05-02  
