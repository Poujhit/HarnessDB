
OpenViking 

|  |  |  |
|------|------|---------|



```
                   
Internet / LAN    Caddy  :1934  (HTTP)  
                                           
                     /console/*   :8020   
                     /*           :1933   
                   
```




```bash
docker compose up -d
```


```bash
curl http://localhost:1934/api/v1/system/status \
     -H "X-Api-Key: YOUR_KEY"                     # REST API
open http://localhost:1934/console                  # Web Console
```





```dotenv
OPENVIKING_PUBLIC_BASE_URL=https://ov.your-domain.com
```




```caddyfile
{$OPENVIKING_PUBLIC_BASE_URL} {
    @console path /console /console/*
    handle @console {
        reverse_proxy openviking:8020
    }
    handle {
        reverse_proxy openviking:1933
    }
    # tls {$OV_ACME_EMAIL}
}
```




```yaml
- "80:80"
- "443:443"

- caddy_data:/data
- caddy_config:/config

volumes:
  caddy_data:
  caddy_config:
```


```bash
docker compose up -d
```



```bash
curl https://ov.your-domain.com/health
# {"status": "ok"}

curl https://ov.your-domain.com/.well-known/oauth-authorization-server
```




```nginx
server {
    listen 443 ssl http2;
    server_name ov.your-domain.com;

    ssl_certificate     /etc/letsencrypt/live/ov.your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/ov.your-domain.com/privkey.pem;

    location / {
        proxy_pass http://127.0.0.1:1934;
        proxy_set_header Host              $host;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header X-Forwarded-Host  $host;
    }
}

server {
    listen 80;
    server_name ov.your-domain.com;
    return 301 https://$host$request_uri;
}
```



```caddyfile
ov.your-domain.com {
    reverse_proxy 127.0.0.1:1934
}
```

### Cloudflare / CDN






```bash
export OPENVIKING_PUBLIC_BASE_URL="https://ov.your-domain.com"
```


```jsonc
{
  "oauth": {
    "enabled": true,
    "issuer": "https://ov.your-domain.com"
  }
}
```


"Issuer URL must be HTTPS"





```caddyfile
:1934 {
    @console path /console /console/*
    handle @console {
        reverse_proxy 127.0.0.1:8020
    }
    handle {
        reverse_proxy 127.0.0.1:1933
    }
}

# ov.your-domain.com { ... }
```


```nginx
server {
    listen 1934;

    location /console {
        proxy_pass http://127.0.0.1:8020;
        proxy_set_header Host              $host;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header X-Forwarded-Host  $host;
    }

    location / {
        proxy_pass http://127.0.0.1:1933;
        proxy_set_header Host              $host;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header X-Forwarded-Host  $host;
    }
}
```


