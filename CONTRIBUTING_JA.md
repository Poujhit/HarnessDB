
OpenViking

- 
- 
- 
- 

---



- **Python**: 3.10
- **Go**: 1.22AGFS
- **Rust**: 1.91.1 `ov` CLI 
- **C++**: GCC 9  Clang 11C++17
- **CMake**: 3.12


- **Linux**: `build-essential`  `pkg-config` 
- **macOS**: Xcode Command Line Tools `xcode-select --install`
- **Windows**:  CMake  MinGW 


OpenViking**Wheel**

- **Windows**: x86_64
- **macOS**: x86_64arm64Apple Silicon
- **Linux**: x86_64arm64manylinux

FreeBSD`pip`[](


```bash
git clone https://github.com/YOUR_USERNAME/openviking.git
cd openviking
```


Python`uv`

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh

uv sync --all-extras
source .venv/bin/activate  # Linux/macOS
```


OpenVikingAGFS`binding-client`**AGFSGo****Rust CLI****C++**

```bash
uv pip install -e . --force-reinstall
```

`setup.py`AGFS `ov` CLIC++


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


Rust CLI`ov`OpenViking Server

`ov` OpenViking  Rust  CLI 

****: Rust >= 1.91.1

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
| **Ruff** |  | `pyproject.toml` |
| **mypy** |  | `pyproject.toml` |


[pre-commit](https:

1. **pre-commit**:
   ```bash
   pip install pre-commit
   ```

2. **git**:
   ```bash
   pre-commit install
   ```

`git commit``ruff`add


```bash
ruff format openviking/

ruff check openviking/

mypy openviking/
```


1. ****: 100
2. ****: 4
3. ****: 
4. ****: 
5. **Docstring**: API12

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


`tests/``asyncio_mode = "auto"``@pytest.mark.asyncio`****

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

`tests/conftest.py``client``AsyncOpenViking``uninitialized_client``temp_dir``sample_markdown_file` 

---



```bash
git checkout main
git pull origin main
git checkout -b feature/your-feature-name
```


- `feature/xxx` - 
- `fix/xxx` - 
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

GitHub

---


[Conventional Commits](https:

```
<type>(<scope>): <subject>

<body>

<footer>
```


|  |  |
|------|-------------|
| `feat` |  |
| `fix` |  |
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




- [ ] feat
- [ ] fix
- [ ] docs
- [ ] refactor
- [ ] 



- [ ] 
- [ ] 


- Fixes #123
- Related to #456


- [ ] 
- [ ] 
- [ ] 
- [ ] 
```

---


**GitHub Actions**


|  |  |  |
|-------|----------|-------------|
| **** | `pr.yml` | **Lint**RuffMypy**Test Lite**Linux + Python 3.10**01. Pull Request Checks** |
| **main** | `ci.yml` | **Test Full**OSLinux/Win/MacPy3.10-3.14**CodeQL**main**02. Main Branch Checks** |
| **** | `release.yml` | GitHubwheelGit**PyPI****03. Release** |
| **Cron** | `schedule.yml` | **CodeQL****04. Weekly Security Scan** |

PR review Docker Rust CLI 


Actions

RuffMypy

> ****: [pre-commit](https:



*   ****:
    *   `os_json`: OSJSON`["ubuntu-24.04"]`
    *   `python_json`: Python JSON`["3.10"]`

Linux/Mac/WinPython3.10-3.14

*   ****:
    *   `os_json`: OS`["ubuntu-24.04", "macos-14", "windows-latest"]`
    *   `python_json`: Python`["3.10", "3.11", "3.12", "3.13", "3.14"]`

CodeQL

Pythonwheel

*   ****:
    *   `os_json`: OS`["ubuntu-24.04", "ubuntu-24.04-arm", "macos-14", "macos-15-intel", "windows-latest"]`
    *   `python_json`: Python`["3.10", "3.11", "3.12", "3.13", "3.14"]`
    *   `build_sdist`: `true`
    *   `build_wheels`: wheel`true`

PyPIRun ID

*   ****:
    *   `target`: `testpypi``pypi``both`
    *   `build_run_id`: Run IDURL



> ****:
> `setuptools_scm`Git
> *   ****: `vX.Y.Z``v0.1.0``v1.2.3`
> *   ****: Git`v0.1.0` -> `0.1.0`
> *   **/**: `0.1.1.dev3`
> *   ****: **Summary****Notifications**`Successfully published to PyPI with version: 0.1.8`**Artifacts**

*   ****:
    *   `target`: 
        *   `none`: 
        *   `testpypi`: TestPyPI
        *   `pypi`: PyPI
        *   `both`: 
    *   `os_json`: 
    *   `python_json`: Python
    *   `build_sdist`: `true`
    *   `build_wheels`: wheel`true`

> ****:
> *   ****: PyPI**TestPyPI**PyPITestPyPI
> *   ****: PyPITestPyPIdev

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




1. ****: 
2. ****: 
3. ****: 

---


`docs/`Markdown

- `docs/en/` - 
- `docs/zh/` - 


1. 
2. 
3. 

---




1. ****: 
2. ****: 
3. ****: 
4. ****: 

---




- [GitHub Issues](https://github.com/volcengine/openviking/issues)
- [Discussions](https://github.com/volcengine/openviking/discussions)

---


