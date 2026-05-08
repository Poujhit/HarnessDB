
OpenViking  **** Agent 


|  |  |  |  |
|------|------|----------|--------|
| **Resource** |  |  |  |
| **Memory** | Agent  |  | Agent  |
| **Skill** |  |  | Agent  |


 Agent 


- ****
- ****
- ****


- API 
- FAQ 
- 


```python
client.add_resource(
    "https://docs.example.com/api.pdf",
    reason="API "
)

results = client.find(
    "",
    target_uri="viking://resources/"
)
```


Agent Agent 


- **Agent ** Agent 
- **** Agent 
- ****  Agent 


|  |  |  |  |
|------|------|------|----------|
| **profile** | `user/memories/profile.md` |  |   |
| **preferences** | `user/memories/preferences/` |  |   |
| **entities** | `user/memories/entities/` |  |   |
| **events** | `user/memories/events/` |  |   |
| **cases** | `agent/memories/cases/` |  |   |
| **patterns** | `agent/memories/patterns/` |  |   |
| **tools** | `agent/memories/tools/` |  |   |
| **skills** | `agent/memories/skills/` |  |   |


```python
session = client.session()
await session.add_message("user", [{"type": "text", "text": ""}])
commit = await session.commit()
task = await client.get_task(commit["task_id"])

results = await client.find(
    "",
    target_uri="viking://user/memories/"
)
```


 Agent SkillsMCP


- ****
- ****
- ****Agent 


```
viking://agent/skills/{skill-name}/
 .abstract.md
 SKILL.md
 scripts

```


```python
await client.add_skill({
    "name": "search-web",
    "description": "",
    "content": "# search-web\n..."
})

results = await client.find(
    "",
    target_uri="viking://agent/skills/"
)
```


Agent

```python
results = await client.find("")

for ctx in results.memories:
    print(f": {ctx.uri}")
for ctx in results.resources:
    print(f": {ctx.uri}")
for ctx in results.skills:
    print(f": {ctx.uri}")
```


- [](./01-architecture.md) - 
- [](./03-context-layers.md) - L0/L1/L2 
- [Viking URI](./04-viking-uri.md) - URI 
- [](./08-session.md) - 
