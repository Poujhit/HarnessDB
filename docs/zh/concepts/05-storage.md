
OpenViking 


```

            VikingFS (URI )         
    URI             

        
                         
  
               AGFS       
   ()         ()    
  
```


|  |  |  |
|--------|------|----------|
| **AGFS** |  | L0/L1/L2  |
| **** |  | URI |


1. ****AGFS 
2. ****
3. **** AGFS 
4. **** AGFS 
> AGFS  Rust RAGFS


VikingFS  URI 


```
viking://resources/docs/auth    /local/resources/docs/auth
viking://user/memories          /local/user/memories
viking://agent/skills           /local/agent/skills
```


|  |  |
|------|------|
| `read(uri)` |  |
| `write(uri, data)` |  |
| `mkdir(uri)` |  |
| `rm(uri)` | / |
| `mv(old, new)` | / URI |
| `abstract(uri)` |  L0  |
| `overview(uri)` |  L1  |
| `relations(uri)` |  |
| `find(query, uri)` |  |


VikingFS  `.relations.json` 

```python
viking_fs.link(
    from_uri="viking://resources/docs/auth",
    uris=["viking://resources/docs/security"],
    reason=""
)

relations = viking_fs.relations("viking://resources/docs/auth")
```


AGFS  POSIX 


|  |  |  |
|------|------|------|
| `localfs` |  | `path` |
| `s3fs` | S3  | `bucket`, `endpoint` |
| `memory` |  | - |




```
viking://resources/docs/auth/
 .abstract.md
 .overview.md
 .relations.json
 *.md
```





|  |  |  |
|------|------|------|
| `id` | string |  |
| `uri` | string |  URI |
| `parent_uri` | string |  URI |
| `context_type` | string | resource/memory/skill |
| `is_leaf` | bool |  |
| `vector` | vector |  |
| `sparse_vector` | sparse_vector |  |
| `abstract` | string | L0  |
| `name` | string |  |
| `description` | string |  |
| `created_at` | string |  |
| `active_count` | int64 |  |


```python
index_meta = {
    "IndexType": "flat_hybrid",
    "Distance": "cosine",
    "Quant": "int8",
}
```


|  |  |
|------|------|
| `local` |  |
| `http` | HTTP  |
| `volcengine` |  VikingDB |


VikingFS  AGFS 


```python
viking_fs.rm("viking://resources/docs/auth", recursive=True)
```


```python
viking_fs.mv(
    "viking://resources/docs/auth",
    "viking://resources/docs/authentication"
)
```


- [](./01-architecture.md) - 
- [](./03-context-layers.md) - L0/L1/L2 
- [Viking URI](./04-viking-uri.md) - URI 
- [](./07-retrieval.md) - 
