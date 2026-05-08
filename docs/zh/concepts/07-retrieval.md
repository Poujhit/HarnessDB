
OpenViking  +  + Rerank


```
      Rerank  
                              
     TypedQuery      
```

## find() vs search()

|  | find() | search() |
|------|--------|----------|
|  |  |  |
|  |  |  LLM  |
|  |  | 0-5  TypedQuery |
|  |  |  |
|  |  |  |


```python
results = await client.find(
    "OAuth ",
    target_uri="viking://resources/"
)

results = await client.search(
    " RFC ",
    session_info=session
)
```


IntentAnalyzer  LLM  0-5  TypedQuery


- 
-  5 
- 


```python
@dataclass
class TypedQuery:
    query: str
    context_type: ContextType  # MEMORY/RESOURCE/SKILL
    intent: str
    priority: int
```


|  |  |  |
|------|------|------|
| **skill** |  | " RFC "" PDF " |
| **resource** |  | "RFC ""API " |
| **memory** | "XX" | "" |


- **0 **
- **** +  + 


HierarchicalRetriever 


```
Step 1:  context_type 
        
Step 2: 
        
Step 3:  + Rerank 
        
Step 4: 
        
Step 5:  MatchedContext
```


| context_type |  |
|--------------|--------|
| MEMORY | `viking://user/memories`, `viking://agent/memories` |
| RESOURCE | `viking://resources` |
| SKILL | `viking://agent/skills` |


```python
while dir_queue:
    current_uri, parent_score = heapq.heappop(dir_queue)

    results = await search(parent_uri=current_uri)

    for r in results:
        final_score = score_propagation_alpha * embedding_score + (1 - score_propagation_alpha) * parent_score

        if final_score > threshold:
            collected.append(r)

            if not r.is_leaf:
                heapq.heappush(dir_queue, (r.uri, final_score))

    if topk_unchanged_for_3_rounds:
        break
```


|  |  |  |
|------|-----|------|
| `retrieval.score_propagation_alpha` | 0.5 | `0.5`  50%  + 50%  |
| `MAX_CONVERGENCE_ROUNDS` | 3 |  |
| `GLOBAL_SEARCH_TOPK` | 10 |  |
| `MAX_RELATIONS` | 5 |  |


Rerank  THINKING 


-  Rerank AK/SK
-  THINKING search() 
-  rerank  API 


```python
if rerank_client and mode == THINKING:
    scores = rerank_client.rerank_batch(query, documents)
else:
    scores = [r["_score"] for r in results]
```


1. ****
2. ****


|  |  |
|------|------|
| Volcengine | doubao-seed-rerank |


### MatchedContext

```python
@dataclass
class MatchedContext:
    uri: str
    context_type: ContextType
    is_leaf: bool
    abstract: str
    score: float
    relations: List[RelatedContext]
```

### FindResult

```python
@dataclass
class FindResult:
    memories: List[MatchedContext]
    resources: List[MatchedContext]
    skills: List[MatchedContext]
    query_plan: Optional[QueryPlan]
    query_results: Optional[List[QueryResult]]
    total: int
```


- [](./01-architecture.md) - 
- [](./05-storage.md) - 
- [](./03-context-layers.md) - L0/L1/L2 
- [](./02-context-types.md) - 
