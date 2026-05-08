
**Author:** OpenViking Team
**Status:** Revised Draft
**Date:** 2026-04-30

---


vikingbot 



- `AgentLoop`  `OutboundMessage`  `time_cost``token_usage``iteration``tools_used_names`
- bus  `REASONING``TOOL_CALL``TOOL_RESULT``ITERATION``NO_REPLY` 
- Langfuse  `session_id` / `user_id` LLM generationtool span
- session  JSONL assistant  `token_usage`  `tools_used`



- Phase 1  `response_id` `OutboundMessage`session JSONLOpenAPI  Langfuse metadata
- Phase 2 OpenAPI  `POST /bot/v1/feedback`
- `response_completed`  `feedback_submitted` `response_outcome_evaluated`  Phase 3
- session JSONL `time_cost``iteration``tools_used_names` 
- OpenAPI  `response``reasoning``tool_call``tool_result` `ITERATION` 
- Langfuse  generation metadata  `response_id``query_category``prompt_version``bot_version` Phase 3 outcome  trace event  observation score  generation metadata
-  `query_category``prompt_version``bot_version` 




1. Phase 1 `response_id` 
2. Phase 2  `POST /bot/v1/feedback``FeedbackRequest` / `FeedbackResponse``OutboundEventType.FEEDBACK_SUBMITTED`
3.  session JSONL  `session.metadata["feedback_events"]`
4. `feedback_submitted`  analytics-only  channel 
5. `response_outcome_evaluated`  Phase 3  analytics-only 



1. 
2. 
3. 



1. 
2. 
3. 
4. 
5.  prompt

 vikingbot 

---



 vikingbot 



1. 
2. 
3. 
4.  Langfuse trace 
5. 




1. 
2. 
3.  Prometheus
4.  Langfuse Langfuse  trace 

---





1. 
2. 
3. 
4. 
5. 




1. 
2. 
3. LLM 
4. 



` ->  ->  -> trace `






1. `response identity` `response_id` `OutboundMessage`session messageOpenAPI  Langfuse metadata
2. `response facts` `response_completed`  `session_id``user_id``time_cost``token_usage``iteration_count``tool_count``tools_used_names``finish_reason`
3. `feedback & outcome` `response_id` 



-  `query_category``prompt_version``bot_version`  MVP 
- `good_answer_rate``one_turn_resolution_rate``reask_rate` 
- 

---



 Phase 1 




|  |  |  |
| --- | --- | --- |
| `feedback_coverage` |  /  |  |
| `thumbs_up_rate` |  /  |  |
| `thumbs_down_rate` |  /  |  |
| `csat_score` |  |  5  10  |
| `dissatisfaction_reason_distribution` |  |  |



- `irrelevant`: 
- `incorrect`: 
- `incomplete`: 
- `too_slow`: 
- `tool_failed`: 
- `too_verbose`: 
- `not_actionable`: 
- `bad_format`: 




|  |  |  |
| --- | --- | --- |
| `strong_negative_rate` |  /  |  |
| `recover_after_negative_rate` |  |  bot  |

---





|  |  |  |
| --- | --- | --- |
| `one_turn_resolution_rate` |  /  |  bot  |



1. 
2. 
3. 


|  |  |  |
| --- | --- | --- |
| `reask_rate` |  |  |



- 
- 
- 
- 
- 


|  |  |  |
| --- | --- | --- |
| `clarification_turn_rate` |  |  |
| `avg_turns_to_resolution` |  |  |


|  |  |  |
| --- | --- | --- |
| `no_reply_rate` | `NO_REPLY`  |  |
| `abandonment_after_answer_rate` |  |  |

---





|  |  |  |
| --- | --- | --- |
| `response_latency_ms_p50/p95/p99` |  |  |
| `first_tool_latency_ms` |  |  LLM  |
| `end_to_end_time_cost` |  |  `time_cost` |
| `iteration_count_avg` |  |  agent  |
| `tool_count_avg` |  |  |


|  |  |  |
| --- | --- | --- |
| `answer_length_avg` |  |  |
| `reasoning_present_rate` |  reasoning  |  reasoning  |
| `tool_call_rate` |  |  |
| `multi_iteration_rate` | `iteration > 1`  |  |
| `max_iteration_hit_rate` |  |  |


|  |  |  |
| --- | --- | --- |
| `tool_success_rate` |  /  |  |
| `tool_error_rate_by_name` |  |  |
| `tool_timeout_rate_by_name` |  |  |
| `tool_result_used_rate` |  |  |
| `tool_waste_rate` |  |  |


|  |  |  |
| --- | --- | --- |
| `tokens_per_positive_answer` |  token /  |  |
| `latency_per_positive_answer` |  /  |  |
| `tool_calls_per_positive_answer` |  /  |  |

---








- `channel`
- `chat_type`
- `model`
- `provider`
- `session_type`
- `tool_used`
- `tool_name`
- `language`
- `user_segment`
- `time_bucket`



- `query_category`
- `prompt_version`
- `bot_version`

 `query_category``prompt_version``bot_version` 

---



 outcome 




1. `response_completed_count`
2. `response_latency_p95`
3. `tool_success_rate`
4. `max_iteration_hit_rate`
5. `no_reply_rate`




 `response_id` 

1. `good_answer_rate`
2. `one_turn_resolution_rate`
3. `reask_rate`
4. `thumbs_down_rate`
5. `response_latency_p95`

 `good_answer_rate`  Phase 2 

```text
good_answer_rate =
( + ) / 
```



-  `NO_REPLY`
- 
- 
- 
- 


 `outcome_label`



- `excellent`
- `good`
- `neutral`
- `bad`
- `failed`



|  |  |
| --- | --- |
| `excellent` |  |
| `good` |  |
| `neutral` |  |
| `bad` | / |
| `failed` | LLM error |

 `outcome_label` 

---


 vikingbot 






- `REASONING`
- `TOOL_CALL`
- `TOOL_RESULT`
- `ITERATION`
- `NO_REPLY`






1. Phase 1  `response_completed` 
2. Phase 2  `feedback_submitted`  `/bot/v1/feedback`
3. `response_outcome_evaluated`  session 

## 6.1 `response_completed`





|  |  |
| --- | --- |
| `response_id` |  ID |
| `trace_id` |  Langfuse trace ID |
| `session_id` |  ID |
| `user_id` |  ID |
| `channel` |  |
| `chat_type` | / channel metadata  |
| `model` |  |
| `provider` | provider  provider  |
| `message_id` |  ID channel  |
| `time_cost_ms` |  |
| `prompt_tokens` |  token |
| `completion_tokens` |  token |
| `total_tokens` |  token |
| `iteration_count` |  |
| `tool_count` |  |
| `tools_used_names` |  |
| `finish_reason` | LLM  provider  |
| `has_reasoning` |  reasoning  reasoning  |
| `response_length` |  |
| `query_category` |  |
| `prompt_version` | prompt  |
| `bot_version` | bot  |



- `response_id`
- `session_id`
- `user_id`
- `channel`
- `time_cost_ms`
- `prompt_tokens`
- `completion_tokens`
- `total_tokens`
- `iteration_count`
- `tool_count`
- `tools_used_names`
- `response_length`
- `created_at`

## 6.2 `feedback_submitted`



 MVP  `response_id` 



1. OpenAPI  `POST /bot/v1/feedback`
2.  `response_id`  assistant message `404 Response not found`
3.  session JSONL metadata  `feedback_events`
4.  `feedback_submitted` analytics  channel 



|  |  |
| --- | --- |
| `response_id` |  ID |
| `session_id` |  ID |
| `user_id` |  ID |
| `feedback_type` | `thumb_up` / `thumb_down` / `rating` |
| `feedback_score` |  |
| `feedback_reason` |  |
| `feedback_text` |  |
| `feedback_delay_sec` |  |

## 6.3 `response_outcome_evaluated`





1.  analytics-only  channel
2.  user turn  assistant response 
3.  session JSONL metadata  `response_outcomes[response_id]`
4.  `thumb_up` / `thumb_down` 10  follow-up user turn  outcome
5.  Phase 3  judge 



- session  user / assistant 
- `response_id`  assistant 
- ///



|  |  |
| --- | --- |
| `response_id` |  ID |
| `resolved_in_one_turn` |  |
| `reask_within_10m` | 10  |
| `clarification_turns` |  |
| `follow_up_without_feedback` |  follow-up  |
| `outcome_label` |  |

---




`query_category`  Phase 1  Phase 2 



- `general_qa`
- `code_explanation`
- `bug_diagnosis`
- `file_operation`
- `shell_execution`
- `web_search`
- `workflow_task`
- `memory_or_profile`



- `factual`
- `reasoning`
- `retrieval_heavy`
- `tool_heavy`
- `multi_step`
- `social_chitchat`



1. 
2. 
3.  taxonomy

---


Langfuse  trace  Langfuse 





- `trace`  `session_id``user_id`
- provider  LLM generation
- tool registry  tool span `success``duration_ms`



-  generation / trace  `query_category`
-  generation / trace  `prompt_version``bot_version`
-  outcome  trace event `response_outcome_evaluated`  observation score `response_outcome_label`


 generation metadata

1. trace / generation metadata
- `response_id`
- `channel`
- `chat_type`
- `query_category`
- `session_type`
- `iteration_count`
- `tool_count`
- `tool_names`
- `prompt_version`
- `bot_version`

2. outcome event
- `response_outcome_evaluated`

3. outcome score
- `response_outcome_label`

 Phase 3  feedback  `final_outcome_label`  generation metadata outcome  trace  event observation score



1.  `response_id``iteration_count``tool_count``tool_names`
2.  `query_category`
3. Phase 3 outcome  `response_outcome_evaluated` event + `response_outcome_label` score
4.  `prompt_version``bot_version`


 Langfuse score trace

- `response_outcome_label`
- `user_feedback_score`
- `implicit_resolution_score`
- `response_quality_score`
- `tool_execution_score`
- `latency_satisfaction_score`



- `response_outcome_label`  `positive_feedback``negative_feedback``reasked``resolved`
- `user_feedback_score`  `1 / 0 / -1`
- `implicit_resolution_score`  `1 / 0`
- `response_quality_score` 




|  |  |
| --- | --- |
| Langfuse | trace  |
|  | A/B  |

Langfuse 

---



Dashboard 

- Phase 1 
- Phase 2 


 Phase 2 



- `good_answer_rate`
- `one_turn_resolution_rate`
- `thumbs_down_rate`
- `reask_rate`



- 
- 
- channel
- query_category




- `response_latency_p95`
- `tool_error_rate_by_name`
- `max_iteration_hit_rate`
- `response_completed_count`



- provider
- tool_name

`prompt_version` 


 Phase 2 



- 
-  Top N
-  trace 
-  query_category 




1. `response_latency_p95` 
2. `tool_success_rate` 
3. `max_iteration_hit_rate` 
4. `no_reply_rate` 
5. `response_completed_count` 

 Phase 2 

1. `thumbs_down_rate` 
2. `good_answer_rate` 



---


## 10.1 Phase 1: MVP





1. `response_id` 
2. `response_completed` 
3.  `OutboundMessage`session messageOpenAPI  `response_id`
4. Langfuse trace / generation metadata  `response_id`
5. 

MVP 

1. `response_completed_count`
2. `response_latency_p95`
3. `tool_success_rate`
4. `tool_error_rate_by_name`
5. `max_iteration_hit_rate`
6. `no_reply_rate`
7. `avg_iteration_count`
8. `avg_tool_count`

 `feedback_coverage``thumbs_up_rate``thumbs_down_rate``good_answer_rate``one_turn_resolution_rate``reask_rate` 




 12  `openviking-server



1. / `feedback_submitted` 
2. OpenAPI  feedback webhook
3. query 
4. `feedback_coverage`
5. `thumbs_up_rate`
6. `thumbs_down_rate`
7. `negative_rate_by_query_category`
8. `model_comparison_by_query_category`


 outcome 

`response_outcome_evaluated`  judge



1.  `response_outcome_evaluated` 
2. `one_turn_resolution_rate`
3. `reask_rate`
4. `good_answer_rate`
5. `outcome_label`
6. `recover_after_negative_rate`
7. `tool_helpfulness_rate_by_name`
8. `tokens_per_positive_answer`
9. `latency_vs_feedback_correlation`

 LLM-as-a-Judge

- `relevance_score`
- `correctness_score`
- `completeness_score`
- `actionability_score`
- `tone_score`



---




1.  `vikingbot.bus.events.OutboundMessage`  `response_id` 
2.  `AgentLoop._process_message`  `OutboundMessage`  `response_id`
3.  `session.add_message("assistant", ...)`  `response_id`  JSONL 
4.  OpenAPI `ChatResponse`  `response_id`
5.  `response_completed`  agent loop 
6.  Langfuse generation / tool span metadata  `response_id``iteration_count``tool_count``tool_names`



1. OpenAPI 
2. channel 
3. `feedback_submitted` 
4. `query_category``prompt_version``bot_version` 



1.  session  `response_outcome_evaluated` 
2.  `outcome_label` 
3. 

 agent 

---



/


 `session_id``user_id` trace metadata





 `prompt_version``bot_version``model` 






1. 
2.  MVP 

---


vikingbot  tokentrace 



1.  `response_completed` 
2. 
3. Phase 1  `response_completed_count``response_latency_p95``tool_success_rate``max_iteration_hit_rate``no_reply_rate` Phase 2 
4.  Langfuse trace + 



- 
- 
- 
- 
