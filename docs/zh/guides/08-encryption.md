
 OpenViking 


OpenViking 

-  ****API 
-  ****
-  ****LocalVault KMS
-  ****

 [](../concepts/10-encryption.md)



```bash
ov system crypto init-key --output ~/.openviking/master.key
```


 `~/.openviking/ov.conf`

```json
{
  "encryption": {
    "enabled": true,
    "provider": "local",
    "local": {
      "key_file": "~/.openviking/master.key"
    }
  },
  "storage": {
    "workspace": "./data"
  }
}
```


```python
import openviking as ov
import asyncio


async def test():
    client = ov.AsyncOpenViking(path="./data")
    await client.initialize()

    await client.add_resource("Hello, encrypted world!", reason="")

    results = await client.find("encrypted")
    print(f" {len(results)} ")

    await client.close()


asyncio.run(test())
```




OpenViking 

|  |  |  |  |  |
|--------|--------|------|--------|------|
| **** | `encryption.enabled` | AES-GCM |   |  |
| **API key ** | `encryption.api_key_hashing.enabled` | Argon2id |   |  API key  |


****OpenViking v0.3.12  later versions

****
- ****`encryption.enabled = true`  API key Argon2id 
- **** `encryption.api_key_hashing.enabled`

****
-  `encryption.enabled = true`  `encryption.api_key_hashing.enabled`  `true`
  ```
  API key hashing is disabled while file encryption is enabled.
  Previously, encryption.enabled=true implicitly enabled API key Argon2id hashing.
  Now, API keys will be stored in plaintext within AES-GCM encrypted files.
  To maintain the previous behavior, set encryption.api_key_hashing.enabled=true.
  ```

****

|  |  |  |
|------|------|------|
| **** | `api_key_hashing.enabled = true` | API key  Argon2id  |
| **** | `api_key_hashing.enabled = false` | API key  |


**`encryption.api_key_hashing.enabled = false`**
- API key  JSON 
-  `encryption.enabled = true` AES-GCM 
- `ov admin list-users`  API key


 API key  Argon2id 

```json
{
  "encryption": {
    "enabled": true,
    "api_key_hashing": {
      "enabled": true
    }
  }
}
```

****
- API key  Argon2id 
-  key
- `ov admin list-users`  `key_prefix`  API key
-  key  key


```json
{
  "encryption": {
    "enabled": true,
    "provider": "local",
    "local": {
      "key_file": "~/.openviking/master.key"
    },
    "api_key_hashing": {
      "enabled": false
    }
  }
}
```


|  |  |  |  |
|---------|---------|------|------|
| **Local** |  |  |  |
| **Vault** |  |  |  Vault |
| **Volcengine KMS** |  |  |  |

---



```bash
ov system  crypto init-key --output ~/.openviking/master.key

ov system crypto init-key -o ~/.openviking/master.key
```

****
```
 Root key generated successfully
 Saved to: /Users/you/.openviking/master.key
```


-   `master.key` 
-  `600`
- 
- 


```json
{
  "encryption": {
    "enabled": true,
    "provider": "local",
    "local": {
      "key_file": "~/.openviking/master.key"
    }
  }
}
```

---



1.  HashiCorp Vault 
2.  Transit 
3.  Vault Token


1.  Transit 

```bash
vault secrets enable transit
```

2.  KV 

```bash
vault secrets enable -version=2 kv

vault secrets enable kv
```

3.  OpenViking

```json
{
  "encryption": {
    "enabled": true,
    "provider": "vault",
    "vault": {
      "address": "https://vault.example.com:8200",
      "token": "hvs.xxxxxxxxxxxxxxxxxxxxx",
      "mount_point": "transit",
      "kv_mount_point": "secret",
      "kv_version": 1,
      "root_key_name": "openviking-root-key",
      "encrypted_root_key_key": "openviking-encrypted-root-key"
    }
  }
}
```

****

|  |  |  |
|------|------|--------|
| `address` | Vault  |  |
| `token` | Vault  |  |
| `mount_point` | Transit  | `"transit"` |
| `kv_mount_point` | KV  | `"secret"` |
| `kv_version` | KV 1  2 | `1` |
| `root_key_name` | Transit  | `"openviking-root-key"` |
| `encrypted_root_key_key` | KV  | `"openviking-encrypted-root-key"` |


 Token 

```hcl
path "transit/encrypt/openviking-root" {
  capabilities = ["update"]
}

path "transit/decrypt/openviking-root" {
  capabilities = ["update"]
}
```

---



1.  KMS 
2. 
3.  Access Key  Secret Key


1.  [ KMS ](https://console.volcengine.com/kms)
2. ""
3. "" `AES_256`
4.  ID


```json
{
  "encryption": {
    "enabled": true,
    "provider": "volcengine_kms",
    "volcengine_kms": {
      "key_id": "d926aa0d-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
      "region": "cn-beijing",
      "access_key": "AKLTxxxxxxxxxxxxxxxxxx",
      "secret_key": "Tmpxxxxxxxxxxxxxxxxxxxxxx",
      "endpoint": null,
      "key_file": "~/.openviking/openviking-volcengine-root-key.enc"
    }
  }
}
```

****

|  |  |  |
|------|------|--------|
| `key_id` | KMS  ID |  |
| `region` |  |  |
| `access_key` | Access Key |  |
| `secret_key` | Secret Key |  |
| `endpoint` |  KMS  | `null` |
| `key_file` |  | `"~/.openviking/openviking-volcengine-root-key.enc"` |


 Access Key 

```json
{
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "kms:Encrypt",
        "kms:Decrypt"
      ],
      "Resource": [
        "trn:kms:*:*:key/d926aa0d-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
      ]
    }
  ]
}
```

---



 `OVE1` 

```bash
hexdump -C ./data/agfs/your-file | head -1
```

****
```
00000000  4f 56 45 31 01 01 00 00  00 20 8a 7b 2c 9d 1e  |OVE1..... .{,..|
```
 4  `4f 56 45 31` = "OVE1"

****
```
00000000  7b 22 63 6f 6e 74 65 6e  74 73 22 3a 5b 7b 22 70  |{"contents":[{"p|
```




```python
encrypted = await provider_a.encrypt_file_key(plaintext, "test-account")

try:
    await provider_b.decrypt_file_key(encrypted, "test-account")
    print(" ")
except Exception as e:
    print(" ")
```

---



1. 
2. 
3. 

```python
import openviking as ov
import asyncio


async def migrate():
    client = ov.AsyncOpenViking(path="./data")
    await client.initialize()

    resources = await client.list_resources()

    for resource in resources:
        content = await client.read_resource(resource["uri"])
        await client.add_resource(content, reason="")

    await client.close()


asyncio.run(migrate())
```


1. 
2. 
3. 
4. 

****

---



```
Error: Key file not found: ~/.openviking/master.key
```

****
1. 
2. 
3.  `~`  `expanduser()`


```
Error: Failed to connect to Vault
```

****
1.  Vault 
2.  `address` 
3. 
4.  Token 


```
Error: Invalid credentials
```

****
1.  Access Key  Secret Key 
2. 
3. 


```
Error: KeyMismatchError
```

****


 OpenViking 

**** OpenViking

---


- [](../concepts/10-encryption.md) - 
- [](./01-configuration.md) - 
- [](../../design/multi-tenant-file-encryption-desigin.md) - 
