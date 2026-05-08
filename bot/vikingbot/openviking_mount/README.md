
 OpenViking  OpenViking 





- ****:  OpenViking  `viking:
- ****:  resourcessessionuseragent 
- ****: 
- ****: 
- ****:  L0 (abstract)L1 (overview)L2 (details) 



```python
from vikingbot.openviking_mount import OpenVikingMount, MountConfig, MountScope
from pathlib import Path

config = MountConfig(
    mount_point=Path("./my_openviking_mount"),
    openviking_data_path=Path("./my_openviking_data"),
    scope=MountScope.RESOURCES,
    auto_init=True,
    read_only=False
)

with OpenVikingMount(config) as mount:
    files = mount.list_dir(mount.config.mount_point)
    for f in files:
        print(f"{f.name} ({'' if f.is_dir else ''})")
    
    content = mount.read_file(mount.config.mount_point / "some_file.md")
    print(content)
    
    abstract = mount.get_abstract(mount.config.mount_point / "some_dir")
    overview = mount.get_overview(mount.config.mount_point / "some_dir")
    print(f": {abstract}")
    print(f": {overview}")
    
    results = mount.search(" OpenViking")
    for r in results:
        print(f"{r.uri}")
```


```python
from vikingbot.openviking_mount import OpenVikingMountManager, get_mount_manager
from pathlib import Path

manager = get_mount_manager()

mount = manager.create_resources_mount(
    mount_id="my_resources",
    openviking_data_path=Path("./ov_data")
)

session_mount = manager.create_session_mount(
    session_id="session_123",
    openviking_data_path=Path("./ov_data")
)

mounts = manager.list_mounts()
for m in mounts:
    print(f"{m['id']} -> {m['mount_point']}")

mount = manager.get_mount("my_resources")

manager.remove_mount("my_resources", cleanup=True)
```


```
vikingbot/openviking_mount/
 __init__.py
 mount.py
 manager.py
```


### OpenVikingMount




|  |  |  |
|------|------|------|
| `config` | `MountConfig` |  |

#### MountConfig

|  |  |  |  |
|------|------|--------|------|
| `mount_point` | `Path` |  |  |
| `openviking_data_path` | `Path` |  | OpenViking  |
| `session_id` | `Optional[str]` | `None` |  IDsession  |
| `scope` | `MountScope` | `RESOURCES` |  |
| `auto_init` | `bool` | `True` |  |
| `read_only` | `bool` | `False` |  |


|  |  |
|----|------|
| `RESOURCES` |  |
| `SESSION` |  |
| `USER` |  |
| `AGENT` |  Agent  |
| `ALL` |  |


|  |  |
|------|------|
| `initialize()` |  OpenViking  |
| `list_dir(path)` |  |
| `read_file(path)` |  |
| `write_file(path, content)` |  |
| `mkdir(path)` |  |
| `delete(path, recursive)` | / |
| `get_abstract(path)` |  L0  |
| `get_overview(path)` |  L1  |
| `search(query, target_path)` |  |
| `add_resource(source_path, target_path)` |  |
| `sync_to_disk(path)` |  |
| `close()` |  |

### OpenVikingMountManager




|  |  |
|------|------|
| `create_mount(mount_id, ...)` |  |
| `get_mount(mount_id)` |  |
| `list_mounts()` |  |
| `remove_mount(mount_id, cleanup)` |  |
| `remove_all(cleanup)` |  |
| `create_session_mount(session_id, ...)` |  |
| `create_resources_mount(mount_id, ...)` |  |


|  |  |
|------|------|
| `get_mount_manager(base_mount_dir)` |  |


OpenViking URI 

```
OpenViking URI                    
-------------------               ------------------
viking://resources/foo     ->    {mount_point}/resources/foo
viking://session/bar       ->    {mount_point}/session/bar
viking://user/baz          ->    {mount_point}/user/baz
viking://agent/qux         ->    {mount_point}/agent/qux
```




```bash
cd /Users/bytedance/workspace/openviking/bot
.venv/bin/python test_openviking_mount.py
```


1. ****: OpenViking  `add_resource` 
2. ****: 
3. ****: `sync_to_disk` 
4. ****:  `read_only=True` 


-  vikingbot  SessionManager 
-  FUSE 
- 
- 
