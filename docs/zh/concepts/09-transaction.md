
OpenViking ******Redo Log** `rm``mv``add_resource``session.commit` VikingFSVectorDBQueueManager 


OpenViking FS VectorDB 

> ****


1. ****
2. ****
3. **** LockContext  undo/journal/commit 
4. ** session_memory ** RedoLog 
5. **Queue **SemanticQueue/EmbeddingQueue  enqueue 


```
Service Layer (rm / mv / add_resource / session.commit)
    |
    v
+--[LockContext ]-------+
|                                       |
|  1.  LockHandle                  |
|  2.  +         |
|  3. FS + VectorDB        |
|  4.                            |
|                                       |
|      |
+---------------------------------------+
    |
    v
Storage Layer (VikingFS, VectorDB, QueueManager)
```



**PathLock**  POINT  SUBTREE  fencing token  TOCTOU 

**LockHandle** 

```python
@dataclass
class LockHandle:
    id: str
    locks: list[str]
    created_at: float
    last_active_at: float
```

**LockManager** 
- / LockHandle
- 
-  RedoLog 

**LockContext** /

```python
from openviking.storage.transaction import LockContext, get_lock_manager

async with LockContext(get_lock_manager(), [path], lock_mode="point") as handle:
    ...
```


 `session.commit` 

```
/local/_system/redo/{task_id}/redo.json
```

Memory    archive 


### rm(uri)

|  |  |
|------|------|
|  ->  ->  | **** ->  |

****
- ****`lock_mode="subtree"`
- ****`lock_mode="point"`



```
1. 
2. 
3.  VectorDB  -> 
4.  FS 
5. 
```

VectorDB  -> FS  -> VectorDB 

### mv(old_uri, new_uri)

|  |  |
|------|------|
|  ->  |  copy  |

**** `lock_mode="mv"` 
- **** SUBTREE 
- **** POINT 



```
1.  src_is_dir
2.  mv  src_is_dir  SUBTREE  POINT
3. Copy 
4.  cp 
5.  VectorDB  URI
   -  -> 
6. 
7. 
```

### add_resource

|  |  |
|------|------|
|  ->  |  |
| / rm  ->  |  SUBTREE  |

****target   `ResourceProcessor.process_resource` Phase 3.5 

```
1.  POINT  final_uri 
2. agfs.mv  -> 
3.  SUBTREE  final_uri POINT 
4.  POINT 
5. 
6.  SemanticMsg(lifecycle_lock_handle_id=...) -> DAG  final 
7. DAG  lock_expire/2  token  handle 
8. DAG  +  embedding  ->  SUBTREE 
```

 `rm`  SUBTREE  `ResourceBusyError`

****target  temp 

```
1.  SUBTREE  target_uri
2.  SemanticMsg(uri=temp, target_uri=final, lifecycle_lock_handle_id=...)
3. DAG  temp 
4. DAG  sync_diff_callback  move_temp_to_target_callback
5. callback  ->  SUBTREE 
```

DAG callback  `VikingFS.rm`  `VikingFS.mv` 

****SemanticMsg  QueueFS  `SemanticProcessor`  `lifecycle_lock_handle_id`  handle  SUBTREE 

### session.commit()

|  |  |
|------|------|
|  archive  ->  | Phase 1 archive + Phase 2 RedoLog |

LLM 5s~60s+

```
Phase 1  
  1. LLM
  2.  archivehistory/archive_N/messages.jsonl + 
  3.  messages.jsonl
  4. 

Phase 2   + RedoLog
  1.  redo archive_urisession_uri
  2.  memoriesLLM
  3. 
  4.  relations
  5.  enqueue SemanticQueue
  6.  redo 
```

****

|  |  |  |
|-----------|------|---------|
| Phase 1  archive  |  | archive  commit  history/  index |
| Phase 1 archive  messages  |  | archive  + messages  =  |
| Phase 2 / | redo  |  archive ++ |
| Phase 2  | redo  |  |

## LockContext

`LockContext` ****

```python
from openviking.storage.transaction import LockContext, get_lock_manager

lock_manager = get_lock_manager()

async with LockContext(lock_manager, [path], lock_mode="point"):
    pass

async with LockContext(lock_manager, [path], lock_mode="subtree"):
    pass

async with LockContext(lock_manager, [src], lock_mode="mv", mv_dst_parent_path=dst):
    pass
```

****

| lock_mode |  |  |
|-----------|------|------|
| `point` |  |  SUBTREE  |
| `subtree` |  |  SUBTREE  |
| `mv` |  |  SUBTREE  POINT  `src_is_dir`  |

****`__aexit__`  `LockAcquisitionError`




| |  POINT |  SUBTREE |  POINT |  SUBTREE |
|---|---|---|---|---|
| **POINT** |  |  |  |  |
| **SUBTREE** |  |  |  |  |

- **POINT (P)** SUBTREE 
- **SUBTREE (S)******



`{path}/.path.ovlock`

Fencing Token
```
{handle_id}:{time_ns}:{lock_type}
```

 `lock_type`  `P`POINT `S`SUBTREE


```
200ms
    1. 
    2. 
       -  -> 
       -  -> 
    3.  SUBTREE 
       -  -> 
       -  -> 
    4.  POINT (P) 
    5. TOCTOU  SUBTREE 
       -  (timestamp, handle_id)
       -  timestamp/handle_id
       - 
    6. fencing token 
    7. 

 0 =  LockAcquisitionError
```


```
200ms
    1. 
    2. 
       -  -> 
       -  -> 
    3.  SUBTREE 
       -  -> 
       -  -> 
    4. 
       -  -> 
       -  -> 
    5.  SUBTREE (S) 
    6. TOCTOU 
       -  (timestamp, handle_id)
       -  timestamp/handle_id
       - 
    7. fencing token 
    8. 

 0 =  LockAcquisitionError
```


****PathLock  fencing token  `lock_expire` 300s

****LockManager  60  LockHandle `lock_expire`  handle 

**** stale lock 


`LockManager.start()`  `/local/_system/redo/` 

|  |  |
|------|---------|
| session_memory  |  archive  +  + enqueue |
|  |  AGFS stale  300s |
| enqueue  worker  | QueueFS SQLite worker  |
|  | L2  |


|  |  |  |
|---------|------|---------|
|  |  + stale  |  |
| add_resource  |  + SemanticProcessor  | worker  |
| session.commit Phase 2  | RedoLog  +  |  |
| enqueue  worker  | QueueFS SQLite  | worker  |
|  | L2  |  |


**** `LockAcquisitionError` `storage.transaction` 

```json
{
  "storage": {
    "transaction": {
      "lock_timeout": 5.0,
      "lock_expire": 300.0
    }
  }
}
```

|  |  |  |  |
|------|------|------|--------|
| `lock_timeout` | float | `0` = `> 0` =  | `0.0` |
| `lock_expire` | float |  refresh  | `300.0` |


 QueueFS  SQLite  enqueue 


- [](./01-architecture.md) - 
- [](./05-storage.md) - AGFS 
- [](./08-session.md) - 
- [](../guides/01-configuration.md) - 
