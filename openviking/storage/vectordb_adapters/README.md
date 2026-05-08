
 `openviking/storage/vectordb_adapters`  OpenViking 

---


- 
- `find/search` 
-  Adapter 

- 
-  API 

---




1. **OpenViking **  
   

2. **Store/Backend**  
   

3. **Adapter **  
   local/http/volcengine/vikingdb/thirdparty

 3 

---




- 
  -  API//
  -  APIupsert/get/delete/search/aggregate
- 
  - AK/SKtokenheader
  -  must/range/and/or
  - dense/sparse

---





- `openviking/storage/vectordb_adapters/thirdparty_adapter.py`



- `ThirdPartyCollectionAdapter(CollectionAdapter)`



- `openviking/storage/vectordb_adapters/base.py`

---




1. `from_config(cls, config)`  
   -  `VectorDBBackendConfig`  adapter
   - collection  `config.name or "context"`

2. `_load_existing_collection_if_needed(self)`  
   -  collection handle
   -  `_collection is None`

3. `_create_backend_collection(self, meta)`  
   -  schema  collection  handle

---




- `_sanitize_scalar_index_fields(...)`
- `_build_default_index_meta(...)`

 adapter 

---




- `openviking/storage/vectordb_adapters/factory.py`

 `_ADAPTER_REGISTRY` 

```python
"thirdparty": ThirdPartyCollectionAdapter
```

 `create_collection_adapter(config)` 

---


 backend `backend: thirdparty`endpoint/auth/region 


- `create_collection`  name  collection
-  collection_name

---


 Adapter `backend` 
 `custom_params` 

 `ov.conf`  

```json
{
  "storage": {
    "vectordb": {
      "backend": "tests.storage.mock_backend.MockCollectionAdapter",
      "name": "mock_test_collection",
      "custom_params": {
        "custom_param1": "val1",
        "custom_param2": 123
      }
    }
  }
}
```


1. `backend`:  Adapter  Python  `my_project.adapters.MyAdapter`
2. `custom_params`: Adapter  `from_config`  `config.custom_params` 



---


- Adapter 
- 
-  adapter 


- ** DSL **
- ****

---


```python
from __future__ import annotations
from typing import Any, Dict

from openviking.storage.vectordb_adapters.base import CollectionAdapter

class ThirdPartyCollectionAdapter(CollectionAdapter):
    def __init__(self, *, endpoint: str, token: str, collection_name: str):
        super().__init__(collection_name=collection_name)
        self.mode = "thirdparty"
        self._endpoint = endpoint
        self._token = token

    @classmethod
    def from_config(cls, config: Any):
        if not config.thirdparty or not config.thirdparty.endpoint:
            raise ValueError("ThirdParty backend requires endpoint")
        return cls(
            endpoint=config.thirdparty.endpoint,
            token=config.thirdparty.token,
            collection_name=config.name or "context",
        )

    def _load_existing_collection_if_needed(self) -> None:
        if self._collection is not None:
            return
        # self._collection = ...
        pass

    def _create_backend_collection(self, meta: Dict[str, Any]):
        # return ...
        raise NotImplementedError
```

---




1. backend  adapter
2. collection exists/create/drop
3. upsert/get/delete/query
4. count/aggregate 
5. filter 

---


-  factory 
-  backend  registry key 

-  collection 
- 
-  filter 

-  aggregate API 
-  count  filter  query  filter 

---




- `backend=thirdparty` 
- create  upsert/get/query/delete/count 
-  `find/search` 
-  adapter 