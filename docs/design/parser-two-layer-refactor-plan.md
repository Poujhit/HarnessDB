
|  |  |
|-----|------|
|  | `` |
|  | 2026-04-13 |
|  | 2026-04-14 |

---


 Parser  **Accessor**  **Parser** 

---


- [](
- [](
- [](
- [](
- [](

---



|  |  |
|-----|------|
|  |  Parser  |
|  | `.zip`  `CodeRepositoryParser`  `ZipParser`  |
| URL  | `UnifiedResourceProcessor._process_url()`  `ParserRegistry.parse()`  URL  |
|  |  Parser  |


1. ****  
2. ****HTTP/Git  Parser 
3. **** Accessor
4. **** `.zip` 

---



|  |  |  |  |
|-----|---------|------|------|
| **L1: Accessor** | `DataAccessor` |  URL /   / | `GitAccessor`, `HTTPAccessor`, `FeishuAccessor` |
| **L2: Parser** | `BaseParser` | /  `ParseResult` | `MarkdownParser`, `PDFParser`, `ZipParser` |


```
add_resource(path)
    
ResourceProcessor.process_resource()
    
UnifiedResourceProcessor.process()
    

   (Accessor Layer)     

  AccessorRegistry.route(source)         
     GitAccessor    (priority: 80)   
     FeishuAccessor (priority: 100)  
     HTTPAccessor   (priority: 50)   
     LocalAccessor  (priority: 10)   
                                         
  : LocalResource                     
         ( + )              

                    

   (Parser Layer)       

  ParserRegistry.route(local_resource)   
     ?  DirectoryParser        
     ?             
          .md   MarkdownParser     
          .pdf  PDFParser          
          .zip  ZipParser          
          ...                        
     : ParseResult                

                    
TreeBuilder + SemanticQueue ()
```

---



`openviking/parse/accessors/base.py`

 Accessor 

```python
@dataclass
class LocalResource:
    path: Path
    source_type: str
    original_source: str
    meta: Dict[str, Any]
    is_temporary: bool = True

    def cleanup(self) -> None
    def __enter__/__exit__
```


`openviking/parse/accessors/base.py`

```python
class DataAccessor(ABC):
    @abstractmethod
    def can_handle(self, source: Union[str, Path]) -> bool
        """"""

    @abstractmethod
    async def access(self, source: Union[str, Path], **kwargs) -> LocalResource
        """ LocalResource"""

    @property
    @abstractmethod
    def priority(self) -> int
        """
           - 100:  (Feishu)
           - 80:  (Git)
           - 50:  (HTTP)
           - 10:  (Local)
        """

    def cleanup(self, resource: LocalResource) -> None
        """ resource.cleanup()"""
```

### 3. AccessorRegistry

`openviking/parse/accessors/registry.py`

```python
class AccessorRegistry:
    def __init__(self, register_default: bool = True)
        """ Accessor"""

    def register(self, accessor: DataAccessor) -> None
        """ Accessor"""

    def unregister(self, accessor_name: str) -> bool
        """ Accessor"""

    def get_accessor(self, source) -> Optional[DataAccessor]
        """ source  Accessor"""

    async def access(self, source, **kwargs) -> LocalResource
        """ Accessor """
```

 Accessor
1. `FeishuAccessor` (100) - / Lark 
2. `GitAccessor` (80) -  Git 
3. `HTTPAccessor` (50) -  HTTP/HTTPS URL
4. `LocalAccessor` (10) - 

---



- [x]  `openviking/parse/accessors/` 
- [x]  `DataAccessor`  `LocalResource` 
- [x]  `AccessorRegistry`
- [x]  `GitAccessor` -  Git 
- [x]  `HTTPAccessor` -  HTTP URL
- [x]  `FeishuAccessor` - 
- [x]  `LocalAccessor` - 
- [x]  `get_accessor_registry()`
- [x]  `PDFParser``resources.py``local_input_guard.py` 

---


```
openviking/parse/
 accessors/
    __init__.py
    base.py                  # DataAccessor, LocalResource, SourceType
    registry.py              # AccessorRegistry
    git_accessor.py          # GitAccessor
    http_accessor.py         # HTTPAccessor
    feishu_accessor.py       # FeishuAccessor
    local_accessor.py        # LocalAccessor
 parsers/
    base_parser.py
    markdown.py
    pdf.py
    zip_parser.py
    ...
 registry.py
```

---



```python
from openviking.parse.accessors import get_accessor_registry

registry = get_accessor_registry()

async with await registry.access("https://github.com/user/repo") as resource:
    print(f": {resource.path}")
    print(f": {resource.source_type}")
```


```python
from openviking.parse.accessors import DataAccessor, LocalResource

class MyAccessor(DataAccessor):
    @property
    def priority(self) -> int:
        return 90

    def can_handle(self, source: str) -> bool:
        return source.startswith("myprotocol://")

    async def access(self, source: str, **kwargs) -> LocalResource:
        temp_path = self._create_temp_dir()
        return LocalResource(
            path=temp_path,
            source_type="myprotocol",
            original_source=source,
            meta={},
            is_temporary=True
        )

registry = get_accessor_registry()
registry.register(MyAccessor())
```

---


- [ README](../../openviking/parse/parsers/README.md)
- [OpenViking ](../zh/concepts/01-architecture.md)
