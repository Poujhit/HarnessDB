# Viking URI

Viking URI  OpenViking 


```
viking://{scope}/{path}
```

- **scheme**:  `viking`
- **scope**: `resources``user``agent``session``temp`  `queue` 
- **path**: 


|  |  |  |  |
|--------|------|----------|--------|
| **resources** |  |  |  |
| **user** |  |  |  |
| **agent** | Agent  |  |  |
| **session** |  |  |  |
| **queue** |  |  |  |
| **temp** |  |  |  |

 API  CLI /
`resources``user``agent``session` URI `viking://`
`temp`  `queue`  API  URI 


Agent  URI  viking:

```
viking://
 session/{session_id}/
    .abstract.md
    .overview.md
    .meta.json
    messages.json
    checkpoints/
    summaries/
    .relations.json

 user/
    .abstract.md
    .overview.md
    memories/
        .overview.md
        preferences/
        entities/
        events/

 agent/
    .abstract.md
    .overview.md
    memories/
       .overview.md
       cases/
       patterns/
    instructions/
    skills/

 resources/{project}/
```



```
viking://resources/
viking://resources/my-project/
viking://resources/my-project/docs/
viking://resources/my-project/docs/api.md
```


```
viking://user/
viking://user/memories/
viking://user/memories/preferences/
viking://user/memories/preferences/coding
viking://user/memories/entities/
viking://user/memories/events/
```


```
viking://agent/
viking://agent/skills/
viking://agent/skills/search-web
viking://agent/memories/
viking://agent/memories/cases/
viking://agent/memories/patterns/
viking://agent/instructions/
```


```
viking://session/{session_id}/
viking://session/{session_id}/messages/
viking://session/{session_id}/tools/
viking://session/{session_id}/history/
```


Viking URI 


```
{namespace:key}
```

- **namespace**:  `calendar``env``user`
- **key**: 


`calendar` 

|  |  | 2026-05-07 |
|------|------|----------------------|
| `{calendar:today}` |  | `2026/05/07` |
| `{calendar:yesterday}` |  | `2026/05/06` |
| `{calendar:tomorrow}` |  | `2026/05/08` |
| `{calendar:year}` |  | `2026` |
| `{calendar:month}` |  | `05` |
| `{calendar:day}` |  | `07` |
| `{calendar:ym}` | / | `2026/05` |
| `{calendar:quarter}` | Q1-Q4 | `Q2` |
| `{calendar:yq}` | / | `2026/Q2` |
| `{calendar:week}` | ISO  | `18` |
| `{calendar:yw}` | /ISO  | `2026/w18` |


```python
viking://resources/emails/{calendar:today}/inbox

viking://resources/logs/{calendar:yesterday}/app.log

viking://resources/tasks/{calendar:tomorrow}/todo.md

viking://resources/logs/{calendar:year}/{calendar:month}/app.log

viking://resources/snapshots/{calendar:today}/
```


 API ****CLI/SDK  URI 


```bash
ov add-resource --parent-auto-create "viking://resources/emails/{calendar:today}/inbox" ./emails/*.eml

ov read "viking://resources/logs/{calendar:yesterday}/app.log"


ov add-resource --parent-auto-create "viking://resources/reports/{calendar:ym}" ./report.pdf
```


```
viking://
    {project}/
        {files...}

 user/
    memories/

    memories/
       cases/
       patterns/
    instructions/

    skills/
    memories/
    instructions/

 session/{session_id}/
     messages/
     tools/
     history/
```


- `isolate_agent_scope_by_user = false``viking://agent/{agent_id}/...`
- `isolate_agent_scope_by_user = true``viking://agent/{agent_id}/user/{user_id}/...`




```python
from openviking_cli.utils.uri import VikingURI

uri = VikingURI("viking://resources/docs/api")
print(uri.scope)      # "resources"
print(uri.full_path)  # "resources/docs/api"
```


```python
base = "viking://resources/docs/"
full = VikingURI(base).join("api.md").uri  # viking://resources/docs/api.md

uri = "viking://resources/docs/api.md"
parent = VikingURI(uri).parent.uri  # viking://resources/docs
```



```python
results = client.find(
    target_uri="viking://resources/"
)

results = client.find(
    target_uri="viking://user/memories/"
)

results = client.find(
    target_uri="viking://agent/skills/"
)
```


```python
entries = await client.ls("viking://resources/")

content = await client.read("viking://resources/docs/api.md")

abstract = await client.abstract("viking://resources/docs/")

overview = await client.overview("viking://resources/docs/")
```



|------|------|



```python
"viking://resources/docs/"

"viking://resources/docs/api.md"
```


```python
await client.add_resource(url, target="viking://resources/project/")

```


