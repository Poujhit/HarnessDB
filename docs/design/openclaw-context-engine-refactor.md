

 `examples/openclaw-plugin`  OpenViking  +  context-engine  context-engine 



-  `before_prompt_build`
-  `afterTurn`
- `assemble()` 
- `compact()`  legacy engineOpenViking 

 4 

1. OpenViking  context engine  hook  hook  memory plugin  `kind=memory` slot  hook hook  context engine 
2.  `prependContext`  `memory_recall`  recall  query 
3.  compact  legacy engine OpenViking  compact compact summary 
4.  skill memorytool memory  session history expand turn compact





OpenViking  context engine hook hook compact context engine 


 OpenViking  `Session -> Commit -> Archive -> Memory Extract` 

- `session.add_message`
- `session.commit`
- session archive / summary
- memory extract pipeline
- VikingFS  user/agent/session 


compact  OpenViking  turn / session 


compact summary  expand turn/session 


 context-engine  skill/tool memory Phase 1 


 OpenClaw  hook 


- [OpenViking Session ](/Users/quemingjian/Source/OpenViking/docs/en/concepts/08-session.md)

---




- [examples/openclaw-plugin/index.ts](/Users/quemingjian/Source/OpenViking/examples/openclaw-plugin/index.ts)
- [examples/openclaw-plugin/context-engine.ts](/Users/quemingjian/Source/OpenViking/examples/openclaw-plugin/context-engine.ts)
- [examples/openclaw-plugin/client.ts](/Users/quemingjian/Source/OpenViking/examples/openclaw-plugin/client.ts)



 `before_prompt_build`  recall  `<relevant-memories>` 


 Phase 1  fallback recall `assemble()`  hook 


1.  recall fallback  `assemble()` `before_prompt_build` 
2. 
3.  `viking:
4.  `level === 2`  detail memory  L0/L1 
5.  `recallScoreThreshold``recallMaxContentChars``recallPreferAbstract``recallTokenBudget` 
6.  `assemble()` `level === 2` score thresholdquery-aware ranking token budget `before_prompt_build`  fallback


- 
-  compact 
- 



 `afterTurn`  user/assistant  OpenViking session `/extract`

afterTurn 
1. **** OpenViking session
2. **Compact ** `session.commit()` 
 compact 


OVSessionSessionOVSession(sessionOVsession)
0. CompactSession:
   - sessionId OV session;
   - session, session:
     - Compact;
     - Compactsession;
1. autoCapture   ()
2.  resolveAgentId(sessionId)  agentId bufferKey = sessionId:agentId
3.  prePromptMessageCount  messages ()
4. extractNewTurnTexts  user/assistant   ()
5. getCaptureDecision   ()
6.  buffer bufferKey  SessionBuffer totalChars  messageCount

Compact 
7. 
   - estimatedTokens >= budget  0.75   compact
   -  token tokensAdded >= 30,000   compact
   - turns >= 20   compact
   - interval >= 30min  turns >= 1   compact
   -   
8.  compact 
   -  `session.commit(wait=false)`  OpenViking session
   - commit afterTurn  session CompactState  Compact 

 flushservice.stop() / SIGTERM / SIGINT buffer  commitAndReset

****

|  |  |  |  |
|---|---|---|---|
|  |  | `estimatedTokens >= budget  0.75` |  |
|  token  |  | `tokensAdded >= 30,000` |  |
|  | token  | `turns >= 20` |  |
|  |  compact | `interval >= 30min`  turns >= 1 |  |


- **** 96k128k  0.75 commit
- ** token ** 60k35k tokens lossless-claw ""30k vs 20k `session.commit()` 
- ****300-500 tokens20  8k tokenstoken  20 
- **** 5  compact  30  1  commit

****
|  |  |  |
|---|---|---|
|  |  compact  |  session  compact |
|  | service.stop() / SIGTERM / SIGINT session  commit |



 `assemble()`  messages


`assemble()`  profilerecent raw turnscompact summary  OpenClaw  messages


-  OpenClaw sessionId
-  messages
- token budget


-  `messages`
- `estimatedTokens`
-  `systemPromptAddition`


1.  stable profile `profile.md` 
2.  `assembleRecallWindow`  user turns  recall query skip 
3.  `viking:
4.  fallback recall `level === 2` score thresholdquery-aware ranking token budget
5.  session context raw turns  compact summary / archive overview
6.  recalled memoriesraw turnscompact summary 
7.  token recalled memories  summary raw turns




```text
<relevant-memories> ... </relevant-memories>
```



```text
assistant: [tool_call] memory_recall_auto({"query":"..."})
tool: [tool_result] {"memories":[...], "source":"openviking-auto-recall"}
```


-  compact summary
-  compact  raw turns  summary 
-  `memory_expand`  summary  raw session 



 `compact()`  legacy context engine  compactOpenViking 


`compact()`  OpenViking `session.commit()` session summary 


1.  OpenViking `session.commit()`
2.  session 
3.  session summary / archive summary
4.  memory URI
5.  `CompactCheckpoint` compact  turn  summary 
6.  `recentRawTurnCount`  raw turns compact summary pending tasks / active instructions
7.  compact  session 


-  legacy compact
-  `afterTurn`  `compact` 
- `compact()`  OpenViking  OpenClaw session 

---



```text
OpenClaw turn
  
   afterTurn
       OpenViking session
  
   assemble
       profile / stable memories
       query  user/agent memories
       raw turns + compact summaries
       messages  OpenClaw
  
   compact
        OpenViking session.commit()
        session summary
       
       
```


 OpenViking

- `viking:
- `viking:
- `viking:
- `viking:


1.  SQLite / DAG
2.  prompt prepend
3.  recall 
4. compact  OpenViking `session.commit()` legacy compact + 
5. `memory_store` 

---




### 5.1 TurnEnvelope

 OpenViking session  turn 

```ts
type TurnEnvelope = {
  turn_id: string;
  session_id: string;
  sequence: number;
  timestamp: string;
  role: "user" | "assistant" | "system" | "tool";
  parts: Array<
    | { type: "text"; text: string }
    | { type: "tool_call"; tool_name: string; arguments: unknown }
    | { type: "tool_result"; tool_name: string; result: unknown }
    | { type: "context_ref"; uri: string; abstract?: string }
    | { type: "meta"; key: string; value: unknown }
  >;
  used_context_uris: string[];
  used_skills: Array<{
    uri: string;
    input?: string;
    output?: string;
    success?: boolean;
  }>;
  tool_calls: Array<{
    tool_name: string;
    arguments: unknown;
    status?: "success" | "error";
  }>;
  tool_results: Array<{
    tool_name: string;
    result: unknown;
    status?: "success" | "error";
  }>;
  compaction_marker?: {
    source: "raw" | "post_compact";
    compact_checkpoint_id?: string;
  };
};
```



- `parts` 
- `used_context_uris`  URI
- `used_skills`  `tool_calls/tool_results`  patterns/cases 
- 

### 5.2 AssembledContextPacket

`assemble()`  OpenClaw `messages`

```ts
type AssembledContextPacket = {
  profile_blocks: string[];
  recalled_memories: Array<{
    query: string;
    uri: string;
    abstract?: string;
    score?: number;
  }>;
  compact_summaries: Array<{
    session_uri: string;
    abstract?: string;
    overview?: string;
  }>;
  recent_raw_turns: TurnEnvelope[];
  injected_messages: Array<Record<string, unknown>>;
  estimated_tokens: number;
};
```

### 5.3 CompactCheckpoint

 compact  checkpoint

```ts
type CompactCheckpoint = {
  checkpoint_id: string;
  session_id: string;
  committed_at: string;
  archive_index: number;
  source_turn_range: {
    start_sequence: number;
    end_sequence: number;
  };
  summary_uri?: string;
  extracted_memory_uris: string[];
};
```

---





- `memory_recall`
- `memory_store`
- `memory_forget`



- `memory_recall`
- `memory_store`
- `memory_forget`


Phase 2 

```ts
memory_expand({
  summaryOrMemoryUri: string,
  query?: string,
  limit?: number
})
```



-  session/archive URI
-  turn 
-  read  URI 



-  compact summary 
-  memory  turn
-  summary 


-  recall  `assemble()` 
-  recall  `memory_recall`
-  recall  recall 

---





- `mode`
- `configPath`
- `port`
- `baseUrl`
- `apiKey`
- `agentId`
- `timeoutMs`
- `autoRecall`
- `autoCapture`
- `recallLimit`
- `recallScoreThreshold`
- `recallMaxContentChars`
- `recallPreferAbstract`
- `recallTokenBudget`




```ts
type ContextEngineRefactorConfig = {
  recentRawTurnCount?: number;
  assembleRecallWindow?: number;
  compactCommitThreshold?: number;
  memoryExpandMaxResults?: number;
};
```



- `recentRawTurnCount = 8`
- `assembleRecallWindow = 5`
- `compactCommitThreshold = 0.75`
- `memoryExpandMaxResults = 6`


Phase 1 

1.  OpenClaw  context-engine 
   -  `assemble()` / `compact()` 
   -  hook 
2. 
   -  `before_prompt_build` recall 

 hook hook  context engine 


 deprecated

- `afterTurn`  session + `/extract` 
- `tryLegacyCompact()`  legacy context engine



- `before_prompt_build` hook  recall  hook 
-  hook 

---




compact


1. `afterTurn`  `TurnEnvelope`
2. `assemble()`  recall 
3.  recall 
4. `compact()`  OpenViking `session.commit()`
5.  hook  context engine 


-  context-engine  `before_prompt_build`  recall
-  extract 
-  legacy compact  compact 






1.  compact  `CompactCheckpoint`
2.  session summary / archive overview  `assemble`
3.  `memory_expand`
4.  memory -> source turn / session 


-  session  compact 
-  `memory_expand` 


 context-engine 



- skill memory 
- tool memory 
- `ov ls viking:
-  recall intent analyzer
- summary 

---



- [examples/openclaw-plugin/context-engine.ts](/Users/quemingjian/Source/OpenViking/examples/openclaw-plugin/context-engine.ts)
  -  `assemble()`
  -  `afterTurn()`
  -  `compact()`
- [examples/openclaw-plugin/index.ts](/Users/quemingjian/Source/OpenViking/examples/openclaw-plugin/index.ts)
  -  `before_prompt_build` recall  fallback
  -  `memory_expand`
  -  recall  context-engine 
- [examples/openclaw-plugin/client.ts](/Users/quemingjian/Source/OpenViking/examples/openclaw-plugin/client.ts)
  -  session commit / summary / archive 


 session API

1.  session latest summary / archive overview 
2.  memory  source session / source turn 
3. compact checkpoint 



-  `session` / `content` / `fs` API 
-  API summary read / source trace / expand support 

---





- `TurnEnvelope` 
- recall query window  skip 
-  recall 
- token budget 
- 
- `memory_expand` 




1.  `afterTurn`  session
2.  compact  session  commitarchivememory extract
3.  `assemble()`  compact 
4. `memory_store` 
5. 
6.  agent  `agentId` 




-  capture
- OpenViking context-engine 
- recall 
- 

---





 compact 

-  X 
- 


 `memory_store`  compact 


 compact summary  `memory_expand`  turn  memory


 `before_prompt_build`  recall context-engine 

---




- 
-  Phase 1  skill memory / tool memory 
-  OpenClaw  session reset 

---




1.  `afterTurn`  `TurnEnvelope` 
2.  `assemble()`  recall  session summary 
3.  `compact()`  OpenViking `session.commit()`
4.  `memory_expand` 



-  recall  expand 
-  `assemble()`  hook 
- `compact()` 

---




1.  recall  prompt prepend
2.  `compact()` `afterTurn`
3. `afterTurn` 
4. OpenViking Session 
5. skill memory / tool memory  Phase 1 


