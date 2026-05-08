
> locomo10  MemoryArena group_travel_planner  doubao-seed-2-0-code-preview  
> 2026-05-02

---


1. **LoCoMo **WM v2  152Q  **79.61%** 23.68%**+55.93pp**35Q  **94.29%** 28.57%**+65.7pp**
2. **Token **
   - **35Q**WM v2  QA tokens **184,497** 144,797** 27.4%** +65.7pptok/correct 14,480  **5,591** **1/2.6**
   - **152Q**WM v2  QA tokens **1,510,190** 2,280,098** 33.8%** +55.93pp 63,336  **12,481** **1/5.1**
   - 35Q  token  + 152Q **** + 
3. **** **73.03%**152QautoRecall  **+6.58pp**
4. **MemoryArena ** OV  WM  A/B **QA +3.06pp / Action 2.04pp** MC  WM v2 **QA +35.03pp / token 21.76%** LoCoMo

---


 WM v2 7  + tool_call  +  Guards + `keep_recent_count``compression.structured_summary` v1 3 

1. WM v2 35Q152Q Main 
2. WM v2  overview 
3. WM v2 + autoRecall 

---


|  |  |
|---|---|
| LLM | doubao-seed-2-0-code-preview |
| Embedding | doubao-embedding-vision-251215 |
| Gateway | OpenClaw 2026.4.27 |
| Main  | OpenViking @ `origin/main`commit `4d6f5b65` |
| WM2  |  |
| Judge | doubao-seed-2-0-code-preview-260215 |

---



|  |  | autoRecall |  |
|---|---|---|---|
| **WM2** |  +  +  | on | WM v2  |
| WM2-NOREC |  +  | off |  +  |
| MAIN |  overview +  +  | on |  |
| MC | OpenClaw  OpenViking |  |  OpenClaw  |


|  | session  | QA  |  |
|---|---|---|---|
| locomo-small | 19 | 35 | LoCoMo sample 0  35  |
| locomo10 case0 | 19 | 152 | LoCoMo sample 0  |

> Ingest  QA QA 

### 3.3 locomo-small35Q

|  |  | QA tokens | tok/correct |
|---|---|---|---|
| MAIN | 28.57% (10/35) | 144,797 | 14,480 |
| **WM2** | **94.29% (33/35)** | **184,497** | **5,591** |
| WM2-NOREC | 88.57% (31/35) | 124,246 | **4,008** |
| MC | 42.86% (15/35) | 2,352,395 | 156,826 |

****

- **WM2-NOREC  MAIN** 28.57%  88.57%**+60.0pp**QA tokens  14.2%144,797  124,246 14,480  **4,008****3.6 ** 7  overview +  token 
- **WM2 ** **+5.7pp**88.57%  94.29% QA tokens  48.5%124,246  184,497 4,008  **5,591** token 
- **OpenClaw MC  OpenViking  LLM  memorySearch** 42.86% 156,826 WM2  **28 ** WM2  **51.4pp**

### 3.4 locomo10 case0152Q

 3.3  locomo10 case0  152  QA

|  |  | QA tokens | tok/correct |
|---|---|---|---|
| MAIN | 23.68% (36/152) | 2,280,098 | 63,336 |
| **WM2** | **79.61% (121/152)** | **1,510,190** | **12,481** |
| WM2-NOREC | 73.03% (111/152) | 1,622,319 | 14,615 |

****

- **WM2-NOREC  MAIN** 23.68%  73.03%**+49.35pp**QA tokens  28.8%2,280,098  1,622,319 63,336  **14,615****4.3 ** 88%49.35 / 55.93 token 
- **WM2 ** **+6.58pp**73.03%  79.61%QA tokens ** 6.9%**1,622,319  1,510,190 14,615  **12,481** 35Q  token **** token

---


MemoryArena `group_travel_planner` slot-filling +  QA**** task  session WM v2 

1. ** MC **4.2WM v2 OpenClaw  memorySearch
2. ** A/B**4.3 OV  WMOV-noWM WM 


|  |  |
|---|---|
|  | MemoryArena `group_travel_planner`270 task / 1869 subtask  |
|  | sample0 / sample1 / sample2  **294  slot-level QA** |
|  | slot-filling  +  QA task  session |

****

- **Action**slot-filling agent  expected slot flight number / departure time / arrival time agent ****
- **QA**slot-filling agent  task  slot-level  agent **/**
- **Combined Tokens**run+ QA token


 WM v2  MC  OpenViking LLM  `memorySearch`

|  | sample0 Action | sample1 Action | sample2 Action | **Agg Action** | **Agg QA** | Combined Tokens |
|---|---|---|---|---|---|---|
| MC memorySearch | 8/104 | 24/70 | 26/120 | 58/294 (19.73%) | 74/294 (25.17%) | 7,158,830 |
| **WM v2** | **66/104** | **38/70** | **79/120** | **183/294 (62.24%)** | **177/294 (60.20%)** | 5,601,097 |

WM v2  MC **Action +42.52pp****QA +35.03pp**Combined Tokens **21.76%**


| Sample | OV-noWM Action | OV-noWM QA | WM v2 Action | WM v2 QA |
|---|---|---|---|---|
| sample0 | 71/104 (**68.27%**) | 65/104 (**62.50%**) | 66/104 (63.46%) | 60/104 (57.69%) |
| sample1 | 52/70 (**74.29%**) | 45/70 (**64.29%**) | 38/70 (54.29%) | 38/70 (54.29%) |
| sample2 | 66/120 (55.00%) | 58/120 (48.33%) | **79/120 (65.83%)** | **79/120 (65.83%)** |
| **Aggregate** | **189/294 (64.29%)** | 168/294 (57.14%) | 183/294 (62.24%) | **177/294 (60.20%)** |

WM v2 vs OV-noWM**Action 2.04pp**OV-noWM **QA +3.06pp**WM token +2.75%per-sample sample1 OV-noWM sample2 WM v2 aggregate 


- ** MC **WM v2  QA  **+35.03pp**25.17%  60.20% token  **21.76%** slot-filling  OpenViking +  MC 
- ** OV-noWM  A/B**QA **+3.06pp**/ Action **2.04pp**/ token **+2.75%**slot-filling 
- ****MemoryArena  task  session**** WM v2 **** MC 

---

> ****2026-05-02  
