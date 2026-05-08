# VikingDB FastAPI Server

 VikingDB Collection Server FastAPI  Flask


- **app_models.py**: Pydantic  ( Flask-RESTful  reqparse)
- **api_fastapi.py**: FastAPI  API  ( Flask-RESTful  Resource )
- **server_fastapi.py**: FastAPI  ( Flask )


```bash
pip install fastapi uvicorn pydantic
```


```bash
cd openviking/storage/vectordb/service
python server_fastapi.py
```

```bash
cd openviking/storage/vectordb/service
uvicorn server_fastapi:app --host 0.0.0.0 --port 5000 --reload
```


- `VIKINGDB_PERSIST_PATH`:  `./vikingdb_data/`
  -  volatile mode ()
  -  persistent mode ()

:
```bash
export VIKINGDB_PERSIST_PATH="./my_data_path/"
python server_fastapi.py
```


FastAPI  API :

- **Swagger UI**: http://localhost:5000/docs
- **ReDoc**: http://localhost:5000/redoc


### Collection APIs
- `POST /CreateVikingdbCollection` -  Collection
- `POST /UpdateVikingdbCollection` -  Collection
- `GET /GetVikingdbCollection` -  Collection 
- `GET /ListVikingdbCollection` -  Collections
- `POST /DeleteVikingdbCollection` -  Collection

### Data APIs
- `POST /api/vikingdb/data/upsert` - /
- `GET /api/vikingdb/data/fetch_in_collection` - 
- `POST /api/vikingdb/data/delete` - 

### Index APIs
- `POST /CreateVikingdbIndex` - 
- `POST /UpdateVikingdbIndex` - 
- `GET /GetVikingdbIndex` - 
- `GET /ListVikingdbIndex` - 
- `POST /DeleteVikingdbIndex` - 

### Search APIs
- `POST /api/vikingdb/data/search/vector` - 
- `POST /api/vikingdb/data/search/id` -  ID 
- `POST /api/vikingdb/data/search/multi_modal` - 
- `POST /api/vikingdb/data/search/scalar` - 
- `POST /api/vikingdb/data/search/random` - 
- `POST /api/vikingdb/data/search/keywords` - 

- `GET /` - 
- `GET /health` - 


-  FastAPI  Flask
- 
-  OpenAPI 

-  Pydantic 
- 
-  IDE 

-  API  (Swagger UI)
- 
- 

- FastAPI  Starlette  Pydantic Flask
- 
- 


API / Flask 


 curl :

```bash
curl -X POST "http://localhost:5000/CreateVikingdbCollection" \
  -H "Content-Type: application/json" \
  -d '{
    "CollectionName": "test_collection",
    "ProjectName": "default",
    "Description": "Test collection",
    "Fields": "[{\"FieldName\":\"id\",\"FieldType\":\"int64\",\"IsPrimaryKey\":true},{\"FieldName\":\"text\",\"FieldType\":\"string\"}]"
  }'

curl "http://localhost:5000/health"
```

 Python requests:

```python
import requests
import json

response = requests.post(
    "http://localhost:5000/CreateVikingdbCollection",
    json={
        "CollectionName": "test_collection",
        "ProjectName": "default",
        "Description": "Test collection",
        "Fields": json.dumps([
            {
                "FieldName": "id",
                "FieldType": "int64",
                "IsPrimaryKey": True
            },
            {
                "FieldName": "text",
                "FieldType": "string"
            }
        ])
    }
)
print(response.json())
```
