


- [
- User memory filenames use random ID encoding, not semantic, wasting the navigation value of filenames /  ID 
- After extraction, merging is still required, involving multiple LLM calls, low efficiency /  LLM 


Implement a memory templating system based on OpenViking storage, such that: /  OpenViking 
1. Design memory templating mechanism, can add new memory types without modifying core code / 
2. Maintain backward compatibility (existing 8 categories continue to work) /  8 
3. Adopt ReAct (Reasoning + Action) pattern for memory updates, update all memories in one ReAct-based LLM call /  ReAct (Reasoning + Action)  ReAct  LLM 
4. Adopt semantic filenames, fully utilize the navigation value of filenames / 
5. Learn from commercial memory library implementations, adopt patch incremental update mechanism (including abstract and overview), reduce LLM call count /  patch abstractoverview LLM 


This design references the following core ideas from the `../memory` project: /  `../memory` 
- Memory templating (OpenViking's memory template is a subset of the commercial version, preserving the possibility of future upgrade to commercial version) / openviking
- Three-operation Schema (write/edit/delete) /  Schemawrite/edit/delete
- RoocodePatch patch protocol (patch + replace) / RoocodePatch patchpatch + replace

---


The system provides two memory modes, distinguished by whether `content_template` exists. /  `content_template` 


**Use Cases**: profile, preferences, entities, events, cases, patterns / profilepreferencesentitieseventscasespatterns

**Characteristics**: / 
- Only `name`, `content` two fields (or a few simple fields) /  `name``content` 
- `content` is Markdown content, no rendering needed / `content`  Markdown 
- No `MEMORY_FIELDS` comment needed /  `MEMORY_FIELDS` 
- Directly use patch to incrementally update content during updates /  patch  content

**Config Examples** / ****

**profile.yaml**
```yaml
name: profile
description: |
  User profile memory - captures "who the user is" as a person.
  Extract relatively stable personal attributes that define the user's identity, work style, and preferences.
  Include: profession, experience level, technical background, communication style, work habits, etc.
  Do NOT include transient conversation content or temporary mood states.
directory: "viking://user/{user_space}/memories"
filename_template: "profile.md"

fields:
  - name: content
    type: string
    description: |
      User profile content describing "who the user is".
      Includes relatively stable personal attributes: profession, experience, tech stack, communication style, etc.
      Example: "User is an AI development engineer with 3 years of LLM application development experience, mainly using Python and LangChain tech stack. Communication style is concise and direct, prefers efficient code implementation."
    merge_op: patch
```

**preferences.yaml**
```yaml
name: preferences
description: |
  User preference memory - captures "what the user likes/dislikes or is accustomed to".
  Extract specific preferences the user has expressed across conversations.
  Each preference should be about a specific topic (not generic).
  Topics can be: code style, communication style, tools, workflow, food, commute, etc.
  Store different topics as separate memory files, do NOT mix unrelated preferences.
directory: "viking://user/{user_space}/memories/preferences"
filename_template: "{topic}.md"

fields:
  - name: topic
    type: string
    description: |
      Preference topic used to uniquely identify this preference memory.
      Should be a semantic topic description such as "Python code style", "Communication style", "Food preference", "Commute preference", etc.
      Different preference topics should be stored as separate memories, do not mix unrelated preferences.
    merge_op: immutable

  - name: content
    type: string
    description: |
      Specific preference content describing "what the user prefers/is accustomed to".
      Example: "User has shown clear preferences for Python code style in multiple conversations: dislikes using type hints, considers them redundant; requires concise function comments, limited to 1-2 lines; prefers direct implementation, avoids excessive fallbacks and over-engineering."
    merge_op: patch
```

**entities.yaml**
```yaml
name: entities
description: |
  Entity memory - captures "what this named thing is, what properties it has".
  Extract information about specific entities mentioned in conversation.
  Entity types include: projects, people, organizations, systems, technologies, concepts, products, etc.
  Each entity is a named thing that has attributes worth remembering for future conversations.
  Store each entity as a separate memory file, keyed by entity name.
directory: "viking://user/{user_space}/memories/entities"
filename_template: "{entity_name}.md"

fields:
  - name: entity_name
    type: string
    description: |
      Entity name used to uniquely identify this entity memory.
      Should be the specific name of the entity such as "OpenViking project", "Alice (colleague)", "Redis", etc.
    merge_op: immutable

  - name: entity_type
    type: string
    description: |
      Entity type describing what type of entity this is.
      Possible values: project, person, organization, system, technology, concept, etc.

  - name: content
    type: string
    description: |
      Detailed entity content describing "what this named thing is, what properties it has".
      Includes: basic information, core attributes, status, etc.
      Example: "OpenViking is an AI Agent long-term memory management system the user is developing. The project uses Python and AGFS tech stack, core features include memory extraction, deduplication, and retrieval. Currently in active development, goal is to build Claude-like long-term memory capabilities."
    merge_op: patch
```

**events.yaml**
```yaml
name: events
description: |
  Event memory - captures "what happened, what decision was made, and why".
  Extract notable events, decisions, milestones, and turning points from the conversation.
  Events should be things worth remembering for future context: decisions made, agreements reached, milestones achieved, problems solved, etc.
  Each event should include: what happened, why it happened, what the outcome was, and any relevant context/timeline.
  Use absolute dates for event_time, not relative time like "today" or "recently".
directory: "viking://user/{user_space}/memories/events"
filename_template: "{event_time}_{event_name}.md"

fields:
  - name: event_name
    type: string
    description: |
      Event name used to uniquely identify this event memory.
      Should be a specific event description such as "Decided to refactor memory system", "Started OpenViking project", "Completed Q3 review", etc.
      Example: "[Action]: [Description]"
    merge_op: immutable

  - name: event_time
    type: string
    description: |
      Time when the event occurred, use absolute time format, do not use relative time (such as "today", "recently").
      Can be empty if time is unknown.
      Example: "2026-03-17"
    merge_op: immutable

  - name: content
    type: string
    description: |
      Detailed event content describing "what happened".
      Includes: decision content, reasons, results, background, timeline, etc.
      Example: "During memory system design discussion, found that the original 6 categories had blurry boundaries. Especially states, lessons, insights often overlapped and were hard to distinguish. Decided to refactor to 5 categories, removing these three to make classification boundaries clearer."
    merge_op: patch
```

**cases.yaml**
```yaml
name: cases
description: |
  Case memory - captures "what problem was encountered and how it was solved".
  Extract specific problem-solution pairs from the conversation that are worth remembering for future reference.
  Cases should be about specific problems that have clear solutions.
  Each case should include: what the problem was (symptoms, error messages, context), what the solution was (steps taken, principles used), and why it worked.
  Case names should be in "Problem  Solution" format to make them easily searchable.
directory: "viking://agent/{agent_space}/memories/cases"
filename_template: "{case_name}.md"

fields:
  - name: case_name
    type: string
    description: |
      Case name used to uniquely identify this case memory.
      Should be in "Problem  Solution" format such as "Band not recognized  Request member/album/style details", "Memory merge timeout  Split into smaller chunks", etc.
      Example: "[Problem]  [Solution]"
    merge_op: immutable

  - name: problem
    type: string
    description: |
      Problem description specifically detailing what problem was encountered.
      Includes: error messages, symptoms, context, and other specific details.
      Example: "User feedback that a band cannot be recognized by system."
    merge_op: patch

  - name: solution
    type: string
    description: |
      Solution description detailing how to solve this problem.
      Includes: solution method, steps, principles, etc.
      Example: "Request user to provide more identification details: band member names, representative album names, music style, etc. This information can improve recognition accuracy."
    merge_op: patch

  - name: content
    type: string
    description: |
      Complete case content including full narrative of problem and solution.
      Example: "User feedback mentioned a band that the system could not recognize. Solution is to request user to provide more identification details: band member names, representative album names, music style, etc. This information can improve recognition accuracy."
    merge_op: patch
```

**patterns.yaml**
```yaml
name: patterns
description: |
  Pattern memory - captures "under what circumstances to follow what process".
  Extract reusable workflows, processes, and methods that the agent should follow in similar future situations.
  Patterns should be about: how to approach certain types of tasks, what steps to follow, what considerations to keep in mind.
  Each pattern should include: trigger conditions (when to use this pattern), process steps (what to do), and considerations (what to watch out for).
  Pattern names should be in "Process name: Step description" format.
directory: "viking://agent/{agent_space}/memories/patterns"
filename_template: "{pattern_name}.md"

fields:
  - name: pattern_name
    type: string
    description: |
      Pattern name used to uniquely identify this pattern memory.
      Should be in "Process name: Step description" format such as "Teaching topic handling: OutlinePlanGenerate PPT", "Code refactoring: UnderstandTestRefactorVerify", etc.
      Example: "[Pattern name]: [Step sequence]"
    merge_op: immutable

  - name: pattern_type
    type: string
    description: |
      Pattern type describing what type of pattern this is.
      Possible values: workflow, method, process, etc.

  - name: content
    type: string
    description: |
      Detailed pattern content describing "under what circumstances to follow what process".
      Includes: trigger conditions, process steps, considerations, etc.
      Example: "When user requests teaching content for a topic, use a four-step process: first list the topic outline to understand overall structure; then create a detailed learning plan; next generate PPT framework; finally refine specific content for each section. This process ensures content is systematic and complete."
    merge_op: patch
```

**Memory File Storage Format Example** / ****
```markdown
# User Profile

User is an AI development engineer with 3 years of experience...
```

---


**Use Cases**: tools, skills / toolsskills

**Characteristics**: / 
- Has multiple structured fields (including statistical fields like usage count, success rate, etc.) / 
- `content` is rendered from fields via `content_template` / `content`  `content_template` 
- `MEMORY_FIELDS` JSON comment is always placed at the end of the file / `MEMORY_FIELDS` JSON 
- Update workflow: / 
  1. Parse JSON fields from `<!-- MEMORY_FIELDS
  2. Perform memory updates according to field's `merge_op` /  `merge_op` 
  3. Re-render Markdown content via `content_template` after update /  `content_template`  Markdown 
  4. Write updated `MEMORY_FIELDS` back to end of file /  `MEMORY_FIELDS` 

**Config Examples** / ****

**tools.yaml**
```yaml
name: tools
description: |
  Tool usage memory - captures "how this tool is used, what works well, and what doesn't".
  Extract tool usage patterns, statistics, and learnings from [ToolCall] records and conversation context.
  For each tool, track: how many times it's been called, success rate, average time/tokens, what it's best for, optimal parameters, common failure modes, and actionable recommendations.
  Also accumulate complete guidelines with "Good Cases" and "Bad Cases" examples.
  Tool memories help the agent learn from experience and use tools more effectively over time.
directory: "viking://agent/{agent_space}/memories/tools"
filename_template: "{tool_name}.md"

content_template: |
  Tool: {tool_name}

  Static Description:
  "{static_desc}"

  Tool Memory Context:
  Based on {total_calls} historical calls:
  - Success rate: {success_rate}% ({success_count} successful, {fail_count} failed)
  - Avg time: {avg_time}, Avg tokens: {avg_tokens}
  - Best for: {best_for}
  - Optimal params: {optimal_params}
  - Common failures: {common_failures}
  - Recommendation: {recommendation}

  {guidelines}

fields:
  - name: tool_name
    type: string
    description: |
      Tool name, copied exactly from [ToolCall] records without modification.
      Used to uniquely identify this tool memory.
      Examples: "web_search", "read_file", "execute_code"
    merge_op: immutable

  - name: static_desc
    type: string
    description: |
      Static description of the tool, basic functionality description.
      Examples: "Searches the web for information", "Reads files from the file system"

  - name: total_calls
    type: int64
    description: |
      Total number of tool calls, accumulated from historical statistics.
      Used to calculate success rate and average duration.
    merge_op: sum

  - name: success_count
    type: int64
    description: |
      Number of successful tool calls, accumulated from historical statistics.
      Counts calls with status "completed".
    merge_op: sum

  - name: fail_count
    type: int64
    description: |
      Number of failed tool calls, accumulated from historical statistics.
      Counts calls with status not "completed".
    merge_op: sum

  - name: total_time_ms
    type: int64
    description: |
      Total tool call duration in milliseconds, accumulated from historical statistics.
      Used to calculate average duration.
    merge_op: sum

  - name: total_tokens
    type: int64
    description: |
      Total tokens used by tool calls (prompt tokens + completion tokens), accumulated from historical statistics.
      Used to calculate average token consumption.
    merge_op: sum

  - name: best_for
    type: string
    description: |
      Best use cases for the tool, describing in what scenarios this tool works best.
      Examples: "Technical documentation, tutorials, API references"
    merge_op: patch

  - name: optimal_params
    type: string
    description: |
      Optimal parameter range/best practices for the tool, describing general parameter optimization suggestions.
      Should describe general best practices (such as "max_results=5-20", "timeout>30s for large files"),
      do not describe specific case values (such as "command: 'echo hello'").
      Examples: "max_results: 5-20 (larger values may timeout); language: 'en' for better results; query: specific multi-word phrases with qualifiers"
    merge_op: patch

  - name: common_failures
    type: string
    description: |
      Common failure modes of the tool, describing problems and error patterns this tool frequently encounters.
      Examples: "Single-word queries return irrelevant results; max_results>50 causes timeout; non-English queries have lower quality"
    merge_op: patch

  - name: recommendation
    type: string
    description: |
      Actionable recommendations for tool usage, short actionable recommendations.
      Examples: "Use specific multi-word queries like 'Python asyncio tutorial'; add qualifiers like 'guide', 'docs', 'example'"
    merge_op: patch

  - name: guidelines
    type: string
    description: |
      Tool usage guidelines, complete usage guide content.
      Must include exact English headings:
      - "## Guidelines" - best practices
      - "### Good Cases" - successful usage examples
      - "### Bad Cases" - failed usage examples
      Headings must be in English, content can be in target language.
    merge_op: patch
```

**skills.yaml**
```yaml
name: skills
description: |
  Skill execution memory - captures "how this skill is executed, what works well, and what doesn't".
  Extract skill execution patterns, statistics, and learnings from skill usage in conversation.
  For each skill, track: how many times it's been executed, success rate, what it's best for, recommended execution flow, key dependencies, common failure modes, and actionable recommendations.
  Also accumulate complete guidelines with "Good Cases" and "Bad Cases" examples.
  Skill memories help the agent learn from experience and execute skills more effectively over time.
directory: "viking://agent/{agent_space}/memories/skills"
filename_template: "{skill_name}.md"

content_template: |
  Skill: {skill_name}

  Skill Memory Context:
  Based on {total_executions} historical executions:
  - Success rate: {success_rate}% ({success_count} successful, {fail_count} failed)
  - Best for: {best_for}
  - Recommended flow: {recommended_flow}
  - Key dependencies: {key_dependencies}
  - Common failures: {common_failures}
  - Recommendation: {recommendation}

  {guidelines}

fields:
  - name: skill_name
    type: string
    description: |
      Skill name, copied exactly from [ToolCall] if skill_name is present, otherwise inferred from conversation context.
      Used to uniquely identify this skill memory.
      Examples: "create_presentation", "analyze_code", "write_document"
    merge_op: immutable

  - name: total_executions
    type: int64
    description: |
      Total number of skill executions, accumulated from historical statistics.
      Used to calculate success rate.
    merge_op: sum

  - name: success_count
    type: int64
    description: |
      Number of successful skill executions, accumulated from historical statistics.
      Counts successful executions.
    merge_op: sum

  - name: fail_count
    type: int64
    description: |
      Number of failed skill executions, accumulated from historical statistics.
      Counts failed executions.
    merge_op: sum

  - name: best_for
    type: string
    description: |
      Best use cases for the skill, describing in what scenarios this skill works best.
      Examples: "Slide creation tasks with clear topic and target audience"
    merge_op: patch

  - name: recommended_flow
    type: string
    description: |
      Recommended execution flow for the skill, describing the best steps to execute this skill.
      Examples: "1. Confirm topic and audience  2. Collect reference materials  3. Generate outline  4. Create slides  5. Refine content"
    merge_op: patch

  - name: key_dependencies
    type: string
    description: |
      Key dependencies/prerequisites for the skill, describing what prerequisites and inputs are needed to execute this skill.
      Examples: "Clear topic (e.g., 'Q3 project update', 'Python tutorial'); Target audience (e.g., 'executives', 'beginners'); Reference materials (optional but recommended)"
    merge_op: patch

  - name: common_failures
    type: string
    description: |
      Common failure modes of the skill, describing problems and error patterns this skill frequently encounters.
      Examples: "Vague topic like 'make a PPT' leads to multiple rework cycles; Missing audience info causes style mismatch; No reference materials results in generic content"
    merge_op: patch

  - name: recommendation
    type: string
    description: |
      Actionable recommendations for skill usage, short actionable recommendations.
      Examples: "Always confirm topic and audience before starting; Collect 2-3 reference materials for better quality"
    merge_op: patch

  - name: guidelines
    type: string
    description: |
      Skill usage guidelines, complete usage guide content.
      Must include exact English headings:
      - "## Guidelines" - best practices
      - "### Good Cases" - successful usage examples
      - "### Bad Cases" - failed usage examples
      Headings must be in English, content can be in target language.
    merge_op: patch
```

**Memory File Storage Format Example** / ****
```markdown
Tool: web_search

Static Description:
"Searches the web for information"

Tool Memory Context:
Based on 100 historical calls:
- Success rate: 92.0% (92 successful, 8 failed)
- Avg time: 1.2s, Avg tokens: 1500
- Best for: Technical documentation, tutorials, API references
- Optimal params: max_results=5-20, timeout>30s
- Common failures: Single-word queries return irrelevant results
- Recommendation: Use specific multi-word queries

## Guidelines
...

### Good Cases
...

### Bad Cases
...

<!-- MEMORY_FIELDS
{
  "tool_name": "web_search",
  "static_desc": "Searches the web for information",
  "total_calls": 100,
  "success_count": 92,
  "fail_count": 8,
  "total_time_ms": 120000,
  "total_tokens": 150000,
  "best_for": "Technical documentation, tutorials, API references",
  "optimal_params": "max_results=5-20, timeout>30s",
  "common_failures": "Single-word queries return irrelevant results",
  "recommendation": "Use specific multi-word queries",
  "guidelines": "## Guidelines\n...\n\n### Good Cases\n...\n\n### Bad Cases\n..."
}
-->
```

---


```

              Phase 0: Pre-fetch (System)                       
    
    System automatically executes before LLM reasoning:        
    1. ls: Get all memory directory structures                 
    2. read: Read all .abstract.md (L0) and .overview.md (L1)  
    3. search: Perform one semantic search in all directories  
    Output: Pre-fetched Context (dir + L0/L1 + search results)  
    

                              

          Phase 1: Reasoning + Action (LLM + Optional Reads)    
    
    LLM: Analyze conversation + Pre-fetched Context            
    Output: Reasoning + Actions (optional additional reads)     
    - Reasoning: What memories need to change                 
    - Actions: Additional read operations (only if needed)     
    

                              

          Phase 2: Generate Operations (Final Output)            
    
    LLM: Generate final operations based on existing memories    
    Output: MemoryOperations                                      
    - WriteOp: New memory data (create or full replace)         
    - EditOp: patch (SEARCH/REPLACE) incremental update         
    - DeleteOp: URI to delete                                    
    [Note] This is model's final output, directly executed      
    

                              

              Phase 3: System Execute                              
    
    MemoryUpdater: Directly execute MemoryOperations            
    - Write to OpenViking Storage (L0/L1/L2)                   
    - Update VikingDB vector index                               
    

```

---




Field properties / :
- name: Field name / 
- field_type: Field type (string/int64/float32/bool) / string/int64/float32/bool
- description
- merge_op: Merge operation (patch/sum/avg/immutable), default patch / patch/sum/avg/immutable patch
  - patch: Default, SEARCH/REPLACE incremental update / SEARCH/REPLACE 
  - sum: Sum (numeric fields like total_calls, success_count) /  total_callssuccess_count
  - avg: Average (calculated from sum fields, non-storage field) /  sum 
  - immutable: Immutable after initial generation (for filename-related fields) / 

**Special fields** / ****:
- `content`: Default Markdown content field, only this field is used in simple mode /  Markdown 
- `abstract`: L0 summary field (one-sentence summary for indexing) / L0 
- `overview`: L1 overview field (structured Markdown summary) / L1  Markdown 


Type properties / :
- name: Type name, e.g., "preferences", "tools" /  "preferences", "tools"
- description
- directory: Full URI for memory data storage, e.g., "viking:
- fields: MemoryField list / MemoryField 
- filename_template: Filename generation template, e.g., "{name}_{topic}.md" /  "{name}_{topic}.md"
- content_template: Content rendering template (supports field placeholders), used to render Markdown content from fields /  fields  Markdown 

**content_template example** (for tools type) / **content_template ** tools :
```yaml
content_template: |
  # Tool: {tool_name}

  Tool Memory Context:
  Based on {total_calls} historical calls:
  - Success rate: {success_rate}% ({success_count} successful, {fail_count} failed)
  - Best for: {best_for}
  - Common failures: {common_failures}
  - Recommendation: {recommendation}

  {content}
```


Data properties / :
- memory_type: Memory type name / 
- uri: Memory URI (provided during update) /  URI
- fields: Dynamic field data (Dict) / Dict
- abstract/overview/content: L0/L1/L2 content / L0/L1/L2 
- name/tags/created_at/updated_at: Metadata / 



```
ReasoningAction:
  - reasoning: str  # LLM's thinking string (natural language description)
  - memory_changes: List[MemoryChange]  # Memories that need changes
  - actions: List[ReadAction]             # Read operations to execute

MemoryChange:
  - change_type: write/edit/delete
  - memory_type: Memory type
  - uri: Memory URI (if known)
  - reason: Reason for change

ReadAction:
  - action_type: read/find/ls
  - params: Dict  # Call parameters
```

**Available Tools** (consistent with OpenViking VikingFS API) / **** OpenViking VikingFS API :

**read**
- Parameters / : `uri: str, offset: int = 0, limit: int = -1`
- Returns / : Memory file content (str) / str
- Description / : Read single file, offset is start line number (0-indexed), limit is number of lines to read, -1 means read to end / offset 0-indexedlimit -1 

**find**
- Parameters / : `query: str, target_uri: str = "", limit: int = 10, score_threshold: Optional[float] = None, filter: Optional[Dict] = None`
- Returns / : FindResult (includes memories, resources, skills) / FindResult memories, resources, skills
- Description / : Semantic search, target_uri is target directory URI / target_uri  URI

**ls**
- Parameters / : `uri: str, output: str = "agent", abs_limit: int = 256, show_all_hidden: bool = False, node_limit: int = 1000`
- Returns / : List[Dict] (directory entry list) / List[Dict]
- Description / : List directory content, includes abstract field when output="agent" / output="agent"  abstract 

**tree**
- Parameters / : `uri: str = "viking://", output: str = "agent", abs_limit: int = 256, show_all_hidden: bool = False, node_limit: int = 1000, level_limit: int = 3`
- Returns / : List[Dict] (recursive directory tree) / List[Dict]
- Description / : Recursively list all content, includes abstract field when output="agent", level_limit controls traversal depth / output="agent"  abstract level_limit 

**Important** / ****: No function calls like add_memory/update_memory/delete_memory, add/edit/delete operations are model's final output as MemoryOperations, directly executed by system /  add_memory/update_memory/delete_memory  function call MemoryOperations


```
MemoryOperations:
  - write_operations: List[WriteOp]
  - edit_operations: List[EditOp]
  - delete_operations: List[DeleteOp]

WriteOp:
  - uri: Target memory URI /  URI
  - memory_data: MemoryData

EditOp:
  - uri: Target memory URI /  URI
  - patches: Field-level updates / 

DeleteOp:
  - uri: Memory URI to delete /  URI
```



```
Patch format / Patch :
<<<<<<< SEARCH
:start_line:10
-------
Original content / 
=======
New content / 
>>>>>>> REPLACE
```


Handle according to field's merge_op /  merge_op :
- patch: Default, SEARCH/REPLACE incremental update / SEARCH/REPLACE 
- sum: Sum (numeric fields like total_calls, success_count) /  total_callssuccess_count
- avg: Average (calculated from sum fields, non-storage field) /  sum 


Features / :
- register(memory_type): Register memory type / 
- get(name): Get memory type / 
- list_all(): List all types / 
- load_from_dir(dir_path): Load all MemoryType YAML files from directory (one type per file) /  MemoryType YAML 
  - Default load built-in types from `openviking/session/memory/schemas/` /  `openviking/session/memory/schemas/` 



**Optimization Strategy** / ****: To avoid excessive time from multiple ReAct rounds, system automatically performs pre-fetch before LLM reasoning /  ReAct  LLM :

**Phase 0: Pre-fetch (system executes, before LLM reasoning)** / ** 0: Pre-fetchLLM **:
1. **ls**: Get all memory directory structures / 
   - `viking:
   - `viking:
2. **read**: Read all `.abstract.md` (L0) and `.overview.md` (L1) /  `.abstract.md` (L0)  `.overview.md` (L1)
   - These summary files provide memory overview with small size / 
3. **search**: Perform one semantic search in all directories / 
   - Use current conversation as query / 
   - Return list of relevant memory URIs /  URI 

**Phase 1: Reasoning + Action**: LLM analyzes conversation + Pre-fetched Context, outputs ReasoningAction / LLM  + Pre-fetched Context ReasoningAction
   - reasoning: LLM's thinking string (natural language description) / LLM  thinking 
   - memory_changes: Memories that need changes (write/edit/delete) / write/edit/delete
   - actions: Additional read operations (only execute when needed, e.g., read specific L2 content) /  L2 
   - System executes additional read operations (if needed) / 

**Phase 2: Generate Operations**: LLM generates MemoryOperations based on existing memories (final output) / LLM  MemoryOperations

**Phase 3: System Execute**: System directly executes MemoryOperations /  MemoryOperations


Features / :
- apply_operations(operations, user): Apply memory operations, return list of changed URIs /  URI 
- Directly execute MemoryOperations from model output, no function call /  MemoryOperations function call


Based on the implementation from ../memory project, the following tech stack is used /  ../memory 


**Pydantic BaseModel**: Used to define all data structures / 
- MemoryField, MemoryType, MemoryData
- ReasoningAction, MemoryChange, ReadAction
- MemoryOperations, WriteOp, EditOp, DeleteOp

**json_repair**: Fault-tolerant LLM output parsing /  LLM 
- Auto-repair incomplete JSON /  JSON
- Handle trailing content (e.g., safety warnings) / 
- Compatible with non-standard formats / 

**Pydantic TypeAdapter**: Type validation and conversion / 
- validate_python(value, strict=False) - non-strict mode validation / 
- Automatic type conversion / 
- Fault-tolerant filtering for list types / 

**BaseModelCompat**: Compatibility base class (refer to ../memory) /  ../memory
- Extract base type from Optional/Union /  Optional/Union 
- Convert 'None' string to None / 'None'  None
- Automatic string conversion (arraycomma-separated string, dictJSON) / dictJSON
- Numeric fault tolerance (stringint/float) / int/float
- List fault tolerance (string[string], dict[dict]) / [string]dict[dict]


```
1. format() - Build prompt / 
   - prepare_instructions(): Generate input/output field descriptions / 
   - format_turn(): Format user/assistant messages / /
   - format_fields(): Format field values / 

2. llm_request() - Call LLM /  LLM
   - Check if json_schema is supported /  json_schema
   - If supported: generate response_format (type: json_schema) /  response_format (type: json_schema)
   - If not supported: use json_object or no format /  json_object 
   - Call LM with static_messages + dynamic_messages /  LM static_messages + dynamic_messages

3. parse() - Parse output / 
   - remove_trailing_content(): Remove content after JSON ends /  JSON 
   - json_repair.loads(): Fault-tolerant parsing / 
   - parse_value(): Type conversion + fault tolerance /  + 
     - List type: filter invalid items / 
     - Other types: use TypeAdapter validation /  TypeAdapter 
```


**JSON Parsing Fault Tolerance** / **JSON **:
- Remove trailing content after JSON ends (e.g., safety warnings) /  JSON 
- json_repair auto-repairs incomplete JSON / json_repair  JSON
- Compatible with array output (take first element) / 

**Type Validation Fault Tolerance** / ****:
- List type: validate items one by one, skip invalid items / 
- Non-strict mode (strict=False) validation /  (strict=False) 
- BaseModelCompat preprocessor handles common format issues / BaseModelCompat 

**Field Fault Tolerance** / ****:
- Missing fields: use default values / 
- Extra fields: automatically ignore / 
- Type mismatch: attempt automatic conversion / 

---




- **File Storage**: L0/L1/L2 three-level structure / L0/L1/L2 
  - L0: `.abstract.md` - summary / 
  - L1: `.overview.md` - overview / 
  - L2: content file / 

- **URI Structure**:
  - User: `viking://user/{space}/memories/{category}/`
  - Agent: `viking://agent/{space}/memories/{category}/`

- **Vector Index**: stored in context collection of VikingDB /  VikingDB  context 


| File /                                                          | Purpose /                                                   |
| ----------------------------------------------------------------- | ------------------------------------------------------------- |
| `openviking/session/memory_extractor.py`                          | Memory extraction main logic (~1200 lines) /  (~1200) |
| `openviking/session/memory_deduplicator.py`                       | Deduplication decision (~395 lines) /  (~395)            |
| `openviking/session/compressor.py`                                | Session compressor (~447 lines) /  (~447)               |
| `openviking/prompts/templates/compression/memory_extraction.yaml` | Extraction prompt template (~400 lines) /  (~400)      |

---



1. Create `openviking/session/memory/memory_data.py` /  `openviking/session/memory/memory_data.py`
   - Field type, merge operation Enum /  Enum
   - MemoryField, MemoryType, MemoryData definitions / MemoryFieldMemoryTypeMemoryData 

2. Create `openviking/session/memory/memory_operations.py` /  `openviking/session/memory/memory_operations.py`
   - WriteOp, EditOp, DeleteOp
   - MemoryOperations (LLM final output format) / MemoryOperationsLLM 

3. Create `openviking/session/memory/memory_react.py` /  `openviking/session/memory/memory_react.py`
   - Standard LLM ReAct implementation /  LLM ReAct 

4. Create `openviking/session/memory/memory_functions.py` /  `openviking/session/memory/memory_functions.py`
   - ReadArgs/ReadResult
   - FindArgs/FindResult
   - LsArgs/LsResult
   - READ_TOOL, FIND_TOOL, LS_TOOL definitions / READ_TOOLFIND_TOOLLS_TOOL 


5. Create `openviking/session/memory/memory_patch.py` /  `openviking/session/memory/memory_patch.py`
   - MemoryPatchHandler class / MemoryPatchHandler 
   - apply_content_patch() - SEARCH/REPLACE format / SEARCH/REPLACE 
   - apply_field_patches() - Field-level updates / 


6. Create `openviking/session/memory/memory_types.py` /  `openviking/session/memory/memory_types.py`
   - MemoryTypeRegistry class / MemoryTypeRegistry 
   - YAML loading functionality / YAML 
   - Built-in type registration / 

7. Create YAML config files /  YAML 
   - Place in `openviking/session/memory/schemas/` directory /  `openviking/session/memory/schemas/` 
   - preferences.yaml, entities.yaml, tools.yaml, etc. / preferences.yamlentities.yamltools.yaml 

### Phase 4: MemoryUpdater

8. Create `openviking/session/memory/memory_updater.py` /  `openviking/session/memory/memory_updater.py`
   - MemoryUpdater class / MemoryUpdater 
   - apply_operations() method - system direct execution / apply_operations()  - 
   - Integration with OpenViking Storage /  OpenViking Storage 


9. Complete `openviking/session/memory/memory_react.py` /  `openviking/session/memory/memory_react.py`
   - Standard LLM ReAct orchestrator implementation /  LLM ReAct 


10. Create LLM prompt templates /  LLM 
    - Reasoning prompt (output MemoryChangePlan format) /  MemoryChangePlan 
    - Operation generation prompt (output MemoryOperations format) /  MemoryOperations 
    - L0/L1 summary generation prompt / L0/L1 

11. Create new memory_extractor_v2.py /  memory_extractor_v2.py
    - Implement new memory extractor entry point / 
    - Preserve existing memory_extractor.py without modification /  memory_extractor.py 
    - Can switch via config later / 


12. Unit tests / 
    - MemoryPatchHandler tests / MemoryPatchHandler 
    - MemoryUpdater tests / MemoryUpdater 
    - MemoryReActOrchestrator tests / MemoryReActOrchestrator 

13. Integration tests / 
    - End-to-end ReAct flow tests /  ReAct 
    - Backward compatibility tests / 

---



```
openviking/session/
 memory_extractor_v2.py

openviking/session/memory/
 memory_data.py
 memory_operations.py
 memory_react.py
 memory_functions.py
 memory_patch.py
 memory_types.py
 memory_updater.py
 schemas/
     profile.yaml       # directory: viking://user/{user_space}/memories
     preferences.yaml   # directory: viking://user/{user_space}/memories/preferences
     entities.yaml      # directory: viking://user/{user_space}/memories/entities
     events.yaml        # directory: viking://user/{user_space}/memories/events
     cases.yaml         # directory: viking://agent/{agent_space}/memories/cases
     patterns.yaml      # directory: viking://agent/{agent_space}/memories/patterns
     tools.yaml         # directory: viking://agent/{agent_space}/memories/tools
     skills.yaml        # directory: viking://agent/{agent_space}/memories/skills

tests/session/memory/
 test_memory_data.py
 test_memory_operations.py
 test_memory_react.py
 test_memory_patch.py
 test_memory_types.py
 test_memory_updater.py
```


```
openviking/session/memory_extractor.py
```

---



**Purpose** / ****: Avoid excessive time from multiple ReAct rounds /  ReAct 

**System automatically executes** / ****:
1. **ls**: Get all memory directory structures / 
   - `viking:
   - `viking:
2. **read**: Read all `.abstract.md` (L0) and `.overview.md` (L1) /  `.abstract.md` (L0)  `.overview.md` (L1)
3. **search**: Perform one semantic search in all directories (using current conversation as query) / 

**Output** / ****: Pre-fetched Context (directory structure + L0/L1 summaries + search results) / Pre-fetched Context + L0/L1  + 


**Input** / ****: Conversation history + Pre-fetched Context /  + Pre-fetched Context

**LLM Task** / **LLM **: Analyze conversation + Pre-fetched Context, identify memories that need changes + decide if additional reads are needed /  + Pre-fetched Context + 

**Output** / ****: ReasoningAction (reasoning + optional additional actions) / ReasoningActionreasoning +  actions
- reasoning: List of memories that need changes (write/edit/delete) / write/edit/delete
- actions: List of additional read operations (only execute when needed, e.g., read specific L2 content) /  L2 

**System Execution** / ****: Execute additional read operations in actions (if needed) /  actions 


**Input** / ****: Conversation history + Reasoning + read existing memories /  + Reasoning + 

**LLM Task** / **LLM **: Generate specific operations based on existing memories / 

**Output** / ****: MemoryOperations (model final output) / MemoryOperations

**Important** / ****: This is the model's final output, directly executed by system, no more function calls /  function call


**Input** / ****: MemoryOperations

**Execution** / ****: MemoryUpdater.apply_operations() directly applies patch, writes to OpenViking Storage / MemoryUpdater.apply_operations()  patch OpenViking Storage

---


This design is based on practices from ../memory project, uses ReAct pattern: /  ../memory  ReAct 
-  Removed aggregation operators (not considered for now) / 
-  Adopt write/edit/delete three-operation Schema /  write/edit/delete  Schema
-  Adopt RoocodePatch style dual-mode Patch (replace + patch) /  RoocodePatch  Patchreplace + patch
-  **Dual-mode design** / ****:
  - Simple mode: no content_template, only name + content fields /  content_template name + content 
  - Template mode: with content_template, supports multiple structured fields + MEMORY_FIELDS comment /  content_template + MEMORY_FIELDS 
-  **Pre-fetch Optimization** / ****:
  - Phase 0: System automatically executes before LLM reasoning /  0:  LLM 
  - ls: Get all memory directory structures / ls: 
  - read: Read all .abstract.md (L0) and .overview.md (L1) / read:  .abstract.md (L0)  .overview.md (L1)
  - search: Perform one semantic search in all directories / search: 
  - Purpose: Avoid excessive time from multiple ReAct rounds /  ReAct 
-  **ReAct (Reasoning + Action) 3+1 phase flow** / **ReAct (Reasoning + Action) 3+1 **:
  0. Pre-fetch: System automatically pre-fetches directories, L0/L1, search results / Pre-fetch: L0/L1
  1. Reasoning + Action: LLM outputs reasoning (memories that need changes) and actions (optional additional reads) based on pre-fetched context / LLM  pre-fetched context  reasoning actions
  2. Generate Operations: Generate final MemoryOperations based on existing memories /  MemoryOperations
  3. System Execute: System directly executes MemoryOperations (no more function calls) /  MemoryOperations function call
-  Adopt semantic filenames, fully utilize navigation value of filenames / 
-  Learn from commercial memory library implementations, adopt patch incremental update mechanism, reduce LLM call count /  patch  LLM 
-  Fully compatible with OpenViking existing storage structure /  OpenViking 
