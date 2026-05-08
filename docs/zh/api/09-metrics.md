
OpenViking  `/metrics`  PrometheusGrafana Agent 




### metrics()





**HTTP API**

```
GET /metrics
```

```bash
curl -X GET http://localhost:1933/metrics
```


```bash
curl -X GET http://localhost:1933/metrics \
  -H "Authorization: Bearer your-key"
```



```text
# HELP openviking_http_requests_total Total number of HTTP requests
# TYPE openviking_http_requests_total counter
openviking_http_requests_total{method="GET",route="/api/v1/system/status",status="200"} 12

# HELP openviking_http_inflight_requests Number of inflight HTTP requests
# TYPE openviking_http_inflight_requests gauge
openviking_http_inflight_requests{route="/api/v1/system/status"} 0
```



```text
Prometheus metrics are disabled.
```


```yaml
scrape_configs:
  - job_name: openviking
    metrics_path: /metrics
    static_configs:
      - targets: ["localhost:1933"]
```





