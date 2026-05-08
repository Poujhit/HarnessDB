
 OpenViking 

-  Bug
- 
- 
- 

---



- **Python**: 3.10+
- **Go**: 1.22+ ( AGFS )
- **Rust**: 1.91.1+ `ov` CLI
- **C++ **: GCC 9+  Clang 11+ ( C++17)
- **CMake**: 3.12+


- **Linux**:  `build-essential` `pkg-config`
- **macOS**:  Xcode Command Line Tools`xcode-select --install`
- **Windows**:  CMake  MinGW


OpenViking  **Wheel** 

- **Windows**: x86_64
- **macOS**: x86_64, arm64 (Apple Silicon)
- **Linux**: x86_64, arm64 (manylinux)

 FreeBSD  `pip` [](


```bash
git clone https://github.com/YOUR_USERNAME/openviking.git
cd openviking
```


 `uv`  Python 

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh

uv sync --all-extras
source .venv/bin/activate  # Linux/macOS
```


OpenViking  `binding-client`  **AGFS (Go)**  **Rust CLI** **C++ **

```bash
uv pip install -e . --force-reinstall
```

 `setup.py` AGFS `ov` CLI  C++ 


 `~/.openviking/ov.conf`

```json
{
  "embedding": {
    "dense": {
      "provider": "volcengine",
      "api_key": "your-api-key",
      "model": "doubao-embedding-vision-251215",
      "api_base": "https://ark.cn-beijing.volces.com/api/v3",
      "dimension": 1024,
      "input": "multimodal"
    }
  },
  "vlm": {
    "api_key": "your-api-key",
    "model": "doubao-seed-2-0-pro-260215",
    "api_base": "https://ark.cn-beijing.volces.com/api/v3"
  }
}
```



```bash
export OPENVIKING_CONFIG_FILE=~/.openviking/ov.conf
```


```python
import asyncio
import openviking as ov

async def main():
    client = ov.AsyncOpenViking(path="./test_data")
    await client.initialize()
    print("OpenViking initialized successfully!")
    await client.close()

asyncio.run(main())
```


Rust CLI (`ov`)  OpenViking Server 

 `ov` OpenViking Rust  CLI 

```bash
cargo install --path crates/ov_cli

curl -fsSL https://raw.githubusercontent.com/volcengine/OpenViking/main/crates/ov_cli/install.sh | bash
```

 `ov

---


```
openviking/
 pyproject.toml
 Cargo.toml
 third_party/
    agfs/

 openviking/           # Python SDK
    async_client.py
    sync_client.py
    client/
    console/
    core/
    message/
    models/
    parse/
    resource/
    retrieve/
    server/
    service/
    session/
    storage/
    telemetry/
    trace/
    utils/
    prompts/

 crates/
    ov_cli/
        src/
        install.sh

 src/

 tests/
    client/
    console/
    core/
    parse/
    resource/
    retrieve/
    server/
    service/
    session/
    storage/
    telemetry/
    vectordb/
    integration/

 docs/
     en/
     zh/
```

---




|  |  |  |
|------|---------|--------|
| **Ruff** | Linting, ,  | `pyproject.toml` |
| **mypy** |  | `pyproject.toml` |


 [pre-commit](https:

1. ** pre-commit**
   ```bash
   pip install pre-commit
   ```

2. ** git hooks**
   ```bash
   pre-commit install
   ```

 `git commit` `ruff`


```bash
ruff format openviking/

ruff check openviking/

mypy openviking/
```


1. ****100 
2. ****4 
3. ****
4. ****
5. **Docstrings** API  1-2 

---



```bash
pytest

pytest tests/client/ -v
pytest tests/server/ -v
pytest tests/parse/ -v

pytest tests/client/test_lifecycle.py

pytest tests/client/test_lifecycle.py::TestClientInitialization::test_initialize_success

pytest -k "search" -v

pytest --cov=openviking --cov-report=term-missing
```


 `tests/`  `asyncio_mode = "auto"`**** `@pytest.mark.asyncio` 

```python
# tests/client/test_example.py
from openviking import AsyncOpenViking


class TestAsyncOpenViking:
    async def test_initialize(self, uninitialized_client: AsyncOpenViking):
        await uninitialized_client.initialize()
        assert uninitialized_client._service is not None
        await uninitialized_client.close()

    async def test_add_resource(self, client: AsyncOpenViking, sample_markdown_file):
        result = await client.add_resource(
            path=str(sample_markdown_file),
            reason="test document"
        )
        assert "root_uri" in result
        assert result["root_uri"].startswith("viking://")
```

 fixture  `tests/conftest.py`  `client` `AsyncOpenViking``uninitialized_client``temp_dir``sample_markdown_file` 

---



issue  PR 

|  |  |  |
|------|------|------------|
| Integration | Bot | `@yeshion23333` |
| Integration | OpenClaw Plugin | `@Mijamind719``@wlff123` |
| Platform | Framework / Multi-tenant / Resources / Session | `@qin-ctx` |
| Platform | Incremental / Scheduled Update | `@myysy` |
| Knowledge | Memory | `@chenjw` |
| Knowledge | Retrieval / Directory Semantics | `@zhoujh01` |
| Storage & Security | Virtual FS / File Encryption | `@chuanbao666``@baojun-zhang` |

 @ 


 issuePR  owner 

|  |  |  |  |  /  |
|------|------|----------------|------------|-------------------|
| Integration | Bot Runtime | `bot/vikingbot``bot/bridge`bot  | `@yeshion23333` | `@chenjw` |
| Integration | OpenClaw Plugin | `examples/openclaw-plugin`remote mode | `@Mijamind719``@wlff123` | `@LinQiang391` |
| Platform | Server & Multi-tenant | `openviking/server``openviking/service`authidentityadmin | `@qin-ctx` | `@MaojiaSheng` |
| Platform | Resource & Session Lifecycle | `openviking/resource``openviking/session`session  | `@qin-ctx` | `@MaojiaSheng` |
| Platform | Incremental & Scheduled Update | `openviking/resource/watch_manager.py``openviking/resource/watch_scheduler.py` | `@myysy` | `@qin-ctx` |
| Knowledge | Memory Engine | `openviking/session/memory``memory_extractor.py``memory_deduplicator.py` | `@chenjw` | `@qin-ctx` |
| Knowledge | Retrieval & Directory Semantics | `openviking/retrieve` | `@zhoujh01` | `@qin-ctx` |
| Storage & Security | VFS / AGFS Path Semantics | `openviking/storage``openviking/pyagfs` | `@chuanbao666``@baojun-zhang` | `@zhoujh01` |
| Storage & Security | Encryption & Data Safety | `openviking/crypto` | `@chuanbao666``@baojun-zhang` | `@zhoujh01` |

 owner 


- `@MaojiaSheng`
- `@qin-ctx`
- `@zhoujh01`

 issue  owner  review


-  issue  PR 
- 
-  issue
-  PR 


Issue  `bug``enhancement``question` 

|  |  |
|------|------|
| `good first issue` |  |
| `help wanted` |  review  |
| `needs-design` |  |
| `needs-review` |  review  PR |




|  |  |  |
|------|----------|------------|
|  |  issue  PR |  `good first issue`  |
|  |  |  `help wanted` |
|  |  |  issue  review  |
|  Reviewer  |  |  review |



```bash
git checkout main
git pull origin main
git checkout -b feature/your-feature-name
```


- `feature/xxx` - 
- `fix/xxx` - Bug 
- `docs/xxx` - 
- `refactor/xxx` - 


- 
- 
- 


```bash
git add .
git commit -m "feat: add new parser for xlsx files"
```


```bash
git push origin feature/your-feature-name
```

 GitHub  Pull Request

---


 [Conventional Commits](https://www.conventionalcommits.org/)

```
<type>(<scope>): <subject>

<body>

<footer>
```


|  |  |
|------|-------------|
| `feat` |  |
| `fix` | Bug  |
| `docs` |  |
| `style` |  |
| `refactor` |  |
| `perf` |  |
| `test` |  |
| `chore` | / |


```bash
git commit -m "feat(parser): add support for xlsx files"

git commit -m "fix(retrieval): fix score calculation in rerank"

git commit -m "docs: update quick start guide"

git commit -m "refactor(storage): simplify interface methods"
```

---






```markdown
## Summary



## Type of Change

- [ ] New feature (feat)
- [ ] Bug fix (fix)
- [ ] Documentation (docs)
- [ ] Refactoring (refactor)
- [ ] Other

## Testing


- [ ] Unit tests pass
- [ ] Manual testing completed

## Related Issues

- Fixes #123
- Related to #456

## Checklist

- [ ] Code follows project style guidelines
- [ ] Tests added for new functionality
- [ ] Documentation updated (if needed)
- [ ] All tests pass
```

---


 **GitHub Actions** 


|  |  |  |
|-------|----------|-------------|
| **Pull Request** | `pr.yml` |  **Lint** (Ruff, Mypy)  **Test Lite** (Linux + Python 3.10 )( **01. Pull Request Checks**) |
| **Push to Main** | `ci.yml` |  **Test Full** (Linux/Win/Mac Py3.10-3.14)  **CodeQL** ()( **02. Main Branch Checks**) |
| **Release Published** | `release.yml` |  GitHub  Release  wheel  Git Tag  **PyPI**( **03. Release**) |
| **Weekly Cron** | `schedule.yml` |  **CodeQL** ( **04. Weekly Security Scan**) |

 PR review Docker  Rust CLI 


 "Actions" 

 (Ruff)  (Mypy) 

> **** [pre-commit](https:



*   **Inputs**:
    *   `os_json`:  JSON  ( `["ubuntu-24.04"]`)
    *   `python_json`: Python  JSON  ( `["3.10"]`)

 (Linux/Mac/Win)  Python  (3.10-3.14) 

*   **Inputs**:
    *   `os_json`:  (: `["ubuntu-24.04", "macos-14", "windows-latest"]`)
    *   `python_json`: Python  (: `["3.10", "3.11", "3.12", "3.13", "3.14"]`)

 CodeQL 

 Python wheel 

*   **Inputs**:
    *   `os_json`:  (: `["ubuntu-24.04", "ubuntu-24.04-arm", "macos-14", "macos-15-intel", "windows-latest"]`)
    *   `python_json`: Python  (: `["3.10", "3.11", "3.12", "3.13", "3.14"]`)
    *   `build_sdist`:  (: `true`)
    *   `build_wheels`:  Wheel  (: `true`)

 ID PyPI

*   **Inputs**:
    *   `target`:  (`testpypi`, `pypi`, `both`)
    *   `build_run_id`:  Workflow  Run ID ( URL )



> ** Tag **
>  `setuptools_scm`  Git Tag 
> *   **Tag ** `vX.Y.Z`  `v0.1.0`, `v1.2.3`Tag 
> *   **Release ** Release  Git Tag `v0.1.0` -> `0.1.0`
> *   **/ Tag ** Tag  `0.1.1.dev3`
> *   **** Workflow  **Summary** **Notifications**  `Successfully published to PyPI with version: 0.1.8` **Artifacts** 

*   **Inputs**:
    *   `target`: 
        *   `none`: 
        *   `testpypi`:  TestPyPI Beta 
        *   `pypi`:  PyPI
        *   `both`: 
    *   `os_json`:  ()
    *   `python_json`: Python  ()
    *   `build_sdist`:  (: `true`)
    *   `build_wheels`:  Wheel  (: `true`)

> ****
> *   **** PyPI  **TestPyPI** PyPI  TestPyPI 
> *   ****PyPI  TestPyPI **** Tag  dev 

---





1. ****
   - Python 
   - OpenViking 
   - 

2. ****
   - 
   - 

3. ****

4. ****




1. ****
2. ****
3. ****

---


 Markdown  `docs/` 

- `docs/en/` - 
- `docs/zh/` - 


1. 
2. 
3. 

---




1. ****
2. ****
3. ****
4. ****

---




- [GitHub Issues](https://github.com/volcengine/openviking/issues)
- [Discussions](https://github.com/volcengine/openviking/discussions)

---


