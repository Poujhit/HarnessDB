
OpenViking 


```
  Parser  TreeBuilder  SemanticQueue  
                                    
                 L0/L1 
        ( LLM)         (LLM )
```

****Parser  LLM


Parser 


|  |  |  |  |
|------|--------|--------|------|
| Markdown | MarkdownParser | .md, .markdown |  |
|  | TextParser | .txt |  |
| PDF | PDFParser | .pdf |  |
| HTML | HTMLParser | .html, .htm |  |
|  | CodeRepositoryParser | github  |  `.gitignore`  |
|  | ImageParser | .png, .jpg  |  |
|  | AudioParser | .mp3, .wav  |  |
|  | VideoParser | .mp4, .avi  |  |


```python
parse_result = registry.parse("/path/to/doc.md")

parse_result.temp_dir_path  # viking://temp/abc123
```


```
 document_tokens <= 1024:
     
:
     
      < 512 tokens  
      > 1024 tokens  
```


```python
ParseResult(
    temp_dir_path: str,
    source_format: str,    # pdf/markdown/html
    parser_name: str,
    parse_time: float,
    meta: Dict,
)
```


TreeBuilder  AGFS


```python
building_tree = tree_builder.finalize_from_temp(
    temp_dir_path="viking://temp/abc123",
    scope="resources",  # resources/user/agent
)
```


1. **** 1 
2. ** URI** scope  URI
3. **** AGFS
4. ****
5. **** SemanticMsg 


| scope |  URI |
|-------|----------|
| resources | `viking://resources` |
| user | `viking://user` |
| agent | `viking://agent` |


SemanticQueue  L0/L1 


```python
SemanticMsg(
    id: str,           # UUID
    uri: str,
    context_type: str, # resource/memory/skill
    status: str,       # pending/processing/completed
)
```


```
    
```


1. **** 10
2. **** .abstract.md
3. ** .overview.md**LLM  L1 
4. ** .abstract.md** overview  L0 
5. **** AGFS
6. **** Context  EmbeddingQueue


|  |  |  |
|------|--------|------|
| `max_concurrent_llm` | 10 |  LLM  |
| `max_images_per_call` | 10 |  VLM  |
| `max_sections_per_call` | 20 |  VLM  |


OpenViking  tree-sitter  AST  LLM 


 `ov.conf`  `code_summary_mode` [](../guides/01-configuration.md

|  |  |
|------|------|
| `"ast"` |  100  LLM **** |
| `"llm"` |  LLM  |
| `"ast_llm"` |  AST  LLM  |




-  docstring
- import 
- `ast`  docstring `ast_llm`  docstring
- 


 extractor tree-sitter 

|  |  |
|------|------|
| Python |  |
| JavaScript / TypeScript |  |
| Rust |  |
| Go |  |
| Java |  |
| C / C++ |  |

 fallback  LLM


 LLM

- 
-  < 100
- AST 
- 


```
openviking/parse/parsers/code/ast/
 extractor.py
 skeleton.py
 languages/
```



|  | Resource | Memory | Skill |
|------|----------|--------|-------|
| **Parser** |  |  |  |
| ** URI** | `viking://resources` | `viking://user/memories` | `viking://agent/skills` |
| **TreeBuilder scope** | resources | user/agent | agent |
| **SemanticMsg type** | resource | memory | skill |


```python
await client.add_resource(
    "/path/to/doc.pdf",
    reason="API "
)

```


```python
await client.add_skill({
    "name": "search-web",
    "content": "# search-web\\n..."
})

```


```python
await session.commit()

```


- [](./01-architecture.md) - 
- [](./03-context-layers.md) - L0/L1/L2 
- [](./05-storage.md) - AGFS 
- [](./08-session.md) - 
