
> : 2026-04-23
> : Draft
> : feat/memory_isolation


Memory Link profile/preferences/entities/events 

****
- 
-  Bot T+1 

****
-    MemoryTypeSchema
- VikingFS 
-  `.relations.json`  sidecar content 
-  MemoryField 


### 2.1 GBrain

**** AI agent 

**Skill ** GBrain = CLI TypeScript search/put/sync/embed+ Skillpack29  fat markdown Skill  agent  CLI LLM hook

`gbrain skillpack install



```mermaid
flowchart TB
    gb_msg[]
    gb_meeting[Meeting ] --> gb_mtingest[meeting-ingestion skill]
    gb_media[///Email] --> gb_ingest[idea-ingest / media-ingest / email-to-brain]
    gb_git[Git ]

    gb_signal --> gb_write
    gb_mtingest --> gb_write
    gb_ingest --> gb_write
    gb_sync --> gb_write

    subgraph gb_write[CLI]
        gb_page[put_page\n compiled truth\n+ auto-link hook  links]
        gb_addlink[add_link\nLLM ]
        gb_timeline[add_timeline_entry\n timeline]
    end

    gb_page
    gb_page
    gb_addlink --> gb_links
    gb_timeline --> gb_pages
    gb_page
    gb_dream
    gb_page
    gb_links
    gb_pages --> gb_search
    gb_brainops[brain-ops\n brain] --> gb_search
    style gb_signal fill:#ff9,stroke:#333
    style gb_dream fill:#cfc,stroke:#333
    style gb_brainops fill:#9cf,stroke:#333
```


****

|  |  |  Skill |
|------|------|------------|
|  | CLAUDE.md / RESOLVER.md "signal-detector on every inbound message"`brain/originals/``gbrain search` timeline / `gbrain sync` | `signal-detector` |
| Meeting  |  AI / timeline | `meeting-ingestion` |
| //Tweet |    +  +  | `idea-ingest` |
| //PDF |      | `media-ingest` |
| Email |   LLM /   brain  | `email-to-brain` recipe |
| Git  | `gbrain sync`  put_page | CLI |

****brain-ops brain`gbrain search` / `gbrain get` read-enrich-write  LLM  hook


**** `pages`  `---` 

```markdown
---
title: Pedro Franceschi
type: person
tags: [ceo, brex]
---

Pedro is CEO of Brex. Previously co-founded Cognito.
---

- 2026-04-10 | Presented Q1 numbers [Source: board meeting, 2026-04-10]
- 2026-04-05 | Met for coffee, discussed Series D [Source: conversation, 2026-04-05]
```

- **Compiled Truth**`---` agent ****
- **Timeline**`---`  + source attribution **** git log""


** GBrain v0.12 **
- compiled_truth  timeline ** timeline  compiled_truth **
- compiled_truth ** LLM agent**  `put_page` 
- timeline  `add_timeline_entry` 

****

|  |  |  |  |
|------|------|----------|------|
| 1.  |  agent  | LLM | agent  compiled_truth + timeline compiled_truth `put_page`  |
| 2. stale  | Dream Cycle  | LLM |  "T+1 compile"  |

**stale-link reconciliation**
- auto-link post-hook  `put_page` 
-  slug  slug  Markdown  pg_trgm 


**** `links` 

** Aput_page  auto-link hook**`runAutoLink` LLM `put_page` `gbrain sync` 

1. **Entity-ref ** compiled_truth  Markdown `[](../people/zhangsan.md)` slug `people/zhangsan` code fence 
2. **** compiled_truth  +  link_type LLMfrom_slug, to_slug

   |  | link_type |  |
   |----------|-----------|------|
   | `"founded"/"co-founded"` | `founded` | `"Alice founded Acme AI"`  `founded` |
   | `"invested in"` | `invested_in` | `"Bob invested in Acme AI"`  `invested_in` |
   | `"advises"/"advisor"` | `advises` | `"Carol advises Acme AI"`  `advises` |
   | `"CEO of"/"CTO of"`  | `works_at` | `"Alice, CEO of Acme AI"`  `works_at` |
   | type=meeting+  | `attended` |  `[Alice](people/alice)`  `attended` |
   | partner-bio  | `invested_in` | VC   `invested_in` |

3. **Within-page **


** BLLM agent  `add_link`**meeting-ingestion  skill  `add_link` CLI



|
|---|------|------|----------|
| 1 | **put_page** | CLI / MCP / Agent |  frontmatter  SHA256   (300)  embedding     pages   tags  **runAutoLink**auto-link hook links  + stale-link reconciliation |
| 2 | **gbrain sync** | CLI / cron / `--watch` | `git pull`  `git diff`   A/M/D/R    put_page |
| 3 | **add_link** | LLM agent  skill  | `INSERT ON CONFLICT DO UPDATE` |
| 4 | **add_timeline_entry** | LLM agent  skill  | slug + dateYYYY-MM-DD+ summary + detail+ source  timeline_entries  compiled_truthDB trigger  search_vectortimeline  updated_at |
| 5 | **extract links** |  /  |        links `--since` `--dry-run` |
| 6 | **check-backlinks** | CLI / maintain skill |  Markdown   `check`  / `fix`  timeline |


Dream Cycle cron + skills  6  GBrain v0.12 

|  |  |  |  |
|------|------|----------|------|
| Phase 1: Lint |  | CLI LLM | lint  |
| Phase 2: Backlinks |  | CLI LLM |  `check-backlinks fix` |
| Phase 3: Sync | Git  | CLI LLM | `gbrain sync`  |
| Phase 4: Extract | / | CLI + auto-link post-hook LLM |  `gbrain extract links`  |
| Phase 5: Embed |  | CLI LLM | `gbrain embed
| Phase 6: Orphans |  | CLI LLM |  |

****
- Dream Cycle **** 6  CLI  LLM 
- auto-link post-hook  `put_page` Extract 
- Orphans >20  warn



```
1. Query  entity/temporal/event/general
2. llm  2 query + query 3
3. HNSW cosine+ tsvector RRF 
4. compiled truth boost: compiled_truth timeline
5. backlink boost: r.score *= (1.0 + 0.05 * Math.log(1 + count)) P@5 +5.4ptsRecall@5 +11.5pts
6. cosine : const blended = 0.7 * normRrf + 0.3 * cosine
7. 
1top3 chunks
2Jaccard 0.85 trunk
360%  person
4top2 chunks
```

**Backlink boost**BrainBench v1240 P@5 +5.4ptsRecall@5 +11.5pts

```
  CLIpostgresql
   1 Acme  + 
  gbrain graph-query companies/acme --type works_at --direction in

   2 Acme + 
  gbrain graph-query companies/acme --type invested_in --direction in

   3Alice 
  gbrain graph-query people/alice --type attended --depth 2
```


-  LLM skill markdown hook agent 
- backlink boost 
- auto-link post-hook 
-  Markdown  slug stale-link reconciliation  slug rename 


BrainBench 
https://github.com/garrytan/gbrain-evals

### 2.2 OpenClaw

****  AI memory  plugin slot

**** memory-core  memory-wiki 

**memory-wiki** **memory-core**

**memory-core **  LLM flush  history/date.mdSQLite 

**memory-wiki ** LLM  `wiki_apply`  Claims  wiki YAML frontmattermemory-wiki  memory-core MEMORY.mdhistory/date.md


OpenClaw  Claims 

**Claim **  claim claim 
- `text` "Alpha uses PostgreSQL"
- `status`supported / contested / contradicted / refuted / superseded
- `confidence`0~1 
- `evidence` +  + 

****
1. **Claim ID ** claim `id` 
2. **sourceIds ** Sources / Referenced By / Related Pages 
3. **Evidence **

****  claim ID  freshnessfresh < 30 / aging 30-89 / stale  90Dashboard  Open QuestionsContradictionsLow Confidence 


```mermaid
flowchart TB
    subgraph oc_core[memory-core ]
        direction TB
        oc_in[]
        oc_flush
        oc_in
        oc_search
        oc_daily
        oc_recall --> oc_dream1
        oc_dream1
        oc_dream2
        oc_dream3
    end

    subgraph oc_wiki_plugin[memory-wiki   3 ]
        direction TB
        oc_src1[1: wiki_apply\nLLM ]
        oc_src2[2: \nMEMORY.md + history/date.md]
        oc_src3[3: wiki.ingest\n]
        oc_compile
        oc_compile
        oc_compile --> oc_digest[agent-digest.json\n+ claims.jsonl]
        oc_compile
    end

    oc_memory -.-> oc_src2
    style oc_compile fill:#ff9,stroke:#333
    style oc_src1 fill:#9f9,stroke:#333
    style oc_src2 fill:#9cf,stroke:#333
    style oc_src3 fill:#9cf,stroke:#333
    style oc_dream1 fill:#cfc,stroke:#333
    style oc_dream2 fill:#fcf,stroke:#333
    style oc_dream3 fill:#ccf,stroke:#333
```

**memory core**

**Phase 1 Light Sleep **

 `history/2026-04-05.md`
```markdown
- auth 
- Token 

- ""
- 
```

 short-term-recall.json

| chunk |  | snippet |  |
|-------|------|---------|------|
| 1 | 2-3 | `: auth ; Token ` | 0.62 |
| 2 | 6-7 | `: ""; ` | 0.62 |

 `

**Phase 2 Deep Sleep **

"" snippet  4  3 2  query

|  |  |  |  |
|------|------|------|------|
| frequency | 0.24 | log1p(4)/log1p(10) = 0.66 | 0.158 |
| relevance | 0.30 | avgScore = 0.78 | 0.234 |
| diversity | 0.15 | max(2,3)/5 = 0.60 | 0.090 |
| recency | 0.15 | exp(-ln2/14  2) = 0.91 | 0.137 |
| consolidation | 0.10 | max(spread=0.55, grounded=0) = 0.55 | 0.055 |
| conceptual | 0.06 | 2tags/6 = 0.33 | 0.020 |
| **** | | | **0.694** |

signalCount(4)  3  | diversity(3)  3  | score(0.694) < 0.8   ****

 2  6  0.86 MEMORY.md
```markdown
## Promoted From Short-Term Memory (2026-04-08)
<!-- openclaw-memory-promotion:memory:memory/2026-04-05.md:6:7:a1b2c3d4e5f6 -->
- : ""; 
  [score=0.86 recalls=6 avg=0.80 source=memory/2026-04-05.md:6-7]
```

**Phase 3 REM Sleep **

 snippet  +  token  + Intl.Segmenter  8  LLM

 short-term-recall.json  20  snippet

|  |  |  | strength | ? |
|--------|----------|----------|----------|----------|
|  | 3 | 20 | min(1, 3/202) = 0.30 |  (< 0.75) |
|  | 12 | 20 | min(1, 12/202) = 1.0 |  |

(0.75)
```markdown
- Theme: `` kept surfacing across 12 memories.
  - confidence: 1.0
  - evidence: memory/2026-04-05.md:6-7, memory/2026-04-06.md:2-3, ...

### Possible Lasting Truths
- : [confidence=0.72 evidence=memory/2026-04-05.md:6-7]
```

candidate truths  REM  phase-signals.jsonremHits += 1 Deep Sleep  phaseBoost0.09  remStrength  remRecency 6  MEMORY.md

memory coreMEMORY.mdhistory/2026-04-26.md 

**memory-wiki   3 **

**1: wiki_applyLLM **
- ****LLM  `wiki_apply` 
- ****JSON op + title + body + sourceIds + claims + contradictions + questions
- **** wiki YAML frontmatter + markdown body 
- ****wiki  .md  + 

  wiki_apply `create_synthesis` `syntheses/xxx.md` `update_metadata` frontmatter entity/concept sourceIds  claims  LLM  Map 

  ****LLM 
  ```json
  {
    "op": "create_synthesis",
    "title": "",
    "body": " Kubernetes ",
    "sourceIds": ["source.", "source.oncall-log"],
    "claims": [
      {
        "id": "claim..k8s",
        "text": " K8s ",
        "status": "supported",
        "confidence": 0.92,
        "evidence": [{"sourceId": "source.", "lines": "3-7", "weight": 0.9}]
      }
    ],
    "contradictions": [""],
    "questions": ["?"],
    "confidence": 0.8
  }
  ```

  **** `syntheses/.md`
  ```markdown
  ---
  pageType: synthesis
  id: synthesis.
  title: 
  sourceIds:
    - source.
    - source.oncall-log
  claims:
    - id: claim..k8s
      text:  K8s 
      status: supported
      confidence: 0.92
      evidence:
        - sourceId: source.
          lines: 3-7
          weight: 0.9
  contradictions:
    - 
  questions:
    - ?
  confidence: 0.8
  updatedAt: "2026-04-26T10:00:00.000Z"
  ---


  ## Summary
  <!-- openclaw:wiki:generated:start -->
   Kubernetes 
  <!-- openclaw:wiki:generated:end -->

  ## Notes
  <!-- openclaw:human:start -->
  <!-- openclaw:human:end -->
  ```

  YAML frontmatter claims/contradictions/questions/confidence/sourceIds Summary Notes managed block

**2: memory-core  memory-wiki**
- **** wiki 
- ****memory-core MEMORY.mdhistory/date.md
- **** mtime + size    sources/   




  ```yaml
  ---
  pageType: source
  id: source.bridge.workspace-a1b2c3d4.memory-ef567890
  title: "Memory Bridge (main): memory / MEMORY"
  sourceType: memory-bridge
  sourcePath: /absolute/path/to/workspace/MEMORY.md
  bridgeRelativePath: MEMORY.md
  bridgeWorkspaceDir: /absolute/path/to/workspace
  bridgeAgentIds:
    - main
  updatedAt: "2026-04-26T12:00:00.000Z"
  ---

  # Memory Bridge (main): memory / MEMORY

  ## Bridge Source
  - Workspace: `/absolute/path/to/workspace`
  - Relative path: `MEMORY.md`
  - Updated: 2026-04-26T12:00:00.000Z

  ## Content
  ```markdown
  ```

  ## Notes
  <!-- openclaw:human:start -->
  <!-- openclaw:human:end -->
  ```






  |------|------|-----------|--------|


  ```markdown
  ## Related
  <!-- openclaw:wiki:related:start -->
  ### Sources

  ### Related Pages
  <!-- openclaw:wiki:related:end -->
  ```

  ```markdown
  ## Related
  <!-- openclaw:wiki:related:start -->
  ### Referenced By
  <!-- openclaw:wiki:related:end -->
  ```



  ```
  ```



  |------|-----------|------|-------|


  `reports/contradictions.md`
  ```markdown
  # Contradictions
  - Competing claim clusters: 1
  ### Claim Clusters
  ```

  `reports/stale-pages.md`
  ```markdown
  # Stale Pages
  ```


  `.openclaw-wiki/cache/agent-digest.json`
  ```json
  {
    "generatedAt": "2026-04-26T10:30:00.000Z",
    "stats": {
      "totalPages": 3,
      "sources": 1,
      "syntheses": 2,
      "entities": 0,
      "concepts": 0,
      "totalClaims": 2,
      "contradictionClusters": 1,
      "openQuestions": 1
    },
    "pages": [
      {
        "kind": "synthesis",
        "updatedAt": "2026-04-26T08:00:00.000Z",
        "freshness": "fresh",
        "claimCount": 1,
        "questionCount": 1,
        "contradictionCount": 1,
        "topClaims": [
          {
            "status": "supported",
            "confidence": 0.92
          }
        ]
      },
      {
        "kind": "synthesis",
        "updatedAt": "2026-01-05T14:00:00.000Z",
        "freshness": "stale",
        "claimCount": 1,
        "questionCount": 0,
        "contradictionCount": 1,
        "topClaims": [
          {
            "status": "contested",
            "confidence": 0.65
          }
        ]
      },
      {
        "kind": "source",
        "updatedAt": "2026-04-22T18:00:00.000Z",
        "freshness": "aging",
        "claimCount": 0,
        "questionCount": 0,
        "contradictionCount": 0,
        "sourceIds": [],
        "topClaims": []
      }
    ],
    "claimHealth": {
      "contradictionClusters": [
        {
          "type": "claim-id",
          "entries": [
            {
              "status": "contested",
              "freshness": "stale"
            },
            {
              "status": "supported",
              "freshness": "fresh"
            }
          ]
        }
      ]
    }
  }
  ```




  |----------|------|
  | claim confidence | +0~10 |
  | freshness | fresh +8 / aging +4 / stale -2 |

  ```json
  {
    "corpus": "wiki",
    "kind": "synthesis",
    "score": 53,
    "updatedAt": "2026-04-26T08:00:00.000Z"
  }
  ```



  |------|------|--------|----------|

  ```markdown
  # Lint Report
  - Errors: 0
  - Warnings: 3

  ### Contradictions

  ### Quality Follow-Up
  ```


  ```markdown
  ## Compiled Wiki
  Use the wiki when the answer depends on accumulated project knowledge.
  Workflow: wiki_search first, then wiki_get for the exact page.

  ## Compiled Wiki Snapshot
  Compiled wiki currently tracks 2 claims across 1 high-signal pages.
  Contradiction clusters: 1.
  ```



### 2.3 nashsu_llm_wiki




```mermaid
flowchart TB
    
    nw_query_page --> nw_page
    
    nw_enrich --> nw_graph
    style nw_ingest fill:#fcf,stroke:#333
    style nw_graph fill:#ccf,stroke:#333
    style nw_save fill:#ffc,stroke:#333
```




    ```




    ```

    ```
    ---FILE: wiki/sources/acme-k8s-migration.md---
    ---
    type: source
    title: "Source: Acme K8s Migration Report"
    created: 2026-04-28
    updated: 2026-04-28
    tags: [migration, kubernetes]
    sources: ["acme-k8s-migration.pdf"]
    ---
    # Source: Acme K8s Migration Report


    ---END FILE---

    ---FILE: wiki/entities/alice-smith.md---
    ---
    type: entity
    title: "Alice Smith"
    created: 2026-04-28
    updated: 2026-04-28
    tags: [engineer, migration-lead]
    related: [[acme-corp]]
    sources: ["acme-k8s-migration.pdf"]
    ---
    # Alice Smith


    [[acme-corp]]
    ---END FILE---

    ---FILE: wiki/entities/acme-corp.md---
    ---
    type: entity
    title: "Acme Corp"
    created: 2026-04-28
    updated: 2026-04-28
    tags: [company, technology]
    related: [[alice-smith]]
    sources: ["acme-k8s-migration.pdf"]
    ---
    # Acme Corp


    [[alice-smith]]
    ---END FILE---

    ---FILE: wiki/concepts/microservices-architecture.md---
    ---
    type: concept
    created: 2026-04-28
    updated: 2026-04-28
    tags: [architecture, cloud]
    related: [[kubernetes]]
    sources: ["acme-k8s-migration.pdf"]
    ---


    ---END FILE---

    ---FILE: wiki/index.md---
    ---
    type: overview
    title: "Wiki Index"
    created: 2026-04-01
    updated: 2026-04-28
    ---
    # Wiki Index

    - [[alice-smith]]
    - [[acme-corp]]

    - [[microservices-architecture]]
    ---END FILE---

    OPTIONS: Create Page | Skip
    ---END REVIEW---
    ```




|------|------|------|



|------|------|





### 2.4 OpenKB




```mermaid
flowchart TB



    okb_step1 --> okb_step2
    okb_step1_long --> okb_step2



    style okb_step1 fill:#fcf,stroke:#333
    style okb_step1_long fill:#fcf,stroke:#333
    style okb_step2 fill:#fcf,stroke:#333
    style okb_step3 fill:#fcf,stroke:#333
    style okb_pi fill:#fcf,stroke:#333
```


|----------|----------|------|



|--------|------|------|-----|----------|





|----|--------|--------|


|----|------|




|----|------|



|------|--------|





|------|-------------|----------|------|











|------|----------|----------|




















|------|------|------|





```mermaid
flowchart TB
    ov_s1 --> ov_extract["ExtractLoop\n(SessionContextProvider)"]
    ov_s2 --> ov_extract
    ov_s3 --> ov_extract
    ov_memory --> ov_dream


    style ov_s1 fill:#ffe6cc,stroke:#333
    style ov_s2 fill:#ffe6cc,stroke:#333
    style ov_s3 fill:#ffe6cc,stroke:#333
    style ov_extract fill:#9f9,stroke:#333
    style ov_dream fill:#9f9,stroke:#333
    style ov_memory fill:#9cf,stroke:#333
    style ov_rc fill:#9cf,stroke:#333
    style ov_report fill:#9cf,stroke:#333
    style ov_bot fill:#ffc,stroke:#333
```



|------|------|------|












```python
class LinkType(str, Enum):
    RELATED_TO = "related_to"
    BELONGS_TO = "belongs_to"
    CAUSED_BY = "caused_by"
    DERIVED_FROM = "derived_from"
    CONTRADICTS = "contradicts"
    EVOLVED_FROM = "evolved_from"

class WikiLink(BaseModel):
    f: int                        # page_id A
    t: int                        # page_id B
```



```json
{
  "preferences": [
    {"page_id": 100, "topic": "Python code style", "content": "User dislikes type hints..."},
    {"page_id": 101, "topic": "Communication style", "content": "User prefers direct..."}
  ],
  "events": [
    {"page_id": 102, "event_name": "Code review", "content": "Caroline reviewed Python code..."}
  ],
  "links": [
    {"f": 100, "t": 3, "t_field": "content", "t_line_ranges": "3-5",
     "link_type": "belongs_to", "weight": 0.9, "match_text": "User",
    {"f": 102, "t": 100, "t_field": "content", "t_line_ranges": "1-2",
     "link_type": "related_to", "weight": 0.7, "match_text": "Python code",
  ]
}
```




```python
class StoredWikiLink(BaseModel):
```



```python
class PageIdMap:

    def get_or_assign(self, uri: str) -> int:

    def get_uri(self, page_id: int) -> Optional[str]:

    def next_new_page_id(self) -> int:
```





|------|----------------|---------------|



```json
[
  {
    "id": "link_1",
    "from_uri": "viking://user/caroline/memories/preferences/Python_code_style.md",
    "to_uri": "viking://user/caroline/memories/profile.md",
    "direction": "links",
    "link_type": "belongs_to",
    "weight": 0.9,
    "t_field": "content",
    "t_line_ranges": "3-5",
    "match_text": "User",
    "created_at": "2026-04-27T10:00:00.000Z"
  },
  {
    "id": "link_2",
    "from_uri": "viking://user/caroline/memories/events/2026/04/27/code_review.md",
    "to_uri": "viking://user/caroline/memories/preferences/Python_code_style.md",
    "direction": "backlinks",
    "link_type": "related_to",
    "weight": 0.7,
    "t_field": "content",
    "t_line_ranges": "1-2",
    "match_text": "Python code style",
    "created_at": "2026-04-27T10:00:00.000Z"
  }
]
```












```
```


| ------------------ | ------------ | ------------------------ |









```
```




```python
class LinkType(str, Enum):
```





|---|---|---|---|


|---|---|---|








|---|---|---|---|---|



```python
class MemoryTypeSchema(BaseModel):

    link_enabled: bool = Field(True, description="Whether linking is active for this type")
```




```yaml
memory_type: some_type
link_enabled: false
```





```
                
ExtractLoop:
                
resolve_operations():
                
MemoryUpdater.apply_operations():
```


|------|------|----|------|







```
    
    
```


|------|------|---------|



```yaml
memory_type: report_candidate
fields:
  - name: question
    field_type: string
    merge_op: patch
  - name: user_requirement
    field_type: string
    merge_op: patch
  - name: created_at
    field_type: string
    merge_op: patch
  - name: status
    field_type: string
    merge_op: patch
```


|-------|---------|



```




```


```yaml
dream_tasks:
  - input:
      source: entity
      scope: 1-hop-neighbors
    output:
      memory_type: report
  - input:
      source: conflict
    output:
      memory_type: report
```


```yaml
memory_type: report
fields:
  - name: question
    field_type: string
    merge_op: patch
  - name: answer
    field_type: string
    merge_op: patch
  - name: source_uris
    field_type: list
    merge_op: sum
  - name: conflicts
    field_type: list
    merge_op: sum
  - name: created_at
    field_type: string
    merge_op: patch
content_template: |
  # {{question}}


  {{answer}}


  {% for uri in source_uris %}
  - [{{uri|filename}}]({{uri|relative_path}})
  {% endfor %}

  {% if conflicts %}

  {% for c in conflicts %}
  - {{c}}
  {% endfor %}
  {% endif %}
```






```



```


|------|--------|------|







```
seed = {code_review.md(0.8), Python_style.md(0.7)}

  code_review.md [belongs_to, links, w=0.7] caroline.md
  Python_style.md [evolved_from, links, w=0.3] old_style.md


```






```


  caroline.md [belongs_to, links, w=0.7] Python_style.md: 0.7  0.85 = 0.60
  go_interest.md [evolved_from, links, w=0.3] Python_style.md: 0.3  0.85 = 0.26

```









|------|------|






|------|--------|----------|-----------------|-------------------|



| | GBrain | OpenClaw | nashsu_llm_wiki | OpenViking |
|---|---|---|---|---|
