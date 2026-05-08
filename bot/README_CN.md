
# Vikingbot

**Vikingbot**  [Nanobot](https:


Vikingbot  OpenViking

- **/**`~/.openviking/data/`
- **7  Agent **
- ****L0L1L2
- **** OpenViking
- **** OpenViking `vlm`  bot  provider


** 1 PyPI **
```bash
pip install "openviking[bot]"
```

** 2**

****

 [uv](https:

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

****

```bash
git clone https://github.com/volcengine/OpenViking
cd OpenViking

uv venv --python 3.11

source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows

uv pip install -e ".[bot]"

uv pip install -e ".[bot,bot-langfuse,bot-telegram]"
```




|  |  |  |
|---------------|-----------------|-------------|
| **** | `uv pip install -e ".[bot-full]"` |  |
| **Langfuse** | `uv pip install -e ".[bot-langfuse]"` | LLM  |
| **FUSE** | `uv pip install -e ".[bot-fuse]"` | OpenViking  |
| **** | `uv pip install -e ".[bot-sandbox]"` |  |
| **OpenCode** | `uv pip install -e ".[bot-opencode]"` | OpenCode AI  |


|  |  |
|---------|-----------------|
| **Telegram** | `uv pip install -e ".[bot-telegram]"` |
| **/Lark** | `uv pip install -e ".[bot-feishu]"` |
| **** | `uv pip install -e ".[bot-dingtalk]"` |
| **Slack** | `uv pip install -e ".[bot-slack]"` |
| **QQ** | `uv pip install -e ".[bot-qq]"` |


```bash
uv pip install -e ".[bot,bot-langfuse,bot-telegram]"
```


> [!TIP]
>  `~/.openviking/ov.conf`  vikingbot
>  API [OpenRouter](https:

**1. **

```bash
openviking-server --with-bot
```


-  `~/.openviking/ov.conf` 
-  openvikingbot `~/.openviking/data/bot/`
-  OpenViking  bot

**2.  ov.conf **

 `~/.openviking/ov.conf`  API OpenRouterOpenAI 

**3. **

```bash
ov chat -m "What is 2+2?"

ov chat

ov chat --no-format
```

 2  AI 


 TelegramDiscordWhatsAppMochatSlack QQ  vikingbot   

 [CHANNEL.md](bot/docs/CHANNEL.md)


 vikingbot ** vikingbot **

|  |  |
|----------|-------------|
| [**Moltbook**](https://www.moltbook.com/) | `Read https://moltbook.com/skill.md and follow the instructions to join Moltbook` |
| [**ClawdChat**](https://clawdchat.ai/) | `Read https://clawdchat.ai/skill.md and follow the instructions to join ClawdChat` |

 vikingbot  CLI 


`~/.openviking/ov.conf` `OPENVIKING_CONFIG_FILE` 

> [!TIP]
> Vikingbot  OpenViking  `bot`  `vlm``storage``server` 

> [!IMPORTANT]
> 
> 

botOpenVikingOpenviking Server `ov.conf`OpenViking server
- Openviking 127.0.0.1:1933
-  root_api_key [](https://github.com/volcengine/OpenViking/blob/main/examples/multi_tenant/README.md)
- Openviking Server
```json
{
  "server": {
    
    "host": "127.0.0.1",
    "port": 1933,
    "root_api_key": "test"
  }
}
```

`ov.conf``bot`
- `agents`Agent 
  - max_tool_iterations
  - memory_windowsessionOpenviking
  - gen_image_model
- gatewayGateway 
  - hostGateway  `0.0.0.0`
  - portGateway  `18790`
- sandbox
  - mode `shared`session `private`Channelsession `shared`
- ov_serverOpenViking Server 
  - `ov.conf`OpenViking server
  - OpenViking Serverurlroot userAPI Key
    - root_api_key: API KEYrootbotOpenVikingmemory
    - account_id: defaultovIDOpenViking accountuserresources
- channels [](bot/docs/CHANNEL.md)

```json
{
  "bot": {
    "agents": {
      "max_tool_iterations": 50,
      "memory_window": 50,
      "gen_image_model": "openai/doubao-seedream-4-5-251128"
    },
    "gateway": {
      "host": "0.0.0.0",
      "port": 18790
    },
    "sandbox": {
      "mode": "shared"
    },
    "ov_server": {
      "server_url": "http://127.0.0.1:1933",
      "root_api_key": "test"
    },
    "channels": [
      {
        "type": "feishu",
        "enabled": true,
        "ov_tools_enable": true,
        "appId": "",
        "appSecret": "",
        "allowFrom": []
      }
    ]
  }
}
```


Vikingbot  7  OpenViking 

|  |  |
|----------|------|
| `openviking_read` |  OpenViking  abstract/overview/read  |
| `openviking_list` |  OpenViking  |
| `openviking_search` |  OpenViking  |
| `openviking_add_resource` |  OpenViking  |
| `openviking_grep` |  OpenViking  |
| `openviking_glob` |  glob  OpenViking  |
| `openviking_memory_commit` | sessionOpenviking|


Vikingbot  [MCPModel Context Protocol](https:

```json
{
  "bot": {
    "tools": {
      "mcp_servers": {
        "filesystem": {
          "command": "npx",
          "args": ["-y", "@modelcontextprotocol/server-filesystem", "/tmp"],
          "env": {},
          "tool_timeout": 30,
          "enabled_tools": ["*"]
        },
        "github": {
          "type": "streamableHttp",
          "url": "https://api.githubcopilot.com/mcp/",
          "headers": {"Authorization": "Bearer $GITHUB_TOKEN"},
          "enabled_tools": ["search_repositories", "create_issue"]
        }
      }
    }
  }
}
```

|  |  |
|------|------|
| `type` | `stdio` / `sse` / `streamableHttp` `command`  stdio `url`  HTTP |
| `command` | stdio `npx``uvx` |
| `args` | stdio |
| `env` | stdio |
| `url` | sse / streamableHttp |
| `headers` | sse / streamableHttp `Authorization` |
| `tool_timeout` |  `30` |
| `enabled_tools` |  MCP  `mcp_<>_<>` `["*"]`  |

> MCP  `command`  `url`


Vikingbot  OpenViking 

```json
{
  "hooks": ["vikingbot.hooks.builtins.openviking_hooks.hooks"]
}
```

|  |  |
|------|------|
| `OpenVikingCompactHook` |  OpenViking |
| `OpenVikingPostCallHook` |  |




```json
{
  "bot": {
    "agents": {
      "model": "openai/doubao-seed-2-0-pro-260215"
    }
  }
}
```

Provider  OpenViking `ov.conf`  `vlm` 


> [!TIP]
> - **Groq**  Whisper Telegram 
> - **** zhipu  `"apiBase": "https://open.bigmodel.cn/api/coding/paas/v4"`
> - **MiniMax** API  MiniMax minimaxi.com minimax  `"apiBase": "https://api.minimaxi.com/v1"`

|  |  |  API  |
|----------|---------|-------------|
| `openrouter` | LLM | [openrouter.ai](https://openrouter.ai) |
| `anthropic` | LLMClaude  | [console.anthropic.com](https://console.anthropic.com) |
| `openai` | LLMGPT  | [platform.openai.com](https://platform.openai.com) |
| `deepseek` | LLMDeepSeek  | [platform.deepseek.com](https://platform.deepseek.com) |
| `groq` | LLM + ****Whisper | [console.groq.com](https://console.groq.com) |
| `gemini` | LLMGemini  | [aistudio.google.com](https://aistudio.google.com) |
| `minimax` | LLMMiniMax  | [platform.minimax.io](https://platform.minimax.io) |
| `aihubmix` | LLMAPI  | [aihubmix.com](https://aihubmix.com) |
| `dashscope` | LLM | [dashscope.console.aliyun.com](https://dashscope.console.aliyun.com) |
| `moonshot` | LLM/Kimi | [platform.moonshot.cn](https://platform.moonshot.cn) |
| `zhipu` | LLM GLM | [open.bigmodel.cn](https://open.bigmodel.cn) |
| `vllm` | LLM OpenAI  |  |

<details>
<summary><b></b></summary>

vikingbot  ****`vikingbot/providers/registry.py`
 **2 **   if-elif 

** 1.**  `vikingbot/providers/registry.py`  `PROVIDERS`  `ProviderSpec` 

```python
ProviderSpec(
    name="myprovider",
    keywords=("myprovider", "mymodel"),
    env_key="MYPROVIDER_API_KEY",
    display_name="My Provider",
    litellm_prefix="myprovider",
    skip_prefixes=("myprovider/",),
)
```

** 2.**  `vikingbot/config/schema.py`  `ProvidersConfig` 

```python
class ProvidersConfig(BaseModel):
    ...
    myprovider: ProviderConfig = ProviderConfig()
```

 `vikingbot status` 

** `ProviderSpec` **

|  |  |  |
|-------|-------------|---------|
| `litellm_prefix` |  LiteLLM  | `"dashscope"`  `dashscope/qwen-max` |
| `skip_prefixes` |  | `("dashscope/", "openrouter/")` |
| `env_extras` |  | `(("ZHIPUAI_API_KEY", "{api_key}"),)` |
| `model_overrides` |  | `(("kimi-k2.5", {"temperature": 1.0}),)` |
| `is_gateway` |  OpenRouter | `True` |
| `detect_by_key_prefix` |  API  | `"sk-or-"` |
| `detect_by_base_keyword` |  API  URL  | `"openrouter"` |
| `strip_model_prefix` |  | `True` AiHubMix |

</details>



**Langfuse**  LLM 

<details>
<summary><b>Langfuse </b></summary>

** 1**

 Docker  Langfuse

```bash
cd deploy/docker

./deploy_langfuse.sh
```

 `http:

** 2Langfuse Cloud**

1.  [langfuse.com](https:
2. 
3.  **Secret Key**  **Public Key**

****

 `~/.openviking/ov.conf`

```json
{
  "bot": {
    "langfuse": {
      "enabled": true,
      "secret_key": "sk-lf-vikingbot-secret-key-2026",
      "public_key": "pk-lf-vikingbot-public-key-2026",
      "base_url": "http://localhost:3000"
    }
  }
}
```

 Langfuse Cloud `https:

** Langfuse **
```bash
uv pip install -e ".[bot-langfuse]"
```

** vikingbot**
```bash
vikingbot gateway
```

****
-  trace
- Session  User 
- LLM 
- Token 
- `bot/docs/vikingbot-feedback-observability-design.md`

</details>


|  |  |  |
|--------|---------|-------------|
| `tools.restrictToWorkspace` | `true` |  `true` ****shell// |
| `channels.*.allowFrom` | `[]` |  ID  =  =  |
| `channels.*.ov_tools_enable` | `true` |  `false`  channel  OpenViking `openviking_*`/ OV  channel [#1352](https://github.com/volcengine/OpenViking/pull/1352) |


vikingbot 

**`ov.conf`  sandbox**
- `direct`
- `shared`

 sandbox 

<details>
<summary><b></b></summary>

****
```json
{
  "bot": {
    "sandbox": {
      "backend": "srt",
      "mode": "per-session"
    }
  }
}
```

****
|  |  |
|---------|-------------|
| `direct` |  |
| `srt` |  Anthropic  SRT  |

****
|  |  |
|------|-------------|
| `shared` |  |
| `per-session` |  |

****

**Direct **
```json
{
  "bot": {
    "sandbox": {
      "backends": {
        "direct": {
          "restrictToWorkspace": false
        }
      }
    }
  }
}
```

**SRT **
```json
{
  "bot": {
    "sandbox": {
      "backend": "srt",
      "backends": {
        "srt": {
          "nodePath": "node",
          "network": {
            "allowedDomains": [],
            "deniedDomains": [],
            "allowLocalBinding": false
          },
          "filesystem": {
            "denyRead": [],
            "allowWrite": [],
            "denyWrite": []
          },
          "runtime": {
            "cleanupOnExit": true,
            "timeout": 300
          }
        }
      }
    }
  }
}
```

**SRT **

SRT  `@anthropic-ai/sandbox-runtime`

****

SRT 
- `ripgrep` (rg) - 
- `bubblewrap` (bwrap) - 
- `socat` - 

** macOS **
```bash
brew install ripgrep bubblewrap socat
```

** Ubuntu/Debian **
```bash
sudo apt-get install -y ripgrep bubblewrap socat
```

** Fedora/CentOS **
```bash
sudo dnf install -y ripgrep bubblewrap socat
```



```bash
npm list -g @anthropic-ai/sandbox-runtime
```



```bash
npm install -g @anthropic-ai/sandbox-runtime
```

**Node.js **

 PATH  `node` 

```json
{
  "bot": {
    "sandbox": {
      "backends": {
        "srt": {
          "nodePath": "/usr/local/bin/node"
        }
      }
    }
  }
}
```

 Node.js 

```bash
which node
which nodejs
```

</details>



|  |  |
|---------|-------------|
| `ov chat -m "..."` |  |
| `ov chat` |  |
| `ov chat

`exit``quit``/exit``/quit``:q`  `Ctrl+D`
