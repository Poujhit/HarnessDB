
 LoCoMoLong-Term Conversation Memory


```
benchmark/locomo/
 vikingbot/
    run_eval.py
    judge.py
    import_to_ov.py
    import_and_eval_one.sh
    stat_judge_result.py
    run_full_eval.sh
    data/
    result/
 openclaw/
     import_to_ov.py
     eval.py
     judge.py
     stat_judge_result.py
     run_full_eval.sh
     data/
     result/
```

---


- vikingbot OpenViking  root_api_keysamplesample_id`conv-26`user_idOpenViking
```json
{
  "server": {
    "root_api_key": "your-key"
  }
}
```
- OpenVikingaccount`ovcli.conf`account`default`
- vikingbotOpenViking rootAPI KEYserver.root_api_key
- vikingbotaccount`default`OpenVikingaccount`ovcli.conf`account`ov.conf`
```json
{
  "bot": {
    "ov_server": {
      "root_api_key": "your-root-key",
      "account_id": "defaultovcli.confaccount_id"
    }
  }
}
```


 `run_full_eval.sh` 

```bash
cd benchmark/locomo/vikingbot
bash run_full_eval.sh
bash run_full_eval.sh --skip-import
```


 `import_and_eval_one.sh`  sample

```bash
cd benchmark/locomo/vikingbot
```

****
```bash
./import_and_eval_one.sh 0 2
./import_and_eval_one.sh conv-26 2    # sample_id conv-26, question 2
./import_and_eval_one.sh conv-26 2 --skip-import
```

** sample**
```bash
./import_and_eval_one.sh conv-26
./import_and_eval_one.sh conv-26 --skip-import
```



 `import_to_ov.py`  LoCoMo  OpenViking

```bash
python import_to_ov.py
```

****
- `--input`: JSON  TXT  `./data/locomo10.json`
- `--sample`: 0-based
- `--sessions`:  `1-4`  `3`
- `--parallel`:  5
- `--force-ingest`: 
- `--clear-ingest-record`: 
- `--openviking-url`: OpenViking  `http://localhost:1933`
- `--account`:  account `default`

****
```bash
python import_to_ov.py --input ./data/locomo10.json --sample 0 --sessions 1-4

python import_to_ov.py --input ./data/locomo10.json --force-ingest
```


 `run_eval.py` 

```bash
python run_eval.py <> []
```

****
- `input`:  JSON/CSV  `./data/locomo10.json`
- `--output`:  CSV  `./result/locomo_qa_result.csv`
- `--sample`: 
- `--count`:  QA 
- `--threads`:  5

****
```bash
python run_eval.py

python run_eval.py ./data/locomo_qa_1528.csv --output ./result/my_result.csv --threads 20
```


 `judge.py` 

```bash
python judge.py []
```

****
- `--input`: QA  CSV  `./result/locomo_qa_result.csv`
- `--token`: API Token `ARK_API_KEY`  `OPENAI_API_KEY` 
- `--base-url`: API  URL `https://ark.cn-beijing.volces.com/api/v3`
- `--model`:  `doubao-seed-2-0-pro-260215`
- `--parallel`:  5

****
```bash
python judge.py --input ./result/locomo_qa_result.csv --token <your_token> --parallel 10
```


 `stat_judge_result.py` 

```bash
python stat_judge_result.py
```

****
- `--input`:  CSV 

****
- Accuracy
- 
- 
- Token 

---



 `openclaw/run_full_eval.sh` 

```bash
cd benchmark/locomo/openclaw
bash run_full_eval.sh
bash run_full_eval.sh --with-claw-import
bash run_full_eval.sh --skip-import
bash run_full_eval.sh --force-ingest
bash run_full_eval.sh --sample 0
```

****

|  |  |
|------|------|
| `--skip-import` |  QA  |
| `--with-claw-import` |  OpenViking  OpenClaw |
| `--force-ingest` |  |
| `--sample <index>` |  sample0-based |

****
1.  OpenViking OpenClaw
2.  60 
3.  QA `eval.py qa` `result/qa_results.csv`
4. `judge.py` 40
5. `stat_judge_result.py` QA  Import  token 

****

 `run_full_eval.sh` 

|  |  |                        |
|------|------|---------------------------|
| `INPUT_FILE` |  | `../data/locomo10.json`   |
| `RESULT_DIR` |  | `./result`                |
| `GATEWAY_TOKEN` | OpenClaw Gateway Token |  openclaw  token |


OpenClaw 
- `import_to_ov.py`:  OpenViking
- `eval.py`: OpenClaw ingest/qa 
- `judge.py`: LLM 
- `stat_judge_result.py`:  token 

---


```bash
python import_to_ov.py []
```

****
- `--input`: JSON  TXT `../data/locomo10.json`
- `--sample`: 0-based
- `--sessions`:  `1-4`
- `--question-index`:  question  evidence  session
- `--force-ingest`: 
- `--no-user-agent-id`:  user_id  agent_id  OpenViking 
- `--openviking-url`: OpenViking  `http://localhost:1933`
- `--success-csv`:  CSV  `./result/import_success.csv`
- `--error-log`:  `./result/import_errors.log`

****
```bash
python import_to_ov.py

python import_to_ov.py --force-ingest --no-user-agent-id

python import_to_ov.py --sample 0
```

---





```bash
python eval.py ingest <> []
```

****
- `--sample`: 
- `--sessions`:  `1-4`
- `--force-ingest`: 
- `--agent-id`: Agent ID `locomo-eval`
- `--token`: OpenClaw Gateway Token

****
```bash
python eval.py ingest locomo10.json --sample 0 --sessions 1-4 --token <token>
```


-  `X-OpenClaw-Session-Key` OpenClaw  session_id
- Token  `session.jsonl`  assistant  Token 
-  session 
- `--parallel` 
-  session 

```bash
python eval.py qa <> []
```

****
- `--output`:  .csv 
- `--sample`: 
- `--count`:  QA 
- `--user`:  ID `eval-1`
- `--parallel`:  10 40
- `--token`: OpenClaw Gateway Token `OPENCLAW_GATEWAY_TOKEN` 

****
```bash
python eval.py qa locomo10.json --token <token> --parallel 15

python eval.py qa locomo10.json --sample 0 --output qa_results_sample0
```

---


```bash
python judge.py []
```

****
- `--input`: QA  CSV 
- `--parallel`:  40

****
```bash
python judge.py --input ./result/qa_results.csv --parallel 40
```

---


 QA  OpenViking Import  token 

```bash
python stat_judge_result.py []
```

****
- `--input`: QA  CSV  `./result/qa_results_sample0.csv`
- `--import-csv`: Import  CSV  `./result/import_success.csv`

****
- QA token no-cachecacheReadoutput
- OpenViking Import embedding_tokensvlm_tokenstotal_tokens

****
```bash
python stat_judge_result.py --input ./result/qa_results_sample0.csv --import-csv ./result/import_success.csv
```

---



```json
[
  {
    "sample_id": "sample_001",
    "conversation": {
      "speaker_a": "Alice",
      "speaker_b": "Bob",
      "session_1": [
        {
          "speaker": "Alice",
          "text": " Alice",
          "img_url": [],
          "blip_caption": ""
        }
      ],
      "session_1_date_time": "9:36 am on 2 April, 2023"
    },
    "qa": [
      {
        "question": "Alice ",
        "answer": "Alice",
        "category": "1",
        "evidence": []
      }
    ]
  }
]
```



- `sample_id`:  ID
- `question`: 
- `answer`: 

---


|  |  |
|------|------|
| `result/locomo_qa_result.csv` | QA  |
| `result/judge_result.csv` |  |
| `result/summary.txt` |  |
| `result/import_success.csv` |  |
| `result/import_errors.log` |  |

---


|  |  |
|--------|------|
| `ARK_API_KEY` |  API Key judge.py |
| `OPENAI_API_KEY` | OpenAI API Key |
| `OPENCLAW_GATEWAY_TOKEN` | OpenClaw Gateway Token |

---


A: 

A:  `--force-ingest` CSV 

A:  `--threads`run_eval.py `--parallel`

A: `ovcli.conf.account` account`ov.conf.bot.ov_server.account_id`Vikingbot  account userVikingbot  `sample_id`OpenClaw  `eval-1`

---



 `import_success.csv`

```bash
cd benchmark/locomo/openclaw
wc -l result/import_success.csv
```

- **** 270+ session
- ****
  -  `result/import_errors.log` 
  -  `--force-ingest` 


 `qa_results.csv`  `response` 

```bash
cd benchmark/locomo/openclaw
head -n 5 result/qa_results.csv

grep -i "error" result/qa_results.csv
```

****
- `response` 
- `result` judge  `CORRECT`  `WRONG`


 QA  session 

1.  `qa_results.csv`  `jsonl_filename`  session 
   ```
   jsonl_filename
   5d497c96-9fb6-480c-be06-0c0849e193e9.jsonl.20260408_181433
   ```

2.  OpenClaw  session 
   ```bash
   ls ~/.openclaw/agents/locomo-eval/sessions/
   ```

3.  session  query 
   ```bash
   cat ~/.openclaw/agents/locomo-eval/sessions/<jsonl_filename> | grep -A 20 "type.*message"
   ```

****query OpenViking 




1.  `~/.openviking/ovcli.conf` `account` 
2.  `~/.openviking/ov.conf`
   - `bot.ov_server.account_id`
   - `server.host` / `server.port`
3.  Vikingbot  preflight  `account`  `OpenViking URL`
4. 
   - Vikingbot  `sample_id`  user
   - OpenClaw QA  `--user eval-1 --agent-id locomo-eval`
   -  OpenClaw  `--user`  `--agent-id` ingest  qa 

 account/user account/user


 `stat_judge_result.py`  token 

- **Import token  0** `import_success.csv` 
- **QA token  0** `qa_results.csv`  `input_tokens`/`output_tokens` 
- **CacheRead **
