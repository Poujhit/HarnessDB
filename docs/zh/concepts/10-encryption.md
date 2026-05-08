
OpenViking 



 AGFS 

-  AGFS 
- 
-  VikingFS AGFS 




- ** API **
- ****
- ****


OpenViking Envelope Encryption

```

  Layer 1: Root Key                          
    OpenViking                        
   KMS  / ~/.openviking/master.key         
                                 

                      HKDF 
                     

  Layer 2: Account KeyKEK                
                                   
                                     
                       

                      AES-256-GCM 
                     

  Layer 3: File KeyDEK                   
                             
                           
                                 

```


|  |  |  |  |
|------|------|------|------|
| **Root Key** |  |  | 1  |
| **Account Key** |  |  |  1  |
| **File Key** |  |  |  1  |


OpenViking 

|  |  | Root Key  |  |
|---------|---------|--------------|------|
| **Local** |  |  `~/.openviking/master.key` |  |
| **Vault** |  | HashiCorp Vault Transit Engine |  |
| **Volcengine KMS** |  |  KMS |  |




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

****
```bash
ov crypto init-key --output ~/.openviking/master.key
```

### VaultHashiCorp Vault



```json
{
  "encryption": {
    "enabled": true,
    "provider": "vault",
    "vault": {
      "address": "https://vault.example.com:8200",
      "token": "hvs.your-vault-token",
      "mount_point": "transit",
      "kv_mount_point": "secret",
      "kv_version": 1,
      "root_key_name": "openviking-root-key",
      "encrypted_root_key_key": "openviking-encrypted-root-key"
    }
  }
}
```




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



```
              VikingFS             FileEncryptor        KeyManager        AGFS
                                                                             
    write(uri, data)                                                         
  >                                                        
                       encrypt(account_id,                                   
                                plaintext)                                   
                     >                                 
                                            derive_account_key()             
                                            >             
                                            <             
                                              account_key                    
                       1.  File Key                                     
                       2.  File Key                                   
                       3.  Account Key  File Key                         
                       4.                                           
                     <                                 
                       ciphertext                                            
                     >
                                                                  Write      
  <                                                        
     success                                                                 
```


```
              VikingFS             FileEncryptor          KeyManager        AGFS
                                                                              
    read(uri)                                                                 
  >                                                         
                     >
                                                                   Read       
                     <
                       raw_bytes                                              
                        == "OVE1"?                                    
                         decrypt()                                          
                     >                                  
                                             derive_account_key()             
                                            >             
                                            <             
                                              account_key                     
                       1.                                            
                       2.  Account Key  File Key                          
                       3.  File Key                                    
                     <                                  
                       plaintext                                              
  <                                                         
     content                                                                  
```


 `OVE1`OpenViking Encryption v1

```

             Provider      File Key    ..   
  4      1      1                   ...  
  "OVE1"     0x01    0x01=local                     ...  

```

-  `OVE1` 
- 


 Account Key 

-  A  B 
-  AGFS 
- 


 [](../guides/01-configuration.md#encryption)


- [](./05-storage.md) - VikingFS  AGFS 
- [](../guides/01-configuration.md) - 
- [](../../design/multi-tenant-file-encryption-desigin.md) - 
