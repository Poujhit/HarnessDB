
OpenViking 


|  |  |  | Token  |  |
|------|------|------|-----------|------|
| **L0** |  | `.abstract.md` | ~100 tokens |  |
| **L1** |  | `.overview.md` | ~2k tokens | Rerank  |
| **L2** |  | / |  |  |





- **** ~100 tokens
- **** Agent 


```markdown
API  OAuth 2.0JWT  API 
```

### API

```python
abstract = client.abstract("viking://resources/docs/auth")
```





- ****~1k tokens
- **** Agent 


```markdown

 API 

- **OAuth 2.0** (L2: oauth.md):  OAuth 
- **JWT ** (L2: jwt.md): 
- **API ** (L2: api-keys.md): 

- OAuth 2.0 
- JWT 

 `read("viking:
```

### API

```python
overview = client.overview("viking://resources/docs/auth")
```





- **** Token 
- ****
- ****

### API

```python
content = client.read("viking://resources/docs/auth/oauth.md")
```



- ****Parser SemanticQueue 
- **** L0/L1


|  |  |
|------|------|
| **SemanticProcessor** |  L0/L1 |
| **SessionCompressor** |  L0/L1 |


```
    
```

 L0  L1 




```
viking://resources/docs/auth/
 .abstract.md          # L0: ~100 tokens
 .overview.md          # L1: ~1k tokens
 .relations.json
 oauth.md
 jwt.md
 api-keys.md
```


- **L0/L1**Markdown
- **L2**

L0/L1 

```markdown
 OAuth 



- Google OAuth 
- GitHub OAuth 
- /

1920x1080PNG
```



```
...
  /
     .abstract.md
     .overview.md
     content.md
     1-/               
         .abstract.md
         .overview.md
         .md
         .mp4
         /
             _0s-30s.mp4
             _30s-60s.mp4
```




|  |  |
|------|----------|
|  | L0 |
|  | L1 |
|  | L2 |
|  LLM  | L1 |


```python
overview = client.overview(uri)

if needs_more_detail(overview):
    content = client.read(uri)
```


- [](./01-architecture.md) - 
- [](./02-context-types.md) - 
- [Viking URI](./04-viking-uri.md) - URI 
- [](./07-retrieval.md) - 
- [](./06-extraction.md) - L0/L1 
