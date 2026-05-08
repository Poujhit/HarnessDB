
OpenViking  L0/L1/L2 



OpenViking 

|  |  |  |  |
|------|------|------|------|
| **L0** | `.abstract.md` | <200 token |  |
| **L1** | `.overview.md` | <1000 token |  |
| **L2** | `content.md`  |  | |

**** Agent  token 




```
L0: " OpenViking ..."

L1: """
 4 

...

...

 VikingFS 


"""
```


```

                          (v5.0)                          

                                                                     
          
                         Parser                          
   PDF/MD                
   ...          +                   
          ( LLM )                               
                           
                     
                                                                   
                                    ParseResult                    
                                    (temp_dir_path)                
                     
                                TreeBuilder                        
                           
                    1.   2. SemanticQueue           
                    AGFS       ()                
                           
                     
                                                                    
                                        BuildingTree                
                     
                             SemanticQueue ()                  
                           
                     SemanticProcessor ():              
                     1.  abstract                     
                     2.  summary (LLM)              
                     3.  .abstract.md (L0)                  
                     4.  .overview.md (L1)                  
                     5.                       
                           
                     
                                                                    
                                                                    
                     
                                  AGFS +                     
                      L0/L1/L2   +                   
                     
                                                                     

```


### 1. MarkdownParser (`markdown.py`)
****: `.md`, `.markdown`, `.mdown`, `.mkd`

 MarkdownParser  v5.0 

- 
- 
  - < 4000 tokens
  - > 4000 tokens
  -  > 4000
  -  `_1.md`, `_2.md`
  -  `.md`
- < 800 tokens
  -  >= 800 tokens 
  - `A_B_C.md`
  - 
- 
- ** LLM ** SemanticQueue 

- TreeBuilder  AGFS  SemanticQueue
- SemanticProcessor 
  -  `.abstract.md`
  -  summaryLLM
  -  `.abstract.md` (L0)  `.overview.md` (L1)
  - 

### 2. PDFParser (`pdf.py`)
****: `.pdf`

 PDF 
- ****:  `pdfplumber` 
- ****:  `MinerU API`  PDF 
- ****:  MinerU

`PDF  Markdown  ParseResult` MarkdownParser 

### 3. HTMLParser (`html.py`)
****: `.html`, `.htm`

 `readabilipy`  Markdown  MarkdownParser 

### 4. TextParser (`text.py`)
****: `.txt`, `.text`, `.log`, `.csv`, `.tsv`, `.json`, `.yaml`, `.yml`, `.xml`, `.ini`, `.cfg`, `.conf`

JSONYAMLXML

### 5. CodeRepositoryParser (`code/*`)


### 6. MediaParser (`media/*.py`)





```
viking://resource/
    20240820/
        my_song_mp3/
            .abstract.md
            .overview.md
            my_song.mp3
     20240820/
         my_video_mp4/
             .abstract.md
             .overview.md
             my_video.mp4
```








### BaseParser (`base_parser.py`)

```python
class BaseParser(ABC):
    @abstractmethod
    async def parse(self, source: Union[str, Path], instruction: str = "", **kwargs) -> ParseResult:
        pass
    
    @abstractmethod
    async def parse_content(self, content: str, source_path: Optional[str] = None, instruction: str = "", **kwargs) -> ParseResult:
        pass
    
    @property
    @abstractmethod
    def supported_extensions(self) -> List[str]:
        pass
```

### ParserRegistry (`registry.py`)

```python
class ParserRegistry:
    def __init__(self, register_optional: bool = True):
        self._parsers: Dict[str, BaseParser] = {}
        self._extension_map: Dict[str, str] = {}
        
        self.register("text", TextParser())
        self.register("markdown", MarkdownParser())
        self.register("pdf", PDFParser())
        self.register("html", HTMLParser())
        self.register("code", CodeRepositoryParser())
    
    def get_parser_for_file(self, path: Union[str, Path]) -> Optional[BaseParser]:
        pass
    
    def register_custom(self, handler: "CustomParserProtocol", extensions: Optional[List[str]] = None, name: Optional[str] = None):
        pass
```

### TreeBuilder (`tree_builder.py`)

```python
class TreeBuilder:
    async def finalize_from_temp(
        self,
        temp_dir_path: str,
        scope: str,
        base_uri: Optional[str] = None,
        source_path: Optional[str] = None,
        source_format: Optional[str] = None,
    ) -> "BuildingTree":
        """
        """
        pass
```




```python
from openviking.parse.parsers.markdown import MarkdownParser
from openviking.parse.registry import get_registry

parser = MarkdownParser()
result = await parser.parse("document.md")

registry = get_registry()
```


```python
from openviking.parse.parsers.base_parser import BaseParser
from openviking.parse.base import ParseResult, ResourceNode, NodeType, create_parse_result

class CustomParser(BaseParser):
    @property
    def supported_extensions(self) -> List[str]:
        return [".xyz"]
    
    async def parse(self, source: Union[str, Path], instruction: str = "", **kwargs) -> ParseResult:
        content = self._read_file(source)
        root = ResourceNode(type=NodeType.ROOT, title="Custom Document")
        return create_parse_result(root=root, source_path=str(source), source_format="custom")

registry = get_registry()
registry.register("custom", CustomParser())
```


```python
from openviking.parse.custom import CustomParserProtocol
from typing import List

class MyParser:
    @property
    def supported_extensions(self) -> List[str]:
        return [".myformat"]
    
    def can_handle(self, source) -> bool:
        return str(source).endswith(".myformat")
    
    async def parse(self, source, **kwargs):
        pass

registry.register_custom(MyParser(), name="my_parser")
```



```python
from openviking.parse.parsers.base_parser import BaseParser

class MyParser(BaseParser):
    @property
    def supported_extensions(self) -> List[str]:
        return [".myformat"]
    
    async def parse(self, source, instruction="", **kwargs):
        pass
    
    async def parse_content(self, content, source_path=None, instruction="", **kwargs):
        pass
```


```python
from openviking.parse.custom import CustomParserProtocol

class ExistingParser:
    def parse_file(self, path):
        pass

class Adapter(CustomParserProtocol):
    def __init__(self, existing_parser):
        self.parser = existing_parser
    
    @property
    def supported_extensions(self):
        return [".existing"]
    
    def can_handle(self, source):
        return True
    
    async def parse(self, source, **kwargs):
        result = self.parser.parse_file(source)
        pass
```


```python
from openviking.parse.registry import ParserRegistry

async def simple_parser(source, **kwargs):
    content = Path(source).read_text()
    return create_parse_result(...)

registry = get_registry()
registry.register_callback(".simple", simple_parser, name="simple_parser")
```











```
    .abstract.md
    .overview.md
```


```
 .abstract.md
 .overview.md
```


```
viking://temp/abc123/
 document/
```












```python
import logging
logging.basicConfig(level=logging.DEBUG)

parser = MarkdownParser()
result = await parser.parse("test.md", debug=True)
```


|------|------|----------|


