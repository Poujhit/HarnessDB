

 OpenViking  OpenClaw Context Engine 

This proposal discusses the extension mechanism for integrating OpenClaw Context Engine into OpenViking, along with the complete design for memory management, retrieval, and injection around the new engine.

---



1.  compact  ov

   Upload conversation to OpenViking in one batch when compact is triggered.

2. compact  TODO

   Optional: During compact, keep some working memories (e.g., TODOs, summaries) in the compressed context (if available) to avoid discontinuity.

3.  agent  system prompt 

   Since agent memory extraction is involved, it is recommended to also upload the system prompt and tool calls together.

4.  token  session 

   Compared to the previous mode (writing every message), one-time writing reduces token consumption during memory extraction. The downside is that cross-session memory synchronization will be slower (not sensitive).

5. compact  /new  timeout 

   Compact is typically triggered by /new or when messages reach a certain length. Messages that don't reach the length threshold won't trigger memory extraction. A timeout-based extraction mechanism can be added in the future (not needed currently).




**Threshold 1: Early Upload (e.g., 50% of context window) /  1 50%**
- **Trigger Condition / **: When session reaches ~50% of context window limit /  50% 
- **Action / **:
  - Trigger memory upload to OpenViking in background /  OpenViking
  - **DO NOT block the main flow / **
  - **DO NOT clear session messages / **
  - Record the range of messages being uploaded (start_index, end_index) / start_index, end_index
  - Store upload state (upload_id, status, message_range) in session metadata / upload_id, status, message_range

**Threshold 2: Force Cleanup (e.g., 70% of context window) /  2 70%**
- **Trigger Condition / **: When session reaches ~70% of context window limit /  70% 
- **Action / **:
  - **Always clear the messages marked for upload** / 
  - The upload will continue in background, messages are already in memory buffer / 
  - Keep the newer messages that arrived after upload started / 

**Cleanup After Upload Completion (Before Threshold 2) /  2 **
- **Trigger Condition / **: Upload to OpenViking has completed and session hasn't reached Threshold 2 /  OpenViking  2
- **Action / **:
  - Clear only the messages that were uploaded (from message_range) /  message_range
  - Keep the newer messages that arrived after upload started / 

**Compact Hook Integration / Compact Hook **
- In each compact hook (before message processing) /  compact hook 
  1. Check session size against thresholds / 
  2. If Threshold 1 reached and no ongoing upload: trigger background upload /  1 
  3. If Threshold 2 reached: force cleanup marked messages /  2
  4. If any upload has completed and below Threshold 2: cleanup those messages /  2 


**Benefits / **:
- Non-blocking: User never waits for memory extraction / 
- Progressive: Memory is uploaded early, reduces final compact work /  compact 
- Safe: Messages only cleared after upload confirmation when possible / 
- Guaranteed: At Threshold 2, messages are cleared even if upload not complete /  2 
- Backward compatible: Works with existing compact flow /  compact 

---


 agent  `commit_memory` ov cli

This allows the agent to actively record memories via a `commit_memory` tool (or ov cli), supporting user requests like:

- "Remember that I like dark mode" / ""
- "Don't ask me for confirmation again" / ""
- "Note that project X is on hold" / " X "

**commit_memory Tool / **:
- **Purpose / **: Actively commit a memory to long-term storage / 
- **When to use / **: User asks to remember, strong preference, important decision, etc. / 
- **Parameters / **: `memory_content`, `memory_type`, `priority`, `category`
- **Behavior / **: Immediate extraction and write (no compact delay) /  compact 

---




Memory retrieval has three parts:

1. **** -  system prompt / User Profile Injection - Injected into system prompt at session start
2. **** -  / Per-turn Memory Retrieval - Retrieve relevant memories for each user message
3. **Agent**TODO / Agent-initiated memory retrieval via tool calls (TODO)

---


 system prompt

Injected once at session start into the system prompt.

**Profile Sources / **:
- `profile.md` - User's main profile file (always included) / 
- High-quality memory abstracts (only if quality score >= threshold) / TODOok / TODO: inclusion depends on whether the quality of the abstraction mechanism is acceptable

---


 LLM 

Retrieved for each user message, only used for that single LLM call.

**Query Construction / **: Use last N user messages (default: 5) concatenated as the search query /  N 5

**Lightweight Intent Detection / TODO  / TODO optional module, can be implemented with lightweight models**:
- Skip retrieval for greetings ("", "", "hi", "hello") / 
- Skip very short messages (<= 3 chars) / <= 3 

---

** function call  prompt **

Inject auto-retrieved memories as simulated function call results instead of directly injecting into the prompt. This is a continuation of Part 2.

**Benefits / **:
1. **Agent Awareness / Agent **: The agent sees that a search was performed, so it knows this pattern exists and can use it itself later / Agent 
2. **Query Transparency / **: The agent sees exactly what query was used, so it can choose different keywords if it searches again / Agent 

**Example Flow / **:
```
User: How do I optimize the database?

Assistant: [Function Call] search_memories({"query": "database optimization...", "max_results": 5})

System: [Function Result] {"success": true, "memories": [...]}

Assistant: Based on...
```

**Retrieval Flow / **:
1. Get current user message / 
2. Check if should skip retrieval / 
3. Build search query from last N user messages /  N 
4. Search in OpenViking /  OpenViking 
5. Apply relevance threshold filter / 
6. Format memories (L0/L1/L2 based on config) /  L0/L1/L2
7. Inject into THIS LLM call only (not persisted) /  LLM 

---


 Agent ""

In addition to per-turn auto-injection, provide an agent-initiated query mechanism to meet more complex retrieval needs. This is a "test-time compute" approach to solve multi-hop and multi-context retrieval problems that single-round retrieval may miss.


 `ov ls viking:

To make the path to active memory as short as possible, pre-inject the results of `ov ls viking://` into the system prompt by default, so the agent knows in advance what data is available in OpenViking. Effect may be better if simulated as an agent-initiated call.

**Design / **:
- At session start / 
- Run `ov ls viking:
- Format results as directory tree / 
- Inject into system prompt, optionally simulate as function call /  system prompt function call

**Example / **:
```
Assistant: [Function Call] ov_ls({"path": "viking://"})

System: [Function Result] {
  "directories": [
    "viking://docs/",
    "viking://user/memories/",
    "viking://agent/skills/",
    "viking://assets/"
  ]
}
```


| Scenario /  | Example /  |
|----------------|---------------|
| **Multi-hop reasoning / ** | "What did I say about project X last week, and how does that relate to the Y file we discussed?" |
| **Need for comprehensive context / ** | "Tell me everything I've said about database optimization" |
| **Temporal queries / ** | "What decisions did we make in the last month about authentication?" |
| **Cross-session retrieval / ** | "Find my previous conversation about API design patterns" |
| **Directory semantic exploration / ** | "What's in the /docs folder that's relevant to my current task?" |

---


Skill AgentSkill

 `read skills/xxx/SKILL.md`  skill 

Skill memories are a type of agent memory, with the key distinction that they are anchored to a specific skill.

Therefore, they can be injected by intercepting `read skills/xxx/SKILL.md` file calls in tool calls, and adding skill memories to the returned results.

**Design / **:

1. **Intercept skill file reads /  skill **
   - When agent reads `skills/<skill_name>/SKILL.md` /  agent  `skills/<skill_name>/SKILL.md` 
   - Intercept the read operation / 
   - Look up skill memories from memory store /  skill 

2. **Augment skill content /  skill **
   - Prepend/append skill memories to the SKILL.md content /  SKILL.md  skill 
   - Include usage patterns, success tips, common pitfalls, etc. / 
   - Keep the original SKILL.md intact /  SKILL.md 

3. **Skill memory structure / Skill **
   - Usage statistics (how often used, success rate) / 
   - Past examples (successful invocations) / 
   - Tips and tricks (learned from experience) / 
   - Known issues and workarounds / 

**Example / **:
```
Original SKILL.md:
## Create Presentation
Create a PowerPoint presentation...

Augmented with skill memory:
## Create Presentation (Used 15 times, 93% success)

Create a PowerPoint presentation...

---
## Past Examples
- Successfully created Q3 financial report (2024-03-01)
- Created project kickoff deck (2024-02-15)

## Tips
- User prefers dark theme templates
- Always include executive summary slide
- Use company logo from /assets/logo.png

## Known Issues
- Large images (>10MB) sometimes fail - compress first
```

---


 system prompt 

Tool memories can be injected via system prompt.

**Design / **:

1. **Inject into system prompt /  system prompt**
   - At the start of each session or turn / 
   - Include tool usage memories / 
   - Keep it concise to avoid token bloat /  token 

2. **Tool memory content / **
   - Tool usage statistics (call count, success rate, average time) / 
   - Common parameter patterns / 
   - Error patterns and how to avoid them / 
   - Best practices learned / 

3. **Format / **
   - Structured, easy to parse / 
   - Priority-based (most important first) / 
   - Include only high-value insights / 

**Example / **:
```
## Tool Usage Memories

### run_shell
- Called 42 times, 88% success rate
- Average time: 2.3s
- Common issues:
  - Forgetting to use `cd` before relative paths
  - Long-running commands need `--async` flag
- Best practice: Always use `&&` for chained commands

### edit_file
- Called 156 times, 95% success rate
- Best practice: Use `search_replace` instead of full rewrite when possible
```

---


 OpenViking  Agent  skill 

This section discusses how to inject OpenViking capabilities into the agent. Two options are proposed, both avoiding the skill-based injection pattern.


- **Unstable triggering / **
- **Competition with other skills /  skill **
- **Hard to predict when it will be used / **

---


 OpenViking CLI  system prompt Agent  bash  `ov` 

Inject OpenViking CLI usage instructions directly into the system prompt. The agent uses the built-in bash tool to call `ov` commands.

**Advantages / **:
- No tool definition needed /  tool
- Uses agent's existing bash capabilities /  Agent  bash 
- More flexible (agent can compose commands) / Agent 
- Works well if CLI is simple and intuitive /  CLI 

**Requirements / **:
- CLI must be LLM-friendly (simple commands, good help text) / CLI  LLM 
- Predictable output format (JSON by default) /  JSON
- Clear, self-documenting commands / 

**Example Commands / **:
```bash
ov search --query "your query" [--category <category>] [--limit N]
ov ls memories [--category <category>]
ov search-docs --query "your query" [--path <directory>]
ov history [--limit N]
ov remember --content "what to remember" [--type <type>] [--priority N]
```

---


 OpenViking function calling

Define OpenViking capabilities as explicit tool definitions (function calling).

**Advantages / **:
- More predictable triggering / 
- Structured input validation / 
- Clear separation from bash usage /  bash 
- Works even if agent doesn't have bash access /  Agent  bash 

**Disadvantages / **:
- Need to maintain tool definitions / 
- Less flexible than free-form bash /  bash 
- More verbose for complex operations / 

---


| Aspect /  | Option 1: System Prompt + Bash /  1System Prompt + Bash | Option 2: Tool Definition /  2 |
|--------------|----------------------------------------------------------------|----------------------------------------------|
| **Trigger Stability / ** | Depends on bash tool reliability /  bash  | More predictable /  |
| **Flexibility / ** | High - can compose commands /  -  | Lower - fixed schema /  -  schema |
| **Maintenance / ** | Maintain CLI help text /  CLI  | Maintain tool definitions /  |
| **LLM Friendliness / LLM ** | Requires good CLI design /  CLI  | Explicit schema helps /  schema  |
| **Bash Required /  Bash** | Yes /  | No /  |

---


**Primary Recommendation: Option 1 (CLI + Bash) if CLI can be made LLM-friendly**

** CLI  LLM  1CLI + Bash**

Why / 
1. More flexible for power users / 
2. Single source of truth (CLI works for humans and agents) / CLI  Agent 
3. Less code to maintain (no duplicate tool definitions) / 
4. Agents can discover and experiment with commands / Agent 

**Fallback: Option 2 (Tool Definition) if CLI can't be simplified enough**

** CLI  2**

---
