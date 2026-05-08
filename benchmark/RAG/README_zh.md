# RAG


[English Version README](./README.md)

RAG  RAG OpenViking


```
benchmark/RAG/
 src/
    __init__.py
    pipeline.py
    adapters/
       __init__.py
       base.py
       locomo_adapter.py
       syllabusqa_adapter.py
       qasper_adapter.py
       financebench_adapter.py
    core/
        __init__.py
        logger.py
        vector_store.py
        llm_client.py
        metrics.py
        judge_util.py
        monitor.py
 config/
    config.yaml
    locomo_config.yaml
    syllabusqa_config.yaml
    qasper_config.yaml
    financebench_config.yaml
 scripts/
    __init__.py
    download_dataset.py
    sample_dataset.py
    prepare_dataset.py
    run_sampling.py
 raw_data/
 datasets/
 Output/
 run.py
 README.md
```



```bash
cd OpenViking
uv pip install -e ".[benchmark]"
source .venv/bin/activate
```







1. **** `raw_data/` 
2. **** `datasets/` 

```
    raw_data/{dataset_name}/    datasets/{dataset_name}/
```


 `download_dataset.py` 

```bash
cd benchmark/RAG

python scripts/download_dataset.py

python scripts/download_dataset.py --dataset Locomo

python scripts/download_dataset.py --dataset Locomo --force
```


 `sample_dataset.py` 

```bash
python scripts/sample_dataset.py

python scripts/sample_dataset.py --dataset Locomo

python scripts/sample_dataset.py --dataset Locomo --sample-size 100

python scripts/sample_dataset.py --dataset Locomo --num-docs 5

python scripts/sample_dataset.py --dataset Locomo --full

python scripts/sample_dataset.py --dataset Locomo --num-docs 5 --seed 42
```

****

1. **** `--num-docs N`  N  QA
2. **QA ** `--sample-size N`  QA  N
3. **** `--full` 


 `prepare_dataset.py` 

```bash
python scripts/prepare_dataset.py

python scripts/prepare_dataset.py --dataset Locomo --num-docs 5

python scripts/prepare_dataset.py --dataset Locomo --full

python scripts/prepare_dataset.py --dataset Locomo --num-docs 5 --skip-download

python scripts/prepare_dataset.py --dataset Locomo --skip-sampling
```


 `dataset_path`

****

```
benchmark/RAG/config/
 config.yaml
 locomo_config.yaml
 syllabusqa_config.yaml
 qasper_config.yaml
 financebench_config.yaml
```

****

- **Locomo**
  ```yaml
  dataset_name: "Locomo"
  paths:
    dataset_path: "datasets/Locomo/locomo10.json"
  ```
- **SyllabusQA**
  ```yaml
  dataset_name: "SyllabusQA"
  paths:
    dataset_path: "datasets/SyllabusQA"
  ```
- **Qasper**
  ```yaml
  dataset_name: "Qasper"
  paths:
    dataset_path: "datasets/Qasper"
  ```
- **FinanceBench**
  ```yaml
  dataset_name: "FinanceBench"
  paths:
    dataset_path: "datasets/FinanceBench/financebench_open_source.jsonl"
  ```

****  SyllabusQA  Qasper `dataset_path` 








```bash
cd benchmark/RAG

python run.py --config config/locomo_config.yaml

python run.py --config config/locomo_config.yaml --step gen

python run.py --config config/locomo_config.yaml --step eval

python run.py --config config/locomo_config.yaml --step del
```


| ---------------- | ---- | ---- | ---- | ---------------------------------------------- |



   ```bash
   python run.py --config config/locomo_config.yaml

   python run.py --config config/syllabusqa_config.yaml

   python run.py --config config/qasper_config.yaml

   python run.py --config config/financebench_config.yaml
   ```
   ```bash
   cp config/locomo_config.yaml config/my_custom_config.yaml
   python run.py --config config/my_custom_config.yaml
   ```












```
Output/
 {dataset_name}/
     experiment_{experiment_name}/
```


```
datasets/{dataset_name}/viking_store_index_dir
```





```json
{
    "Insertion Efficiency (Total Dataset)": {
        "Total Insertion Time (s)": 131.98,
        "Total Input Tokens": 142849,
        "Total Output Tokens": 52077,
        "Total Embedding Tokens": 95626
    },
    "Query Efficiency (Average Per Query)": {
        "Average Retrieval Time (s)": 0.17,
        "Average Input Tokens": 3364.46,
        "Average Output Tokens": 15.5
    },
    "Dataset": "Locomo",
    "Total Queries Evaluated": 100,
    "Performance Metrics": {
        "Average F1 Score": 0.318,
        "Average Recall": 0.724,
        "Average Accuracy (Hit 0-4)": 2.36,
        "Average Accuracy (normalization)": 0.59
    }
}
```



***




```json
{
  "_global_index": 0,
  "sample_id": "conv-26",
  "question": "Would Caroline pursue writing as a career option?",
  "gold_answers": ["LIkely no; though she likes reading, she wants to be a counselor"],
  "category": "3",
  "evidence": ["D7:5", "D7:9"],
  "retrieval": {
    "latency_sec": 0.288,
    "uris": ["viking://resources/...", "viking://resources/..."]
  },
  "llm": {
    "final_answer": "Not mentioned"
  },
  "metrics": {
    "Recall": 1.0
  },
  "token_usage": {
    "total_input_tokens": 2643,
    "llm_output_tokens": 2
  }
}
```



***




```json
{
  "_global_index": 18,
  "question": "When did Melanie sign up for a pottery class?",
  "gold_answers": ["2 July 2023"],
  "llm": {
    "final_answer": "2 July 2023 (mentioned in the conversation on 3 July 2023)"
  },
  "metrics": {
    "Recall": 1.0,
    "F1": 0.375,
    "Accuracy": 4
  },
  "llm_evaluation": {
    "prompt_used": "Locomo_0or4",
    "reasoning": "The generated answer explicitly includes the exact date 2 July 2023 that matches the gold answer...",
    "normalized_score": 4
  }
}
```



***



***





| ---------------- | ------ | -------- | ----- | ------------ | ------- |
| **FinanceBench** | 12     | 0.224    | 0.694 | 2.5          | 0.625   |
| **Locomo**       | 80     | 0.254    | 0.592 | 2.4          | 0.600   |
| **Qasper**       | 60     | 0.293    | 0.614 | 2.12         | 0.529   |
| **SyllabusQA**   | 90     | 0.344    | 0.675 | 2.54         | 0.636   |






```bash
cd OpenViking/benchmark/RAG

uv pip install -e ".[benchmark]"
source .venv/bin/activate

python scripts/download_dataset.py

python scripts/run_sampling.py


python run.py --config config/locomo_config.yaml
python run.py --config config/syllabusqa_config.yaml
python run.py --config config/qasper_config.yaml
python run.py --config config/financebench_config.yaml

```






```yaml
# ===========Execution Configuration============
# Instruction for retrieval, empty by default
# Recommended format: "Target_modality: xxx.\nInstruction:xxx.\nQuery:"
retrieval_instruction: "Target_modality: text.\nInstruction:Locate the part of the conversation where the speakers discuss.\nQuery:"
```








  ```
  ```
  ```
  ```
  ```
  ```
  ```
  ```
























`"Target_modality: xxx.\nInstruction:xxx.\nQuery:"`



