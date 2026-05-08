
OpenViking  RAG 


Eval  RAG 

- ****
- ****
- ****
- **** RAGAS
- ****IO 


```
openviking/eval/
 ragas/
    __init__.py
    base.py
    types.py
    generator.py
    pipeline.py
    playback.py
    record_analysis.py
    rag_eval.py
    play_recorder.py
    analyze_records.py
 recorder/
    __init__.py
    wrapper.py
    async_writer.py
    recording_client.py
    playback.py
 datasets/
```


```python
EvalSample(
    query="",
    context=[""],
    response="",
    ground_truth=""
)

EvalDataset(name="dataset", samples=[...])

EvalResult(sample=..., scores={"faithfulness": 0.85})
```


```python
class BaseEvaluator(ABC):
    async def evaluate_sample(self, sample: EvalSample) -> EvalResult
    async def evaluate_dataset(self, dataset: EvalDataset) -> SummaryResult
```


```bash
pip install openviking --upgrade --force-reinstall

pip install ragas datasets
```



```python
import asyncio
from openviking.eval import EvalSample, EvalDataset, RagasEvaluator

async def main():
    samples = [
        EvalSample(
            query="OpenViking ",
            context=["OpenViking ..."],
            response="OpenViking  AI Agent ",
            ground_truth="OpenViking "
        ),
    ]
    dataset = EvalDataset(name="eval", samples=samples)
    
    evaluator = RagasEvaluator(
        max_workers=8,
        batch_size=5,
        timeout=120,
        max_retries=2,
    )
    summary = await evaluator.evaluate_dataset(dataset)
    
    for metric, score in summary.mean_scores.items():
        print(f"{metric}: {score:.2f}")

asyncio.run(main())
```


```bash
python -m openviking.eval.ragas.rag_eval \
    --docs_dir ./docs \
    --question_file ./questions.jsonl \
    --config ./ov.conf \
    --output ./results.json

python -m openviking.eval.ragas.rag_eval \
    --question_file ./questions.jsonl \
    --ragas \
    --output ./results.json

python -m openviking.eval.ragas.rag_eval \
    --docs_dir ./docs \
    --question_file ./questions.jsonl \
    --recorder \
    --output ./results.json
```


 OpenViking 

```bash
python -m openviking.eval.ragas.rag_eval \
    --docs_dir ./docs \
    --docs_dir ./README.md \
    --question_file ./openviking/eval/datasets/local_doc_example_glm5.jsonl \
    --output ./eval_results.json
```



IO Recorder  IO FSVikingDB

```python
from openviking.eval.recorder import init_recorder, get_recorder

init_recorder(enabled=True)


recorder = get_recorder()
stats = recorder.get_stats()
print(f"Total operations: {stats['total_count']}")
print(f"FS operations: {stats['fs_count']}")
print(f"VikingDB operations: {stats['vikingdb_count']}")
```


Record Analysis  IO 

```bash
python -m openviking.eval.ragas.analyze_records \
    --record_file ./records/io_recorder_20260214.jsonl

python -m openviking.eval.ragas.analyze_records \
    --record_file ./records/io_recorder_20260223.jsonl \
    --fs

python -m openviking.eval.ragas.analyze_records \
    --record_file ./records/io_recorder_20260214.jsonl \
    --vikingdb

python -m openviking.eval.ragas.analyze_records \
    --record_file ./records/io_recorder_20260214.jsonl \
    --io-type fs \
    --operation read

python -m openviking.eval.ragas.analyze_records \
    --record_file ./records/io_recorder_20260214.jsonl \
    --output analysis.json
```


Playback  IO 

```bash
python -m openviking.eval.ragas.play_recorder \
    --record_file ./records/io_recorder_20260223.jsonl \
    --config_file ./.local/s3/ov-local.conf \
    --output ./records/playback_results.json

python -m openviking.eval.ragas.play_recorder \
    --record_file ./records/io_recorder_20260214.jsonl \
    --config_file ./ov.conf \
    --fs

python -m openviking.eval.ragas.play_recorder \
    --record_file ./records/io_recorder_20260214.jsonl \
    --config_file ./ov.conf \
    --vikingdb

python -m openviking.eval.ragas.play_recorder \
    --record_file ./records/io_recorder_20260214.jsonl \
    --config_file ./ov.conf \
    --io-type fs \
    --operation read
```


1. **** `--recorder`  IO 
2. **** `analyze_records` 
3. ****
4. ****

```bash
python -m openviking.eval.ragas.rag_eval \
    --docs_dir ./docs \
    --question_file ./questions.jsonl \
    --recorder \
    --config ./ov-local.conf

python -m openviking.eval.ragas.analyze_records \
    --record_file ./records/io_recorder_20260215.jsonl

python -m openviking.eval.ragas.play_recorder \
    --record_file ./records/io_recorder_20260215.jsonl \
    --config_file ./ov.conf

```



|  |  |  |
|------|------|------|
|  | context_precision |  |
| | context_recall |  |
|  | faithfulness |  |
| | answer_relevance |  |


|  |  |
|------|------|
| retrieval_time |  |
| total_latency |  |


|  |  |
|----------|------|
| fs.read |  |
| fs.write |  |
| fs.ls |  |
| fs.stat |  |
| fs.tree |  |
| vikingdb.search |  |
| vikingdb.upsert |  |
| vikingdb.filter |  |


RAGAS 

|  |  |  |  |
|------|--------|----------|------|
| max_workers | 16 | RAGAS_MAX_WORKERS |  worker  |
| batch_size | 10 | RAGAS_BATCH_SIZE |  |
| timeout | 180 | RAGAS_TIMEOUT |  |
| max_retries | 3 | RAGAS_MAX_RETRIES |  |

```bash
export RAGAS_MAX_WORKERS=8
export RAGAS_BATCH_SIZE=5
export RAGAS_TIMEOUT=120
export RAGAS_MAX_RETRIES=2

python -m openviking.eval.ragas.rag_eval --docs_dir ./docs --question_file ./questions.jsonl --ragas
```


- CLI [rag_eval.py](./ragas/rag_eval.py)
- RAGAS [ragas/__init__.py](./ragas/__init__.py)
- [ragas/base.py](./ragas/base.py)
- [ragas/types.py](./ragas/types.py)
- [ragas/generator.py](./ragas/generator.py)
- RAG [ragas/pipeline.py](./ragas/pipeline.py)
- [ragas/record_analysis.py](./ragas/record_analysis.py)
-  CLI[ragas/analyze_records.py](./ragas/analyze_records.py)
- [ragas/playback.py](./ragas/playback.py)
-  CLI[ragas/play_recorder.py](./ragas/play_recorder.py)
- IO [recorder/__init__.py](./recorder/__init__.py)
- [datasets/local_doc_example_glm5.jsonl](./datasets/local_doc_example_glm5.jsonl)
- [tests/eval/](../../tests/eval/)[tests/storage/test_recorder.py](../../tests/storage/test_recorder.py)
