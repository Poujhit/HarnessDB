


 `account-namespace-shared-session-design.md`  `extract_loop` 

- ****`isolate_user_scope_by_agent`  `isolate_agent_scope_by_user` 
- **user_id  session ** user_id
- ****events  role_id


1.  session user_id + agent_id
2.  LLM  role_id 
3.  account namespace policy 
4.  role_id

---



 `MemoryIsolationHandler` 

|  |  |
|------|------|
|  |  session messages  participant user_id  agent_id |
|  |  namespace policy + role_id  |
|  |  role_id  |
|  |  |


- **ExtractLoop** handler role_id
- **MemoryUpdater** handler 


-  session  CRUD 
-  namespace policy 
- 

---



```python
# openviking/session/memory/memory_isolation_handler.py

from dataclasses import dataclass
from typing import List, Optional, Set
from openviking.server.identity import RequestContext

@dataclass
class Participant:
    """"""
    role_id: str
    role_type: str
    account_id: str

@dataclass
class MemoryTarget:
    """"""
    uri: str
    owner_user_id: Optional[str]
    owner_agent_id: Optional[str]

class MemoryIsolationHandler:
    """"""

    def __init__(self, ctx: RequestContext):
        self.ctx = ctx
        self._participants: List[Participant] = []
        self._participants_loaded = False

    def load_participants_from_messages(self, messages: List[dict]) -> None:
        """
         session messages 

         role 
        - role="user" role_id  user_id
        - role="assistant" role_id  agent_id
        """
        pass

    def get_participant_user_ids(self) -> List[str]:
        """ user_id """
        pass

    def get_participant_agent_ids(self) -> List[str]:
        """ agent_id """
        pass

    def validate_role_id(self, role_id: str, role_type: str) -> bool:
        """
         role_id 
        - role_type="user"  role_id  participant user_ids 
        - role_type="agent"  role_id  participant agent_ids 
        """
        pass

    def calculate_memory_targets(
        self,
        role_id: Optional[str],
        role_type: str,
        memory_type: str,
        is_events: bool = False,
        events_range: Optional[dict] = None,
    ) -> List[MemoryTarget]:
        """
        

        Args:
            role_id:  role_id None ctx 
            role_type: "user"  "agent"
            memory_type: events, preferences, entities 
            is_events:  events 
            events_range: events  role_id

        Returns:
            MemoryTarget 
        """
        pass

    def _get_default_target(self, role_type: str) -> MemoryTarget:
        """ ctx """
        pass

    def _calculate_target_for_role(
        self,
        role_id: str,
        role_type: str,
        memory_type: str,
    ) -> MemoryTarget:
        """ role_id """
        pass
```


```python
def load_participants_from_messages(self, messages: List[dict]) -> None:
    """ session messages """
    seen_users: Set[str] = set()
    seen_agents: Set[str] = set()

    for msg in messages:
        role = msg.get("role")
        role_id = msg.get("role_id") or msg.get("role_id")

        if not role_id:
            continue

        if role == "user":
            if role_id not in seen_users:
                seen_users.add(role_id)
                self._participants.append(Participant(
                    role_id=role_id,
                    role_type="user",
                    account_id=self.ctx.account_id,
                ))
        elif role == "assistant":
            if role_id not in seen_agents:
                seen_agents.add(role_id)
                self._participants.append(Participant(
                    role_id=role_id,
                    role_type="agent",
                    account_id=self.ctx.account_id,
                ))

    if not self._participants:
        self._participants.append(Participant(
            role_id=self.ctx.user.user_id,
            role_type="user",
            account_id=self.ctx.account_id,
        ))
        self._participants.append(Participant(
            role_id=self.ctx.user.agent_id,
            role_type="agent",
            account_id=self.ctx.account_id,
        ))

    self._participants_loaded = True
```


 namespace policy 

```python
def _calculate_target_for_role(
    self,
    role_id: str,
    role_type: str,
    memory_type: str,
) -> MemoryTarget:
    """ role_id """
    policy = self.ctx.namespace_policy
    account_id = self.ctx.account_id

    if role_type == "user":
        if policy.isolate_user_scope_by_agent:
            agent_id = self._get_default_agent_id()
            base_uri = f"viking://user/{role_id}/agent/{agent_id}"
        else:
            base_uri = f"viking://user/{role_id}"

        return MemoryTarget(
            uri=f"{base_uri}/memories/{memory_type}",
            owner_user_id=role_id,
            owner_agent_id=agent_id if policy.isolate_user_scope_by_agent else None,
        )

    else:  # role_type == "agent"
        if policy.isolate_agent_scope_by_user:
            user_id = self._get_default_user_id()
            base_uri = f"viking://agent/{role_id}/user/{user_id}"
        else:
            base_uri = f"viking://agent/{role_id}"

        return MemoryTarget(
            uri=f"{base_uri}/memories/{memory_type}",
            owner_agent_id=role_id,
            owner_user_id=user_id if policy.isolate_agent_scope_by_user else None,
        )
```


```python
def calculate_memory_targets(
        self,
        role_id: Optional[str],
        role_type: str,
        memory_type: str,
        is_events: bool = False,
        events_range: Optional[dict] = None,
) -> List[MemoryTarget]:
    """"""

    if not is_events:
        if role_id is None:
            return [self._get_default_target(role_type)]

        if not self.validate_role_id(role_id, role_type):
            raise ValueError(
                f"role_id '{role_id}' is not in session participants. "
                f"Valid {role_type} participants: {self._get_valid_role_ids(role_type)}"
            )

        return [self._calculate_target_for_role(role_id, role_type, memory_type)]

    target_role_ids = self._extract_role_ids_from_messages_range(events_range)

    if not target_role_ids:
        target_role_ids = self._get_valid_role_ids("user")

    targets = []
    for uid in target_role_ids:
        targets.append(self._calculate_target_for_role(uid, "user", memory_type))

    return targets
```


```python
def validate_role_id(self, role_id: str, role_type: str) -> bool:
    """ role_id """
    if role_type == "user":
        return role_id in [p.role_id for p in self._participants if p.role_type == "user"]
    else:
        return role_id in [p.role_id for p in self._participants if p.role_type == "agent"]

def _get_valid_role_ids(self, role_type: str) -> List[str]:
    """ role_id """
    return [p.role_id for p in self._participants if p.role_type == role_type]
```

---



```python
# openviking/session/memory/extract_loop.py

class ExtractLoop:
    def __init__(self, ..., enable_isolation: bool = True):
        self.enable_isolation = enable_isolation
        self._isolation_handler: Optional[MemoryIsolationHandler] = None

    async def run(self):
        if self.enable_isolation:
            self._isolation_handler = MemoryIsolationHandler(self.ctx)
            messages = self.context_provider.get_session_messages()
            self._isolation_handler.load_participants_from_messages(messages)


    def _validate_operations(self, operations: Any) -> None:
        super()._validate_operations(operations)

        if self._isolation_handler:
            self._isolation_handler.validate_operations_role_ids(operations)
```


```python
# openviking/session/memory/memory_updater.py

class MemoryUpdater:
    def __init__(self, ..., isolation_handler: Optional[MemoryIsolationHandler] = None):
        self.isolation_handler = isolation_handler

    async def execute_operations(self, operations):
        if self.isolation_handler:
            targets = self.isolation_handler.calculate_memory_targets(...)
            for target in targets:
                await self._write_to_target(operation, target)
        else:
            await self._write_operations(operations)
```

---


```
Session Messages
      
      

 MemoryIsolation    ctx
    Handler      

         
         

   Participants 
  (user_id list,  
   agent_id list) 

         
         

 ExtractLoop     
  _validate_ops     LLM  role_id

         
         

 MemoryUpdater   
  execute_ops      

```

---



|  |  |
|---------|------|
| `test_extract_participants_from_messages` |  user/agent |
| `test_validate_role_id_valid` |  role_id  |
| `test_validate_role_id_invalid` |  role_id  |
| `test_calculate_targets_single` |  role_id  |
| `test_calculate_targets_multiple` |  role_id  |
| `test_namespace_policy_false_false` |  false  |
| `test_namespace_policy_true_false` | isolate_user_scope_by_agent=true |
| `test_namespace_policy_false_true` | isolate_agent_scope_by_user=true |
| `test_namespace_policy_true_true` |  true |


|  |  |
|---------|------|
| `test_extract_loop_with_isolation` |  |
| `test_events_multiple_users` | events  |
| `test_invalid_role_id_rejected` |  role_id  |

---



- ** role_id** session  role_id  ctx 
- **events range **
- ****


-  session  participant 
- 
-  account 

---


1.  `MemoryIsolationHandler` 
2.  participants 
3. 
4. 
5.  ExtractLoop
6.  MemoryUpdater
7. 

---


|  |  |
|------|------|
| `openviking/session/memory/memory_isolation_handler.py` |  |
| `openviking/session/memory/extract_loop.py` |  |
| `openviking/session/memory/memory_updater.py` |  |
| `tests/session/memory/test_memory_isolation_handler.py` |  |