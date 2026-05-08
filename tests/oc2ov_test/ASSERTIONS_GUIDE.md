
 OpenClaw 



#### `assertKeywordsInResponse()`


****
- `response`: 
- `keywords`: 
- `require_all`:  `True`
- `case_sensitive`:  `False`
- `msg`: 

****

```python
self.assertKeywordsInResponse(
    response,
    ["", "30", ""],
    require_all=True,
    case_sensitive=False
)

self.assertKeywordsInResponse(
    response,
    ["30", ""],
    require_all=False
)
```

---


#### `assertAnyKeywordInResponse()`


****
- `response`: 
- `keyword_groups`: 
- `case_sensitive`:  `False`
- `msg`: 

****

```python
self.assertAnyKeywordInResponse(
    response,
    [
        ["", ""],
        ["30", "25", "28"],
        ["", ""]
    ],
    case_sensitive=False
)
```

---


#### `assertSimilarity()`


****
- `response`: 
- `expected_text`: 
- `min_similarity`:  0.0-1.0 0.6
- `msg`: 

****

```python
self.assertSimilarity(
    response,
    "30",
    min_similarity=0.7
)
```

---



```python
def test_some_scenario(self):
    response = self.send_and_log("")
    self.wait_for_sync()
    
    verify_resp = self.send_and_log("")
    
    self.assertKeywordsInResponse(verify_resp, [""])
    
    self.assertAnyKeywordInResponse(
        verify_resp,
        [["", ""]]
    )
```


```python
self.assertAnyKeywordInResponse(
    response,
    [
        ["30", "30", "", ""],
        ["", "", "QA"]
    ]
)
```


```python
self.send_and_log("35")
self.wait_for_sync()

name_resp = self.send_and_log("")
self.assertKeywordsInResponse(name_resp, [""])

age_resp = self.send_and_log("")
self.assertKeywordsInResponse(age_resp, ["35", ""])
```

---


 `AssertionHelper` 

```python
from utils.assertions import AssertionHelper

helper = AssertionHelper()

text = helper.extract_response_text(response)

similarity = helper.calculate_similarity(text1, text2)

success = helper.assert_keywords_in_response(response, [""])
```

---


`extract_response_text()` 

- 
- `{"output": "..."}`
- `{"message": "..."}`
- `{"content": "..."}`
- `{"text": "..."}`
- OpenAI `{"choices": [{"message": {"content": "..."}}]}`
- 

 `extract_response_text()` 
