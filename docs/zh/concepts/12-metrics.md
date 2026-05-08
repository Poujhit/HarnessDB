
OpenViking 










|------|----------|----------|--------------|





```text
          
          
      DataSource
          
          
      Collector
          
          
    MetricRegistry
          
          
      Exporter
          
          
       /metrics
```

### DataSource



### Collector



### MetricRegistry


### Exporter





```bash
curl http://localhost:1933/metrics
```



```yaml
scrape_configs:
  - job_name: openviking
    metrics_path: /metrics
    static_configs:
      - targets: ["localhost:1933"]
```


|------|------|------|






|--------|------|----------|------|




|--------|------|----------|------|


- `request`
- `parse`
- `summarize`
- `persist`
- `finalize`
- `process`


|--------|------|----------|------|


|--------|------|----------|------|




|--------|------|----------|------|




|--------|------|----------|------|

### Cache

|--------|------|----------|------|

### Session

|--------|------|----------|------|


|--------|------|----------|------|
| `openviking_encryption_kms_provider_ready` | Gauge | `provider, valid` | KMS provider readiness |




|--------|------|----------|------|


|--------|------|----------|------|


- `queue`
- `models`
- `lock`
- `retrieval`
- `vikingdb`


|--------|------|----------|------|


- `vlm`
- `embedding`
- `rerank`




```json
{
  "server": {
    "observability": {
      "metrics": {
        "enabled": true,
        "account_dimension": {
          "enabled": true,
          "max_active_accounts": 100,
          "metric_allowlist": [
            "openviking_http_requests_total",
            "openviking_http_request_duration_seconds",
            "openviking_http_inflight_requests",
            "openviking_operation_requests_total",
            "openviking_operation_duration_seconds",
            "openviking_vlm_calls_total",
            "openviking_vlm_call_duration_seconds",
            "openviking_rerank_*"
          ]
        }
      }
    }
  }
}
```








```json
{
  "server": {
    "observability": {
      "metrics": {
        "enabled": true,
        "exporters": {
          "prometheus": {
            "enabled": true
          },
          "otel": {
            "enabled": true,
            "protocol": "grpc",
            "tls": {
              "insecure": true
            },
            "endpoint": "otel-collector:4317",
            "service_name": "openviking-server",
            "export_interval_ms": 10000,
            "headers": {}
          }
        }
      }
    }
  }
}
```





