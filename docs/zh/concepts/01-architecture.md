
OpenViking  AI Agent MemoryResourceSkill


```

                           OpenViking                                

                                                                            
                                                             
                                 Client                                   
                               (OpenViking)                               
                                                             
                                                                        
                                                             
                                 Service                                  
                                  Layer                                   
                                                             
                                                                           
                       
                                                                         
                                                                         
                              
      Retrieve                Session                 Parse          
     ()             ()             ()       
                                                                     
     search/find            add/used                         
                    commit                 L0/L1/L2          
     Rerank                commit                             
                              
                                                                        
                                                                
                                                                        
                                                          
                             Compressor                                
                             /                                  
                                                          
                                                                        
                        
                                                                          
        
                             Storage                                    
                  AGFS ()  +   ()                        
        
                                                                            

```


|  |  |  |
|------|------|---------|
| **Client** |  |  Service  |
| **Service** |  | FSServiceSearchServiceSessionServiceResourceServiceRelationServicePackServiceDebugService |
| **Retrieve** |  | IntentAnalyzerHierarchicalRetrieverRerank  |
| **Session** |  |  |
| **Parse** |  | PDF/MD/HTMLTreeBuilder |
| **Compressor** |  | 8 LLM  |
| **Storage** |  | VikingFS AGFS  |


Service  HTTP Server  CLI 

| Service |  |  |
|---------|------|----------|
| **FSService** |  | ls, mkdir, rm, mv, tree, stat, read, abstract, overview, grep, glob |
| **SearchService** |  | search, find |
| **SessionService** |  | session, sessions, commit, delete |
| **ResourceService** |  | add_resource, add_skill, wait_processed |
| **RelationService** |  | relations, link, unlink |
| **PackService** |  | export_ovpack, import_ovpack |
| **DebugService** |  | observer (ObserverService) |


OpenViking  [](./05-storage.md)

|  |  |  |
|--------|------|------|
| **AGFS** |  | L0/L1/L2  |
| **** |  | URI |



```
  Parser  TreeBuilder  AGFS  SemanticQueue  
```

1. **Parser** LLM 
2. **TreeBuilder** AGFS
3. **SemanticQueue** L0/L1
4. ****


```
      Rerank  
```

1. **** 0-5 
2. ****
3. **Rerank** + 
4. ****


```
        
```

1. ****
2. **** N 
3. **** L0/L1
4. **** 8 
5. **** AGFS + 





```python
client = OpenViking(path="./data")
```

-  AGFS 
- 
- 




```python
client = SyncHTTPClient(url="http://localhost:1933", api_key="xxx")
```

```bash
curl http://localhost:1933/api/v1/search/find \
  -H "X-API-Key: xxx" \
  -d '{"query": "how to use openviking"}'
```

- Server `openviking-server`
-  HTTP API 
-  HTTP 
-  [](../guides/03-deployment.md) 


|  |  |
|------|------|
| **** |  AGFS Rerank  |
| **** | L0/L1/L2  Token  |
| **** |  + Rerank  |
| **** |  AGFS  |


- [](./02-context-types.md) - Resource/Memory/Skill 
- [](./03-context-layers.md) - L0/L1/L2 
- [Viking URI](./04-viking-uri.md) - 
- [](./05-storage.md) - 
- [](./07-retrieval.md) - 
- [](./06-extraction.md) - 
- [](./08-session.md) - 
- [](./09-transaction.md) - 
- [](./10-encryption.md) - 
- [](./11-multi-tenant.md) - account / user / agent 
- [](./12-metrics.md) - `/metrics` 
- [](./13-privacy.md) - Skill
