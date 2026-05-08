
 OpenViking  prompt 

-  prompt
- 
- 
- 
-  prompt

 `openviking/prompts/templates/` 


OpenViking  prompt 

1.  prompt 


|------|----------|----------|----------|----------------|




```yaml
metadata:
  id: "semantic.document_summary"
  name: "Document Summary"
  description: "Generate summary for documentation files"
  version: "1.0.0"
  language: "en"
  category: "semantic"

variables:
  - name: "file_name"
    type: "string"
    description: "Input file name"
    required: true

template: |
  ...

output_schema:
  ...

llm_config:
  ...
```


- `metadata`
- `variables`
- `template`
- `output_schema`
- `llm_config`



### Memory Schema YAML


```yaml
memory_type: "profile"
description: "User profile memory"
fields:
  - name: "content"
    type: "string"
    description: "Profile content"
    merge_op: "patch"
filename_template: "profile.md"
content_template: |
  ...
directory: "viking://user/{{ user_space }}/memories/..."
enabled: true
operation_mode: "upsert"
```


- `memory_type`
- `description`
- `fields`
- `filename_template`
- `content_template`
- `directory`
- `enabled`
- `operation_mode`







### Compression


- `compression.dedup_decision`

- `compression.field_compress`

- `compression.memory_extraction`

- `compression.memory_merge`

- `compression.memory_merge_bundle`

- `compression.structured_summary`

### Indexing


- `indexing.relevance_scoring`

### Memory


- `cases`

- `entities`

- `events`

- `identity`

- `patterns`

- `preferences`

- `profile`

- `skills`

- `soul`

- `tools`

### Parsing


- `parsing.chapter_analysis`

- `parsing.context_generation`

- `parsing.image_summary`

- `parsing.semantic_grouping`

### Processing


- `processing.interaction_learning`

- `processing.strategy_extraction`

- `processing.tool_chain_analysis`

### Retrieval


- `retrieval.intent_analysis`

### Semantic


- `semantic.code_ast_summary`

- `semantic.code_summary`

- `semantic.document_summary`

- `semantic.file_summary`

- `semantic.overview_generation`

### Skill


- `skill.overview_generation`

### Test


- `test.skill_test_generation`

### Vision


- `vision.batch_filtering`

- `vision.image_filtering`

- `vision.image_understanding`

- `vision.page_understanding`

- `vision.page_understanding_batch`

- `vision.table_understanding`

- `vision.unified_analysis`





|----------|----------|------|





- `prompts.templates_dir`







```text
custom-prompts/
 compression/
    memory_extraction.yaml
 retrieval/
    intent_analysis.yaml
 semantic/
     document_summary.yaml
```


```json
{
  "prompts": {
    "templates_dir": "/path/to/custom-prompts"
  }
}
```


```bash
export OPENVIKING_PROMPT_TEMPLATES_DIR=/path/to/custom-prompts
```







- `memory.custom_templates_dir`




```text
custom-memory/
 project_decisions.yaml
 user_preferences_ext.yaml
```


```json
{
  "memory": {
    "custom_templates_dir": "/path/to/custom-memory"
  }
}
```


























|------|----------|




```text
openviking/prompts/templates/
```





|--------|------|






