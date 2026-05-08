
OpenViking 


|  | find | search |
|------|------|--------|
|  |  |  |
|  |  |  |
|  |  |  |
|  | 10 | 10 |
|  |  |  |




```
  search L0 L1 
```

1. **** search
2. **** Embedding 
3. ****
4. **** top-k 


### find()




`find()` HierarchicalRetriever L0  L1/L2 

****
1. 
2.  URI 
3. 
4. 
5. 

****
- `openviking_cli/client/sync_http.py:SyncHTTPClient.find()` - Python SDK HTTP
- `openviking/retrieve/hierarchical_retriever.py:HierarchicalRetriever.retrieve()` - 
- `openviking/server/routers/search.py:find()` - HTTP 
- `crates/ov_cli/src/commands/search.rs:find()` - Rust CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| query | str |  | - |  |
| target_uri | str \| List[str] |  | "" |  URI  |
| limit | int |  | 10 |  |
| node_limit | int |  | None |  HTTP  limit |
| score_threshold | float |  | None |  |
| filter | Dict |  | None |  |
| since | str |  | None |  `2h`  ISO 8601 / `YYYY-MM-DD` UTC CLI `--after`  |
| until | str |  | None |  `30m`  ISO 8601 / `YYYY-MM-DD` UTC CLI `--before`  |
| time_field | "updated_at" \| "created_at" |  | "updated_at" | since/until  |
| include_provenance | bool |  | False |  provenance / query-plan  |
| telemetry | bool \| object |  | False |  |

**FindResult **

```python
class FindResult:
    memories: List[MatchedContext]
    resources: List[MatchedContext]
    skills: List[MatchedContext]
    query_plan: Optional[QueryPlan]
    query_results: Optional[List[QueryResult]]
    total: int
```

**MatchedContext **

```python
class MatchedContext:
    uri: str                         # Viking URI
    context_type: ContextType
    level: int
    abstract: str
    overview: Optional[str]
    category: str
    score: float
    match_reason: str
    relations: List[RelatedContext]
```


**HTTP API**

```
POST /api/v1/search/find
```

```bash
curl -X POST http://localhost:1933/api/v1/search/find \
    -H "Content-Type: application/json" \
    -H "X-API-Key: your-key" \
    -d '{
        "query": "how to authenticate users",
        "limit": 10
    }'
```

** Target URI **

```bash
curl -X POST http://localhost:1933/api/v1/search/find \
    -H "Content-Type: application/json" \
    -H "X-API-Key: your-key" \
    -d '{
        "query": "authentication",
        "target_uri": "viking://resources",
        "since": "7d",
        "time_field": "created_at"
    }'
```

**Python SDK**

```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933", api_key="your-key")
client.initialize()

results = client.find("how to authenticate users")

recent_emails = client.find(
    "invoice",
    target_uri="viking://resources/email",
    since="7d",
    time_field="created_at",
)

for ctx in results.resources:
    print(f"URI: {ctx.uri}")
    print(f"Score: {ctx.score:.3f}")
    print(f"Type: {ctx.context_type}")
    print(f"Abstract: {ctx.abstract[:100]}...")
    print("---")
```

** Target URI **

```python
results = client.find(
    "authentication",
    target_uri="viking://resources"
)

results = client.find(
    "preferences",
    target_uri="viking://user/memories"
)

results = client.find(
    "web search",
    target_uri="viking://agent/skills"
)

results = client.find(
    "API endpoints",
    target_uri="viking://resources/my-project"
)
```

**CLI**

```bash
openviking find "how to authenticate users"

openviking find "how to authenticate users" --uri "viking://resources"

openviking find "invoice" --after 7d

openviking find "how to authenticate users" --limit 20
```

****

```json
{
    "status": "ok",
    "result": {
        "memories": [],
        "resources": [
            {
                "context_type": "resource",
                "uri": "viking://resources/01-overview/API_Overview/Documentation_Reading_P_2c6ae38b.md",
                "level": 2,
                "score": 0.12808319406977778,
                "category": "",
                "match_reason": "",
                "relations": [],
                "abstract": "This document is an API documentation reading plan that outlines the structure of subsequent API reference materials organized by functional module. Main sections or topics covered include resource management API, search API, file system operations, ses...",
                "overview": null
            },
            {
                "context_type": "resource",
                "uri": "viking://resources/01-overview/API_Overview/API_Endpoints/.abstract.md",
                "level": 0,
                "score": 0.12054087276495282,
                "category": "",
                "match_reason": "",
                "relations": [],
                "abstract": "This directory contains structured API reference documentation for the OpenViking platform, compiling detailed HTTP endpoint specifications for core and extended platform capabilities. It covers functional modules including system health checks, semanti...",
                "overview": null
            }
        ],
        "skills": [],
        "total": 2
    }
}
```

---

### search()




`search()`  `find()` 

****
1.  session_id
2. 
3. 
4.  `find()` 
5. 

****
- `openviking_cli/client/sync_http.py:SyncHTTPClient.search()` - Python SDK HTTP
- `openviking/retrieve/hierarchical_retriever.py:HierarchicalRetriever.retrieve()` - 
- `openviking/server/routers/search.py:search()` - HTTP 
- `crates/ov_cli/src/commands/search.rs:search()` - Rust CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| query | str |  | - |  |
| target_uri | str \| List[str] |  | "" |  URI  |
| session | Session |  | None | SDK|
| session_id | str |  | None |  IDHTTP|
| limit | int |  | 10 |  |
| node_limit | int |  | None |  HTTP  limit |
| score_threshold | float |  | None |  |
| filter | Dict |  | None |  |
| since | str |  | None |  `2h`  ISO 8601 / `YYYY-MM-DD` UTC CLI `--after`  |
| until | str |  | None |  `30m`  ISO 8601 / `YYYY-MM-DD` UTC CLI `--before`  |
| time_field | "updated_at" \| "created_at" |  | "updated_at" | since/until  |
| include_provenance | bool |  | False |  provenance / query-plan  |
| telemetry | bool \| object |  | False |  |


**HTTP API**

```
POST /api/v1/search/search
```

```bash
curl -X POST http://localhost:1933/api/v1/search/search \
    -H "Content-Type: application/json" \
    -H "X-API-Key: your-key" \
    -d '{
        "query": "best practices",
        "session_id": "abc123",
        "since": "2h",
        "time_field": "updated_at",
        "limit": 10
    }'
```

****

```bash
curl -X POST http://localhost:1933/api/v1/search/search \
    -H "Content-Type: application/json" \
    -H "X-API-Key: your-key" \
    -d '{
        "query": "how to implement OAuth 2.0 authorization code flow"
    }'
```

**Python SDK**

```python
import openviking as ov
from openviking.message import TextPart

client = ov.SyncHTTPClient(url="http://localhost:1933", api_key="your-key")
client.initialize()

session = client.session()
session.add_message("user", [
    TextPart(text="I'm building a login page with OAuth")
])
session.add_message("assistant", [
    TextPart(text="I can help you with OAuth implementation.")
])

results = client.search(
    "best practices",
    session=session,
    since="2h"
)

for ctx in results.resources:
    print(f"Found: {ctx.uri}")
    print(f"Abstract: {ctx.abstract[:200]}...")
```

****

```python
results = client.search(
    "how to implement OAuth 2.0 authorization code flow"
)

for ctx in results.resources:
    print(f"Found: {ctx.uri} (score: {ctx.score:.3f})")
```

**CLI**

```bash
openviking search "best practices" --session-id abc123

openviking search "watch vs scheduled" --after 2026-03-15 --before 2026-03-20

openviking search "how to implement OAuth 2.0 authorization code flow"
```

****

```json
{
    "status": "ok",
    "result": {
        "memories": [],
        "resources": [
            {
                "context_type": "resource",
                "uri": "viking://resources/docs/oauth-best-practices",
                "level": 1,
                "score": 0.95,
                "category": "",
                "match_reason": "Context-aware match: OAuth login best practices",
                "relations": [],
                "abstract": "OAuth 2.0 best practices for login pages...",
                "overview": "This guide covers OAuth 2.0 best practices including secure token handling, redirect URI validation, and state parameter usage..."
            }
        ],
        "skills": [],
        "query_plan": {
            "reasoning": "User is asking about OAuth implementation best practices, expanding to related security topics",
            "queries": [
                {
                    "query": "OAuth 2.0 best practices",
                    "context_type": "resource",
                    "intent": "Find OAuth 2.0 implementation guidelines",
                    "priority": 3
                },
                {
                    "query": "login page security",
                    "context_type": "resource",
                    "intent": "Find login page security recommendations",
                    "priority": 2
                }
            ]
        },
        "total": 1
    }
}
```

---

### grep()




`grep()` grep 

****
1.  URI 
2. 
3. 
4. 

****
- `openviking_cli/client/sync_http.py:SyncHTTPClient.grep()` - Python SDK HTTP
- `openviking/server/routers/search.py:grep()` - HTTP 
- `crates/ov_cli/src/commands/search.rs:grep()` - Rust CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|
| uri | str |  | - |  Viking URI |
| pattern | str |  | - | |
| case_insensitive | bool |  | False |  |
| node_limit | int |  | None |  |
| exclude_uri | str |  | None |  URI  |
| level_limit | int |  | 5 |  |


**HTTP API**

```
POST /api/v1/search/grep
```

```bash
curl -X POST http://localhost:1933/api/v1/search/grep \
    -H "Content-Type: application/json" \
    -H "X-API-Key: your-key" \
    -d '{
        "uri": "viking://resources",
        "pattern": "authentication",
        "case_insensitive": true
    }'
```

**Python SDK**

```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933", api_key="your-key")
client.initialize()

results = client.grep(
    "viking://resources",
    "authentication",
    case_insensitive=True
)

print(f"Found {results['count']} matches")
for match in results['matches']:
    print(f"  {match['uri']}:{match['line']}")
    print(f"    {match['content']}")
```

**CLI**

```bash
openviking grep viking://resources "authentication"

openviking grep viking://resources "authentication" --ignore-case

openviking grep viking://resources "TODO" --level-limit 3
```

****

```json
{
    "status": "ok",
    "result": {
        "matches": [
            {
                "uri": "viking://resources/docs/auth.md",
                "line": 15,
                "content": "User authentication is handled by..."
            }
        ],
        "count": 1
    },
    "time": 0.1
}
```

---

### glob()

 glob 


`glob()`  URI Unix shell  glob 

****
- `*` 
- `**` 
- `?` 
- `[]` 

****
- `openviking_cli/client/sync_http.py:SyncHTTPClient.glob()` - Python SDK HTTP
- `openviking/server/routers/search.py:glob()` - HTTP 
- `crates/ov_cli/src/commands/search.rs:glob()` - Rust CLI 


****

|  |  |  |  |  |
|------|------|------|--------|------|


**HTTP API**

```
POST /api/v1/search/glob
```

```bash
curl -X POST http://localhost:1933/api/v1/search/glob \
    -H "Content-Type: application/json" \
    -H "X-API-Key: your-key" \
    -d '{
        "pattern": "**/*.md",
        "uri": "viking://resources"
    }'
```

**Python SDK**

```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933", api_key="your-key")
client.initialize()

results = client.glob("**/*.md", "viking://resources")
print(f"Found {results['count']} markdown files:")
for uri in results['matches']:
    print(f"  {uri}")

results = client.glob("**/*.py", "viking://resources")
print(f"Found {results['count']} Python files")
```

**CLI**

```bash
openviking glob "**/*.md" --uri viking://resources

openviking glob "**/*.py"
```

****

```json
{
    "status": "ok",
    "result": {
        "matches": [
            "viking://resources/docs/api.md",
            "viking://resources/docs/guide.md"
        ],
        "count": 2
    },
    "time": 0.1
}
```

---



 L0 

**Python SDK**

```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933", api_key="your-key")
client.initialize()

results = client.find("authentication")

for ctx in results.resources:
    print(f"Abstract: {ctx.abstract}")

    if ctx.level < 2:
        overview = client.overview(ctx.uri)
        print(f"Overview: {overview[:500]}...")
    else:
        content = client.read(ctx.uri)
        print(f"File content: {content}")
```

**HTTP API**

```bash
curl -X POST http://localhost:1933/api/v1/search/find \
    -H "Content-Type: application/json" \
    -H "X-API-Key: your-key" \
    -d '{"query": "authentication"}'

curl -X GET "http://localhost:1933/api/v1/content/overview?uri=viking://resources/docs/auth" \
    -H "X-API-Key: your-key"

curl -X GET "http://localhost:1933/api/v1/content/read?uri=viking://resources/docs/auth.md" \
    -H "X-API-Key: your-key"
```


**Python SDK**

```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933", api_key="your-key")
client.initialize()

results = client.find("OAuth implementation")

for ctx in results.resources:
    print(f"Found: {ctx.uri}")

    relations = client.relations(ctx.uri)
    for rel in relations:
        print(f"  Related: {rel['uri']} - {rel['reason']}")
```

**HTTP API**

```bash
curl -X GET "http://localhost:1933/api/v1/relations?uri=viking://resources/docs/auth" \
    -H "X-API-Key: your-key"
```



```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933", api_key="your-key")
client.initialize()

results = client.find("OAuth 2.0 authorization code flow implementation")

results = client.find("auth")
```


```python
import openviking as ov

client = ov.SyncHTTPClient(url="http://localhost:1933", api_key="your-key")
client.initialize()

results = client.find(
    "error handling",
    target_uri="viking://resources/my-project"
)
```


```python
import openviking as ov
from openviking.message import TextPart

client = ov.SyncHTTPClient(url="http://localhost:1933", api_key="your-key")
client.initialize()

session = client.session()
session.add_message("user", [
    TextPart(text="I'm building a login page")
])

results = client.search("best practices", session=session)
```


- [](02-resources.md) - 
- [](05-sessions.md) - 
- [](../concepts/03-context-layers.md) - L0/L1/L2
