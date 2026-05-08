
OpenViking  **Code Parser** 


|  |  |  |
|------|------|------|
| **** |  |  Chunking  |
| **** | 1:1  |  Viking URI  |
| **** |  | Parser SemanticProcessor  |
| **** |  |  |




1.  ****KB <10k tokens
2.  ****Directory Structure
3.  ****
4.  ****DocStringImport 


 OpenViking 


 `OpenViking` 

```python
client.add_resource(
    "https://github.com/volcengine/OpenViking",
    target="viking://resources/github/volcengine/OpenViking"
)
```



```text
viking://resources/github/volcengine/OpenViking/
 .abstract.md
 .overview.md
 docs/
    .abstract.md
    .overview.md
    zh/...
    en/...
 src/
    .abstract.md
    .overview.md
    index/
        .abstract.md
        .overview.md
        index/
            .abstract.md
            .overview.md
            index_engine.cpp
            ...
 openviking/
     .abstract.md
     .overview.md
     ...
```

 `.abstract.md`  `.overview.md` 
*   `.abstract.md`
*   `.overview.md`


*   **L0 (Abstract)**
*   **L1 (Overview)**/
*   **L2 (Detail)******


1. 
2. 
   - ****".md"".txt"".rst" ****""
   - ****.mp4, .mov, .avi .mp3, .wav, .m4a ****
3.  .git __pycache__  `.gitignore` 
4. 
5.  Viking URI 



 `URLTypeDetector` 

*   **** URL  GitHub/GitLab  `https:
*   ****
    *   **Git Clone** `git clone
    *   **Zip Download** `main.zip`  `master.zip`
*   **** `.git`, `.idea`, `__pycache__`, `node_modules` 


 V5.0 

1.  ** (Parser Phase)**
    *    `viking:
    *   **** LLM  `add_resource` 
    *   

2.  ** (Semantic Phase)**
    *   `TreeBuilder`  `viking://resources/...`
    *    `SemanticMsg`  `SemanticQueue`
    *    `SemanticProcessor`  `.abstract.md`  `.overview.md`


```python
client.add_resource(
    "https://github.com/volcengine/OpenViking",
    target="viking://resources/github/volcengine/OpenViking",
    reason=" OpenViking "
)

results = client.find(
    "OpenViking  VikingDB ",
    target_uri="viking://resources/github/volcengine/OpenViking/OpenViking/docs/zh/"
)
```

> https://github.com/msgpack/msgpack-python





1. **** `.git`, `.idea`, `__pycache__`, `node_modules` 
2. **** `.pyc`, `.so`, `.dll`, `.exe`, `.bin` 
3. ****.mp4, .mov, .avi .mp3, .wav, .m4a 
4. ****`.md`, `.txt`, `.rst` ****""
5. ****
6. **** 10MB 


 `_detect_file_type()` 
- `"code"`.py, .java, .js, .cpp 
- `"documentation"`.md, .txt, .rst 
- `"other"`
- `"binary"` `IGNORE_EXTENSIONS` 


 `tests/misc/test_code_parser.py` 
- `IGNORE_DIRS` 
- `IGNORE_EXTENSIONS` 
- 
- 

- 
- 
- 
- 


*   [](docs/zh/concepts/context-types.md)
*   [Viking URI](docs/zh/concepts/viking-uri.md)
*   [](docs/zh/concepts/context-layers.md)
