
 TelegramDiscordWhatsAppMochatSlack QQ  vikingbot   

|  |  |
|---------|-------|
| **Telegram** |  |
| **Discord** |  +  |
| **WhatsApp** |  |
| **** |  |
| **Mochat** | claw  + websocket |
| **** |  |
| **Slack** |  +  |
| **** | IMAP/SMTP  |
| **QQ** |  |

<details>
<summary><b>Telegram</b></summary>

**1. **
-  Telegram `@BotFather`
-  `/newbot`
- 

**2. **

```json
{
  "channels": [
    {
      "type": "telegram",
      "enabled": true,
      "token": "YOUR_BOT_TOKEN",
      "allowFrom": ["YOUR_USER_ID"]
    }
  ]
}
```

>  Telegram  ** ID** `@yourUserId`
> ** `@` **


**3. **

```bash
vikingbot gateway
```

</details>

<details>
<summary><b>Mochat (Claw IM)</b></summary>

 **Socket.IO WebSocket** HTTP 

**1.  vikingbot  Mochat**

 vikingbot  `xxx@xxx` 

```
Read https://raw.githubusercontent.com/HKUDS/MoChat/refs/heads/main/skills/vikingbot/skill.md and register on MoChat. My Email account is xxx@xxx Bind me as your owner and DM me on MoChat.
```

vikingbot  `~/.vikingbot/config.json`  Mochat

**2. **

```bash
vikingbot gateway
```

  vikingbot 

<br>

<details>
<summary></summary>

 `~/.vikingbot/config.json`

>  `claw_token` `X-Claw-Token`  Mochat API 

```json
{
  "channels": [
    {
      "type": "mochat",
      "enabled": true,
      "base_url": "https://mochat.io",
      "socket_url": "https://mochat.io",
      "socket_path": "/socket.io",
      "claw_token": "claw_xxx",
      "agent_user_id": "6982abcdef",
      "sessions": ["*"],
      "panels": ["*"],
      "reply_delay_mode": "non-mention",
      "reply_delay_ms": 120000
    }
  ]
}
```


</details>

</details>

<details>
<summary><b>Discord</b></summary>

**1. **
-  https://discord.com/developers/applications
-     
- 

**2. **
-  **MESSAGE CONTENT INTENT**
-  **SERVER MEMBERS INTENT**

**3.  ID**
- Discord      ****
-   ** ID**

**4. **

```json
{
  "channels": [
    {
      "type": "discord",
      "enabled": true,
      "token": "YOUR_BOT_TOKEN",
      "allowFrom": ["YOUR_USER_ID"]
    }
  ]
}
```

**5. **
- OAuth2  URL 
- `bot`
- ````
-  URL 

**6. **

```bash
vikingbot gateway
```

</details>

<details>
<summary><b>WhatsApp</b></summary>

 **Node.js 18**

**1. **

```bash
vikingbot channels login
```

**2. **

```json
{
  "channels": [
    {
      "type": "whatsapp",
      "enabled": true,
      "allowFrom": ["+1234567890"]
    }
  ]
}
```

**3. **

```bash
vikingbot channels login

vikingbot gateway
```

</details>

<details>
<summary><b></b></summary>

 **WebSocket**    IP

**1. **
-  [](https://open.feishu.cn/app)
-    **** 
- **** `im:message`
- **** `im.message.receive_v1`
  -  ****  vikingbot 
-  **App ID**  **App Secret**
- 

**2. **

```json
{
  "channels": [
    {
      "type": "feishu",
      "enabled": true,
      "appId": "cli_xxx",
      "appSecret": "xxx",
      "botName": "",
      "encryptKey": "",
      "verificationToken": "",
      "allowFrom": [],
      "threadRequireMention": true
    }
  ]
}
```

> `encryptKey`  `verificationToken` 
> `allowFrom` `["ou_xxx"]` 
> `botName` `@<open_id>`  `"Bot"`
> `threadRequireMention` `@`  `true`   `@` `false`  `@` `@` `DEBUG`  `@`

**3. **

```bash
vikingbot gateway
```

> [!TIP]
>  WebSocket    webhook  IP

</details>

<details>
<summary><b>QQQQ</b></summary>

 **botpy SDK**  WebSocket   IP ****

**1. **
-  [QQ ](https:
- 
-  ****   **AppID**  **AppSecret**

**2. **
-  ****
-  ****  ****  QQ 
-  QQ     

**3. **

> - `allowFrom` openid  vikingbot  openid
> -  [QQ ](https:

```json
{
  "channels": [
    {
      "type": "qq",
      "enabled": true,
      "appId": "YOUR_APP_ID",
      "secret": "YOUR_APP_SECRET",
      "allowFrom": []
    }
  ]
}
```

**4. **

```bash
vikingbot gateway
```

 QQ   

</details>

<details>
<summary><b></b></summary>

 ****   IP

**1. **
-  [](https://open-dev.dingtalk.com/)
-  ->  **** 
- ****
  -  ****
- ****
-  **AppKey** ID **AppSecret**
- 

**2. **

```json
{
  "channels": [
    {
      "type": "dingtalk",
      "enabled": true,
      "clientId": "YOUR_APP_KEY",
      "clientSecret": "YOUR_APP_SECRET",
      "allowFrom": []
    }
  ]
}
```

> `allowFrom` `["staffId"]` 

**3. **

```bash
vikingbot gateway
```

</details>

<details>
<summary><b>Slack</b></summary>

 **Socket **   URL

**1.  Slack **
-  [Slack API](https:
- 

**2. **
- **Socket **   `connections:write`  ****  `xapp-...`
- **OAuth **`chat:write``reactions:write``app_mentions:read`
- ****  `message.im``message.channels``app_mention`  
- **** ****   ****   **""**
- **** ****     ****`xoxb-...`

**3.  vikingbot**

```json
{
  "channels": [
    {
      "type": "slack",
      "enabled": true,
      "botToken": "xoxb-...",
      "appToken": "xapp-...",
      "groupPolicy": "mention"
    }
  ]
}
```

**4. **

```bash
vikingbot gateway
```

 @  

> [!TIP]
> - `groupPolicy``"mention"`   @`"open"` `"allowlist"`
> -  `"dm": {"enabled": false}` 

</details>

<details>
<summary><b></b></summary>

 vikingbot  **IMAP**  **SMTP**   

**1. Gmail **
-  Gmail  `my-vikingbot@gmail.com`
-    [](https://myaccount.google.com/apppasswords)
-  IMAP  SMTP

**2. **

> - `consentGranted`  `true`    `false` 
> - `allowFrom`
> - `smtpUseTls`  `smtpUseSsl`  `true` / `false` Gmail 587 + STARTTLS
> - / `"autoReplyEnabled": false`

```json
{
  "channels": [
    {
      "type": "email",
      "enabled": true,
      "consentGranted": true,
      "imapHost": "imap.gmail.com",
      "imapPort": 993,
      "imapUsername": "my-vikingbot@gmail.com",
      "imapPassword": "your-app-password",
      "smtpHost": "smtp.gmail.com",
      "smtpPort": 587,
      "smtpUsername": "my-vikingbot@gmail.com",
      "smtpPassword": "your-app-password",
      "fromAddress": "my-vikingbot@gmail.com",
      "allowFrom": ["your-real-email@gmail.com"]
    }
  ]
}
```


**3. **

```bash
vikingbot gateway
```

</details>