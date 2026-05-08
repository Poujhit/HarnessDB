<div align="center">

<a href="https://openviking.ai/" target="_blank">
  <picture>
    <img alt="OpenViking" src="docs/images/ov-logo.png" width="200px" height="auto">
  </picture>
</a>


[English](README.md) / [](README_CN.md) / 

<a href="https:

[![][release-shield]][release-link]
[![][github-stars-shield]][github-stars-link]
[![][github-issues-shield]][github-issues-shield-link]
[![][github-contributors-shield]][github-contributors-link]
[![][license-shield]][license-shield-link]
[![][last-commit-shield]][last-commit-shield-link]

 

 <a href="./docs/en/about/01-about-us.md

<a href="https://trendshift.io/repositories/19668" target="_blank"><img src="https://trendshift.io/api/badge/repositories/19668" alt="volcengine%2FOpenViking | Trendshift" style="width: 250px; height: 55px;" width="250" height="55"/></a>

</div>

---



AIAI

- ****: 
- ****: 
- ****: RAG
- ****: RAG
- ****: 


**OpenViking**AI****

OpenVikingRAG****

OpenViking

- ****  ****: 
- ****  ****: L0/L1/L23
- ****  ****: 
- ****  ****: 
- ****  ****: 

---



OpenViking

- **Python**: 3.10
- **Rust**: CargoRAGFSCLI
- **C++**: GCC 9  Clang 11
- ****: LinuxmacOSWindows
- ****: 



```bash
pip install openviking --upgrade --force-reinstall
```


```bash
curl -fsSL https://raw.githubusercontent.com/volcengine/OpenViking/main/crates/ov_cli/install.sh | bash
```



```bash
cargo install --git https://github.com/volcengine/OpenViking ov_cli
```


OpenViking
- **VLM**: 
- **Embedding**: 


OpenViking3VLM

|  |  | API |
|----------|-------------|-------------|
| `volcengine` | Volcengine Doubao | [Volcengine](https://console.volcengine.com/ark/region:ark+cn-beijing/overview?briefPage=0&briefType=introduce&type=new&utm_content=OpenViking&utm_medium=devrel&utm_source=OWO&utm_term=OpenViking) |
| `openai` | OpenAIAPI | [OpenAI](https://platform.openai.com) |


<details>
<summary><b>VolcengineDoubao</b></summary>

VolcengineID

```json
{
  "vlm": {
    "provider": "volcengine",
    "model": "doubao-seed-2-0-pro-260215",
    "api_key": "your-api-key",
    "api_base": "https://ark.cn-beijing.volces.com/api/v3"
  }
}
```

ID[Volcengine ARK](https:

```json
{
  "vlm": {
    "provider": "volcengine",
    "model": "ep-20241220174930-xxxxx",
    "api_key": "your-api-key",
    "api_base": "https://ark.cn-beijing.volces.com/api/v3"
  }
}
```

</details>

<details>
<summary><b>OpenAI</b></summary>

OpenAIAPI

```json
{
  "vlm": {
    "provider": "openai",
    "model": "gpt-4o",
    "api_key": "your-api-key",
    "api_base": "https://api.openai.com/v1"
  }
}
```

OpenAI

```json
{
  "vlm": {
    "provider": "openai",
    "model": "gpt-4o",
    "api_key": "your-api-key",
    "api_base": "https://your-custom-endpoint.com/v1"
  }
}
```

</details>



 `~/.openviking/ov.conf` 

```json
{
  "storage": {
    "workspace": "/home/your-name/openviking_workspace"
  },
  "log": {
    "level": "INFO",
    "output": "stdout"
  },
  "embedding": {
    "dense": {
      "api_base" : "<api-endpoint>",
      "api_key"  : "<your-api-key>",
      "provider" : "<provider-type>",
      "dimension": 1024,
      "model"    : "<model-name>"
    },
    "max_concurrent": 10
  },
  "vlm": {
    "api_base" : "<api-endpoint>",
    "api_key"  : "<your-api-key>",
    "provider" : "<provider-type>",
    "model"    : "<model-name>",
    "max_concurrent": 100
  }
}
```

> ****: Embedding`volcengine`Doubao`openai``azure``jina``ollama``voyage``dashscope``minimax``cohere``vikingdb``gemini``pip install "google-genai>=1.0.0"` `litellm``local` VLM`volcengine``openai``openai-codex``kimi``glm` 


 

<details>
<summary><b>1: VolcengineDoubao</b></summary>

```json
{
  "storage": {
    "workspace": "/home/your-name/openviking_workspace"
  },
  "log": {
    "level": "INFO",
    "output": "stdout"
  },
  "embedding": {
    "dense": {
      "api_base" : "https://ark.cn-beijing.volces.com/api/v3",
      "api_key"  : "your-volcengine-api-key",
      "provider" : "volcengine",
      "dimension": 1024,
      "model"    : "doubao-embedding-vision-251215"
    },
    "max_concurrent": 10
  },
  "vlm": {
    "api_base" : "https://ark.cn-beijing.volces.com/api/v3",
    "api_key"  : "your-volcengine-api-key",
    "provider" : "volcengine",
    "model"    : "doubao-seed-2-0-pro-260215",
    "max_concurrent": 100
  }
}
```

</details>

<details>
<summary><b>2: OpenAI</b></summary>

```json
{
  "storage": {
    "workspace": "/home/your-name/openviking_workspace"
  },
  "log": {
    "level": "INFO",
    "output": "stdout"
  },
  "embedding": {
    "dense": {
      "api_base" : "https://api.openai.com/v1",
      "api_key"  : "your-openai-api-key",
      "provider" : "openai",
      "dimension": 3072,
      "model"    : "text-embedding-3-large"
    },
    "max_concurrent": 10
  },
  "vlm": {
    "api_base" : "https://api.openai.com/v1",
    "api_key"  : "your-openai-api-key",
    "provider" : "openai",
    "model"    : "gpt-4-vision-preview",
    "max_concurrent": 100
  }
}
```

</details>


Linux/macOS

```bash
export OPENVIKING_CONFIG_FILE=~/.openviking/ov.conf
```

Windows

PowerShell:

```powershell
$env:OPENVIKING_CONFIG_FILE = "$HOME/.openviking/ov.conf"
```

cmd.exe:

```bat
set "OPENVIKING_CONFIG_FILE=%USERPROFILE%\.openviking\ov.conf"
```

>  ****: 


 CLI/

localhostovcli.conf

```json
{
  "url": "http://localhost:1933",
  "timeout": 60.0
}
```

Linux/macOS

```bash
export OPENVIKING_CLI_CONFIG_FILE=~/.openviking/ovcli.conf
```

Windows

PowerShell:

```powershell
$env:OPENVIKING_CLI_CONFIG_FILE = "$HOME/.openviking/ovcli.conf"
```

cmd.exe:

```bat
set "OPENVIKING_CLI_CONFIG_FILE=%USERPROFILE%\.openviking\ovcli.conf"
```


>  ****: ov.confovcli.conf

OpenViking


```bash
openviking-server
```



```bash
nohup openviking-server > /data/log/openviking.log 2>&1 &
```


```bash
ov status
ov add-resource https://github.com/volcengine/OpenViking # --wait
ov ls viking://resources/
ov tree viking://resources/volcengine -L 2
ov find "what is openviking"
ov grep "openviking" --uri viking://resources/volcengine/OpenViking/docs/zh
```

OpenViking 


VikingBotOpenVikingAI

```bash
pip install "openviking[bot]"

uv pip install -e ".[bot]"

openviking-server --with-bot

ov chat
```

---


AIOpenVikingHTTP

 **OpenViking**:
**veLinux****Volcengine Elastic Compute ServiceECS**

 **[: ECS](./docs/en/getting-started/03-quickstart-server.md)**



* : LoCoMo10https:
* : OpenVikingOpenClaw/
* OpenViking: 0.1.18
* : seed-2.0-code
* : https://github.com/ZaynJarvis/openclaw-eval/tree/main

|  |  | :  |
|----------|------------------|------------------|
| OpenClaw(memory-core) |	35.65% |	24,611,530 |
| OpenClaw + LanceDB (-memory-core) |	44.55% |	51,574,530 |
| OpenClaw + OpenViking Plugin (-memory-core) |	52.08% |	4,264,396 |
| OpenClaw + OpenViking Plugin (+memory-core) |	51.23% |	2,099,622 |

* :
OpenViking
- : OpenClaw43%91%LanceDB15%96%
- : OpenClaw49%83%LanceDB17%92%

 **[: OpenClaw](examples/openclaw-plugin/README.md)**

 **[: OpenCode](examples/opencode-memory-plugin/README.md)**

 **[: Claude Code](examples/claude-code-memory-plugin/README.md)**

--


OpenViking511


`viking:

`ls``find`: [Viking URI](./docs/en/concepts/04-viking-uri.md) | [](./docs/en/concepts/02-context-types.md)

```
viking://
 resources/
    my_project/
       docs/
          api/
          tutorials/
       src/
    ...
 user/
    memories/
        preferences/
           writing_style
           coding_habits
        ...
 agent/
     skills/
        search_code
        analyze_data
        ...
     memories/
     instructions/
```


OpenViking3
- **L0Abstract**: 
- **L1Overview**: 
- **L2Details**: 

: [](./docs/en/concepts/03-context-layers.md)

```
viking://resources/my_project/
 .abstract
 .overview
 docs/
    .abstract
    .overview
    api/
       .abstract
       .overview
       auth.md
       endpoints.md
    ...
 src/
     ...
```


OpenViking****

1. ****: 
2. ****: 
3. ****: 
4. ****: 
5. ****: 

: [](./docs/en/concepts/07-retrieval.md)


OpenVikingURI`viking:

: [](./docs/en/concepts/07-retrieval.md)


OpenViking

- ****: 
- ****: 

: [](./docs/en/concepts/08-session.md)

---



[](./docs/en/)


**[](./docs/en/about/01-about-us.md)**


OpenVikingAI

- **Star**
- [**Web**](https:
- 
  -  **Lark**: QR  [QR](./docs/en/about/01-about-us.md#lark-group)
  -  **WeChat**: QR  [QR](./docs/en/about/01-about-us.md#wechat-group)
  -  **Discord**: [Discord](https://discord.com/invite/eHvx8E9XF3)
  -  **XTwitter**: [](https://x.com/openvikingai)
- ****OpenViking

AI


[![Star History Chart](https://api.star-history.com/svg?repos=volcengine/OpenViking&type=timeline&legend=top-left)](https://www.star-history.com/#volcengine/OpenViking&type=timeline&legend=top-left)



[SECURITY.md](SECURITY.md) 


OpenViking

- ****: AGPLv3 - [LICENSE](./LICENSE)
- **crates/ov_cli**: Apache 2.0 - [LICENSE](./crates/ov_cli/LICENSE)
- **examples**: Apache 2.0 - [LICENSE](./examples/LICENSE)
- **third_party**: 




[release-shield]: https://img.shields.io/github/v/release/volcengine/OpenViking?color=369eff&labelColor=black&logo=github&style=flat-square
[release-link]: https://github.com/volcengine/OpenViking/releases
[license-shield]: https://img.shields.io/badge/license-AGPLv3-white?labelColor=black&style=flat-square
[license-shield-link]: https://github.com/volcengine/OpenViking/blob/main/LICENSE
[last-commit-shield]: https://img.shields.io/github/last-commit/volcengine/OpenViking?color=c4f042&labelColor=black&style=flat-square
[last-commit-shield-link]: https://github.com/volcengine/OpenViking/commits/main
[github-stars-shield]: https://img.shields.io/github/stars/volcengine/OpenViking?labelColor&style=flat-square&color=ffcb47
[github-stars-link]: https://github.com/volcengine/OpenViking
[github-issues-shield]: https://img.shields.io/github/issues/volcengine/OpenViking?labelColor=black&style=flat-square&color=ff80eb
[github-issues-shield-link]: https://github.com/volcengine/OpenViking/issues
[github-contributors-shield]: https://img.shields.io/github/contributors/volcengine/OpenViking?color=c4f042&labelColor=black&style=flat-square
[github-contributors-link]: https://github.com/volcengine/OpenViking/graphs/contributors
