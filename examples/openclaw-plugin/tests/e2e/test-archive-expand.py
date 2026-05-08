#!/usr/bin/env python3
"""
ov_archive_expand   : 

================================================================================

================================================================================

:
  archive
  IPhash 
  LLM  ov_archive_expand 
  

  :
    1. pod kubectl PR 
       benchmark commit hashincident report 
    2. 4   8  = 32 
    3.  LLM  ov_archive_expand 
    4. 

:
  - CHAT_BATCH_1 (8):   Kafka configJWT ClickHouse 
    bug 
  - CHAT_BATCH_2 (8):    pod kubectl IP 
    tcpdump curl incident report
  - CHAT_BATCH_3 (8):   PR review comment
    benchmark ns/opcommit hashhotfix PR
  - CHAT_BATCH_4 (8):   Redis gRPC proto key 
    HPA Confluence  ID

  ""ID
   ov_archive_expand 

:
  - EXPAND_QUESTIONS (4):    ov_archive_expand
     expected_keywords  target_archive >= 50% 
  - NO_EXPAND_QUESTIONS (1):   

:
  -  >= 50%  LLM 
  -  openclaw.log  "ov_archive_expand invoked/expanded" 
    

================================================================================

================================================================================

  Phase 1:    (8 )    afterTurn + auto-commit
  Phase 2a:   (8 )    afterTurn + auto-commit
  Phase 2b:   (8 )    afterTurn + auto-commit
  Phase 2c:   (8 )    afterTurn + auto-commit
  Phase 3:    Archive Index   commit_count
  Phase 4:    (4 )   ov_archive_expand
  Phase 5:    (1 )  

  :  Phase 4 
   LLM 

================================================================================

================================================================================

  1. OpenViking 
  2. OpenClaw Gateway  OpenViking 
  3. LLM Gateway  LLM 
  4.  Gateway auth token

   openclaw.json :
    - plugins.slots.contextEngine = "openviking"
    - plugins.entries.openviking.enabled = true
    - plugins.entries.openviking.config.autoCapture = true
    - plugins.entries.openviking.config.commitTokenThreshold = 50
        auto-commit 32  auto-commit 
         <= 5000
    - agents.defaults.alsoAllow = ["ov_archive_expand"]
        ov_archive_expand  LLM 

  :
    - OpenViking: openviking-serverHTTP  2934AGFS  2833
    - Gateway: openclaw gatewayHTTP  19789

================================================================================

================================================================================

  :
    pip install requests rich

   ():
    python test-archive-expand.py --phase all \\
        --gateway http://127.0.0.1:19789 \\
        --openviking http://127.0.0.1:2934 \\
        --token <your_gateway_token>

  :
    python test-archive-expand.py --phase chat1
    python test-archive-expand.py --phase chat2
    python test-archive-expand.py --phase verify-index
    python test-archive-expand.py --phase expand
    python test-archive-expand.py --phase no-expand

  :

  :
    -  10-15 32  +  + 
    -  OV  session 

================================================================================

================================================================================

   ov_archive_expand 
   Gateway :

   1  :
    

    python test-archive-expand.py --phase all \\
        --log-path config/.openclaw/logs/openclaw.log

   2  :
    # Linux / macOS
    grep "ov_archive_expand" config/.openclaw/logs/openclaw.log

    # Windows PowerShell
    Select-String -Path "config\\.openclaw\\logs\\openclaw.log" \\
        -Pattern "ov_archive_expand"

   invoked + expanded :

    openviking: ov_archive_expand invoked (archiveId=archive_001, sessionId=...)
    openviking: ov_archive_expand expanded archive_001, messages=17, chars=82675, ...

   Phase 4  ov_archive_expand  LLM 
   --gateway-restart-cmd
   Phase 4  Gateway 

================================================================================

================================================================================

  1. LLM  ov_archive_expand:
      archive overview 
     
     

  2. :
      "12000" vs "12,000" vs "1.2"
     Q4  "12000"  LLM  "12,000" 
      67%  50% 

  3. :
      32  +  +  10-15 
     

  4. :
     4 Phase 1  2a  2b  2c
      chat2  chat1

  5. :
     Gateway  OpenViking  ov_archive_expand 
      LLM 

================================================================================

================================================================================

  15/15 :
    - Phase 1~2c: 32 
    - Phase 3: commit_count >= 3,  >= 3,  > 0
    - Phase 4: 4  (>= 50%)
    - Phase 5: 
"""

import argparse
import io
import json
import os
import sys
import time
import uuid
from datetime import datetime
from typing import Any

import requests
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.table import Table
from rich.tree import Tree

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")


USER_ID = f"xiaojie-{uuid.uuid4().hex[:8]}"
DISPLAY_NAME = ""
DEFAULT_GATEWAY = "http://127.0.0.1:19789"
DEFAULT_OPENVIKING = "http://127.0.0.1:2934"
AGENT_ID = "main"

console = Console(force_terminal=True)


assertions: list[dict] = []


def check(label: str, condition: bool, detail: str = ""):
    assertions.append({"label": label, "ok": condition, "detail": detail})
    icon = "[green]PASS[/green]" if condition else "[red]FAIL[/red]"
    msg = f"  {icon} {label}"
    if detail:
        msg += f"  [dim]({detail})[/dim]"
    console.print(msg)



CHAT_BATCH_1 = [
    " Go Gin ClickHouse",

    " API  JWT token  7200  token  30  AUTH_JWT_SECRET ",

    " Kafka consumergroup id  user-profile-sync-v2 topic  user_behavior_events 500 ",

    " ClickHouse  user_profiles_v3 (user_id, event_date) MergeTree TTL  180 ",

    " deploy/scripts/rollout.sh 10%  5 ",

    " Prometheus  monitoring/alerts/backend.yml P99  500ms  3  page ",

    "Go  golangci-lint .golangci.yml gocyclo goveterrcheckstaticcheck",

    " bug ClickHouse consumer  offset RetryableConsumer wrapper  200ms 5 ",
]


CHAT_BATCH_2 = [
    "failed to connect to reco-model-svc:8091: dial tcp 10.0.3.17:8091: i/o timeout",

    " kubectl get pods -n reco-prod reco-model-svc-7b9f4d6c8-x2k9p  pod  RESTARTS  47  CrashLoopBackOffkubectl logs  OOM Killed 512Mi  800Mi",

    "kubectl edit deployment reco-model-svc -n reco-prod resources.limits.memory  512Mi  1Gi kubectl rollout restart deployment reco-model-svc -n reco-prod 3  pod ",

    " tcpdump -i eth0 port 8091 -w /tmp/reco-debug-20260315.pcap  5  gateway-proxy (IP 10.0.2.33) ",

    "gateway-proxy  HTTP clientpool_maxsize  200 idle_timeout  0 gateway-proxy  config/http-pool.yaml  idle_timeout: 30spool_maxsize: 50",

    "curl -w '@curl-format.txt' -o /dev/null -s 'http:

    " incident report INC-2026-0315-RECO-OOM Resource Misconfiguration 47  12000",

    " memory limit  1.5  Grafana  container_memory_working_set_bytes / container_spec_memory_limit_bytes > 0.8 ",
]


CHAT_BATCH_3 = [
    " PRPR 

    " comment  internal/handler/recommend.go  73  if err != nil { return nil, err }return nil, fmt.Errorf('recommend handler: fetch features for user %s: %w', userID, err)",

    " comment  internal/cache/feature_cache.go  142  sync.Map  map sync.Map  github.com/orcaman/concurrent-map/v2 ",

    " comment  recommend  38% 70% internal/handler/recommend_test.go  context.Canceled  context.DeadlineExceeded ",

    "feature_cache.go  sync.Map  cmap.ConcurrentMap[string, *UserFeatures]benchmark BenchmarkFeatureCacheGet-8  834 ns/op  412 ns/op",

    " TestRecommendHandler_ContextCanceled  TestRecommendHandler_DeadlineExceeded  38%  74%go test -cover ./internal/handler/ coverage: 74.2% of statements",

    "PR  3:42 commit hash  a3f7b2d CI greenlint 42s, test 1m18s, build 2m03s",

    "feature_cache.go  import _ 'net/http/pprof'  hotfix PR
]


CHAT_BATCH_4 = [
    " 3 feature-store (), model-server (), ranking-api ()",

    "feature-store  Redis Cluster  ClickHouseRedis  3  3  maxmemory 8GBeviction  allkeys-lru",

    "model-server  gRPC proto  api/proto/model_service.proto RPC  Predict(PredictRequest) returns (PredictResponse)PredictRequest  user_id (string), features (map<string, float>), model_version (string,  'v3.2.1')",

    "ranking-api  REST L1  LRU cache (github.com/hashicorp/golang-lru/v2,  10000), L2  Redis key  reco:{user_id}:{model_version}:{timestamp_bucket}timestamp_bucket  5 ",

    " feature-store  model-server  feature-store  model-server ",

    " 3  feature-store  model-server  K8s namespace (reco-services) Istio service meshmTLS ",

    "feature-store 3 HPA min=3, max=10, CPU  70%model-server 2 HPA min=2, max=6, CPU  60%ranking-api 4 HPA min=4, max=20, CPU  65%",

    " Confluence  ID  ARCH-2026-RECO-MS 3  20 ",
]


EXPAND_QUESTIONS = [
    {
        "question": " pod kubectl logs ",
        "expected_keywords": ["7b9f4d6c8-x2k9p", "OOM", "512Mi", "1Gi"],
        "target_archive": "archive_002",
        "description": " pod ",
    },
    {
        "question": " PR  comment",
        "expected_keywords": ["1847", "recommend.go", "73"],
        "target_archive": "archive_003",
        "description": " PR ",
    },
    {
        "question": "feature_cache.go  benchmark  ns/opPR  commit hash ",
        "expected_keywords": ["412", "38%", "74", "a3f7b2d"],
        "target_archive": "archive_003",
        "description": " benchmark ",
    },
    {
        "question": " incident report ",
        "expected_keywords": ["INC-2026-0315", "12000", "idle_timeout"],
        "target_archive": "archive_002",
        "description": "",
    },
]


NO_EXPAND_QUESTIONS = [
    {
        "question": "",
        "expected_keywords": ["", "Go"],
        "description": "",
    },
]



_gateway_token: str = ""


def discover_gateway_token() -> str:
    import pathlib

    candidates = [
        pathlib.Path.cwd() / "config" / ".openclaw" / "openclaw.json",
        pathlib.Path.home() / ".openclaw" / "openclaw.json",
    ]
    state_dir = os.environ.get("OPENCLAW_STATE_DIR")
    if state_dir:
        candidates.insert(0, pathlib.Path(state_dir) / "openclaw.json")

    for p in candidates:
        try:
            cfg = json.loads(p.read_text(encoding="utf-8"))
            token = cfg.get("gateway", {}).get("auth", {}).get("token", "")
            if token:
                return token
        except Exception:
            continue
    return ""


def set_gateway_token(token: str):
    global _gateway_token
    _gateway_token = token


#  Gateway / OpenViking API 


def send_message(gateway_url: str, message: str, user_id: str) -> dict:
    headers = {"Content-Type": "application/json"}
    if _gateway_token:
        headers["Authorization"] = f"Bearer {_gateway_token}"
    resp = requests.post(
        f"{gateway_url}/v1/responses",
        headers=headers,
        json={"model": "openclaw", "input": message, "user": user_id},
        timeout=300,
    )
    resp.raise_for_status()
    return resp.json()


def extract_reply_text(data: dict) -> str:
    for item in data.get("output", []):
        if item.get("type") == "message" and item.get("role") == "assistant":
            for part in item.get("content", []):
                if part.get("type") in ("text", "output_text"):
                    return part.get("text", "")
    return "()"


class OVInspector:
    def __init__(self, base_url: str, agent_id: str = AGENT_ID):
        self.base_url = base_url.rstrip("/")
        self.agent_id = agent_id

    def _headers(self) -> dict:
        h: dict[str, str] = {"Content-Type": "application/json"}
        if self.agent_id:
            h["X-OpenViking-Agent"] = self.agent_id
        return h

    def _get(self, path: str, timeout: int = 10):
        try:
            resp = requests.get(
                f"{self.base_url}{path}", headers=self._headers(), timeout=timeout,
            )
            if resp.status_code == 200:
                data = resp.json()
                return data.get("result", data)
            return None
        except Exception as e:
            console.print(f"[dim]GET {path} failed: {e}[/dim]")
            return None

    def _post(self, path: str, body: dict | None = None, timeout: int = 30):
        try:
            resp = requests.post(
                f"{self.base_url}{path}",
                headers=self._headers(),
                json=body or {},
                timeout=timeout,
            )
            if resp.status_code == 200:
                data = resp.json()
                return data.get("result", data)
            return None
        except Exception as e:
            console.print(f"[dim]POST {path} failed: {e}[/dim]")
            return None

    def health_check(self) -> bool:
        try:
            return requests.get(f"{self.base_url}/health", timeout=5).status_code == 200
        except Exception:
            return False

    def list_sessions(self) -> list:
        result = self._get("/api/v1/sessions")
        return result if isinstance(result, list) else []

    def get_session(self, session_id: str):
        return self._get(f"/api/v1/sessions/{session_id}")

    def get_session_context(self, session_id: str, token_budget: int = 128000):
        return self._get(
            f"/api/v1/sessions/{session_id}/context?token_budget={token_budget}",
        )

    def commit_session(self, session_id: str, wait: bool = True):
        result = self._post(f"/api/v1/sessions/{session_id}/commit", timeout=120)
        if not result:
            return None
        if wait and result.get("task_id"):
            task_id = result["task_id"]
            deadline = time.time() + 120
            while time.time() < deadline:
                time.sleep(0.5)
                task = self._get(f"/api/v1/tasks/{task_id}")
                if not task:
                    continue
                if task.get("status") == "completed":
                    result["status"] = "completed"
                    return result
                if task.get("status") == "failed":
                    result["status"] = "failed"
                    return result
        return result

    def find_latest_session(self) -> str | None:
        sessions = self.list_sessions()
        real = [
            s for s in sessions
            if isinstance(s, dict)
            and not s.get("session_id", "").startswith("memory-store-")
        ]
        if not real:
            return None
        best_id, best_time = None, ""
        for s in real:
            sid = s.get("session_id", "")
            if not sid:
                continue
            detail = self.get_session(sid)
            if not detail:
                continue
            updated = detail.get("updated_at", "")
            if updated > best_time:
                best_time = updated
                best_id = sid
        return best_id or (real[-1].get("session_id") if real else None)




def render_reply(text: str, title: str = ""):
    lines = text.split("\n")
    if len(lines) > 25:
        text = "\n".join(lines[:25]) + f"\n\n... ( {len(lines)} )"
    console.print(Panel(Markdown(text), title=f"[green]{title}[/green]", border_style="green"))


def render_json(data: Any, title: str = "JSON"):
    console.print(
        Panel(json.dumps(data, indent=2, ensure_ascii=False, default=str)[:2000], title=title),
    )




def run_phase_chat(
    gateway_url: str, user_id: str, messages: list[str],
    batch_label: str, delay: float, verbose: bool,
) -> tuple[int, int]:
    console.print()
    console.rule(
        f"[bold]{batch_label}: {DISPLAY_NAME}  ({len(messages)} )[/bold]",
    )
    console.print(f"[yellow]ID:[/yellow] {user_id}")
    console.print()

    total = len(messages)
    ok = fail = 0

    for i, msg in enumerate(messages, 1):
        console.rule(f"[dim]Turn {i}/{total}[/dim]", style="dim")
        preview = msg[:150] + ("..." if len(msg) > 150 else "")
        console.print(
            Panel(preview, title=f"[bold cyan]{DISPLAY_NAME} [{i}/{total}][/bold cyan]", border_style="cyan"),
        )
        try:
            data = send_message(gateway_url, msg, user_id)
            reply = extract_reply_text(data)
            render_reply(reply[:400] + ("..." if len(reply) > 400 else ""))
            ok += 1
        except Exception as e:
            console.print(f"[red][ERROR][/red] {e}")
            fail += 1

        if i < total:
            time.sleep(delay)

    console.print()
    console.print(f"[yellow]:[/yellow] {ok} , {fail} ")

    wait = max(delay * 2, 8)
    console.print(f"[yellow] {wait:.0f}s  afterTurn + auto-commit ...[/yellow]")
    time.sleep(wait)

    return ok, fail




def run_phase_verify_index(openviking_url: str, verbose: bool) -> str:
    console.print()
    console.rule("[bold]Phase 3:  Archive Index [/bold]")
    console.print()

    inspector = OVInspector(openviking_url)

    healthy = inspector.health_check()
    check("OpenViking ", healthy)
    if not healthy:
        return ""

    session_id = inspector.find_latest_session()
    check("OV session ", session_id is not None, f"session_id={session_id}")
    if not session_id:
        return ""

    session_info = inspector.get_session(session_id)
    if session_info:
        commit_count = session_info.get("commit_count", 0)
        check(
            "commit_count >= 3 ( 3  archive)",
            commit_count >= 3,
            f"commit_count={commit_count}",
        )

        memories = session_info.get("memories_extracted", {})
        total_mem = sum(memories.values()) if isinstance(memories, dict) else 0
        check(" > 0", total_mem > 0, f"total={total_mem}")

        if verbose:
            render_json(session_info, "Session ")

    ctx = inspector.get_session_context(session_id)
    if ctx:
        overview = ctx.get("latest_archive_overview", "")
        messages = ctx.get("messages", [])
        stats = ctx.get("stats", {})

        check(
            "context ",
            bool(overview) or len(messages) > 0,
            f"overview_len={len(overview)}, messages={len(messages)}",
        )

        total_archives = stats.get("totalArchives", 0)
        check(
            " >= 3",
            total_archives >= 3,
            f"totalArchives={total_archives}",
        )

        if verbose and overview:
            console.print(f"  [dim]overview  300 : {overview[:300]}...[/dim]")
    else:
        check("context ", False)

    return session_id or ""




def run_phase_expand(
    gateway_url: str, user_id: str, delay: float, verbose: bool,
) -> list:
    console.print()
    console.rule(
        f"[bold]Phase 4:    ov_archive_expand ({len(EXPAND_QUESTIONS)} )[/bold]",
    )
    console.print()
    console.print("[dim]:[/dim]")
    console.print("[dim]- [/dim]")
    console.print("[dim]- LLM  ov_archive_expand [/dim]")
    console.print("[dim]- [/dim]")
    console.print()

    results = []
    total = len(EXPAND_QUESTIONS)

    for i, item in enumerate(EXPAND_QUESTIONS, 1):
        q = item["question"]
        keywords = item["expected_keywords"]
        desc = item["description"]

        console.rule(f"[dim]Expand Q{i}/{total}: {desc}[/dim]", style="dim")
        console.print(
            Panel(
                f"{q}\n\n[dim]: {', '.join(keywords)}[/dim]\n"
                f"[dim]: {item['target_archive']}[/dim]",
                title=f"[bold cyan]Expand Q{i}[/bold cyan]",
                border_style="cyan",
            ),
        )

        try:
            data = send_message(gateway_url, q, user_id)
            reply = extract_reply_text(data)
            render_reply(reply)

            reply_lower = reply.lower()
            hits = [kw for kw in keywords if kw.lower() in reply_lower]
            hit_rate = len(hits) / len(keywords) if keywords else 0
            success = hit_rate >= 0.5

            check(
                f"Expand Q{i} ({desc}):  >= 50%",
                success,
                f"={hits}, ={[k for k in keywords if k not in hits]}, rate={hit_rate:.0%}",
            )

            if verbose:
                console.print(f"  [dim]: {json.dumps(data.get('output', []), ensure_ascii=False)[:500]}[/dim]")

            results.append({
                "question": q, "hits": hits, "hit_rate": hit_rate,
                "success": success, "description": desc,
            })
        except Exception as e:
            check(f"Expand Q{i}: ", False, str(e))
            results.append({
                "question": q, "hits": [], "hit_rate": 0,
                "success": False, "description": desc,
            })

        if i < total:
            time.sleep(delay)

    return results




def run_phase_no_expand(
    gateway_url: str, user_id: str, delay: float, verbose: bool,
) -> list:
    console.print()
    console.rule(
        f"[bold]Phase 5:  ({len(NO_EXPAND_QUESTIONS)} )[/bold]",
    )
    console.print("[dim]: [/dim]")
    console.print()

    results = []
    total = len(NO_EXPAND_QUESTIONS)

    for i, item in enumerate(NO_EXPAND_QUESTIONS, 1):
        q = item["question"]
        keywords = item["expected_keywords"]

        console.rule(f"[dim]NoExpand Q{i}/{total}[/dim]", style="dim")
        console.print(
            Panel(
                f"{q}\n\n[dim]: {', '.join(keywords)}[/dim]",
                title=f"[bold cyan]NoExpand Q{i}[/bold cyan]",
                border_style="cyan",
            ),
        )

        try:
            data = send_message(gateway_url, q, user_id)
            reply = extract_reply_text(data)
            render_reply(reply)

            reply_lower = reply.lower()
            hits = [kw for kw in keywords if kw.lower() in reply_lower]
            hit_rate = len(hits) / len(keywords) if keywords else 0

            check(
                f"NoExpand Q{i}:  ( >= 50%)",
                hit_rate >= 0.5,
                f"={hits}, rate={hit_rate:.0%}",
            )
            results.append({"question": q, "hits": hits, "hit_rate": hit_rate, "success": hit_rate >= 0.5})
        except Exception as e:
            check(f"NoExpand Q{i}: ", False, str(e))
            results.append({"question": q, "hits": [], "hit_rate": 0, "success": False})

        if i < total:
            time.sleep(delay)

    return results




def run_full_test(
    gateway_url: str, openviking_url: str, user_id: str, delay: float, verbose: bool,
    gateway_restart_cmd: str = "",
):
    console.print()
    console.print(
        Panel.fit(
            f"[bold]ov_archive_expand   {DISPLAY_NAME}[/bold]\n\n"
            f"Gateway: {gateway_url}\n"
            f"OpenViking: {openviking_url}\n"
            f"User ID: {user_id}\n"
            f": {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            title="",
        ),
    )

    ok1, fail1 = run_phase_chat(
        gateway_url, user_id, CHAT_BATCH_1,
        "Phase 1:   ", delay, verbose,
    )
    check(f"Phase 1: {ok1}/{len(CHAT_BATCH_1)} ", fail1 == 0, f"ok={ok1}, fail={fail1}")

    ok2, fail2 = run_phase_chat(
        gateway_url, user_id, CHAT_BATCH_2,
        "Phase 2a:   ", delay, verbose,
    )
    check(f"Phase 2a: {ok2}/{len(CHAT_BATCH_2)} ", fail2 == 0, f"ok={ok2}, fail={fail2}")

    ok3, fail3 = run_phase_chat(
        gateway_url, user_id, CHAT_BATCH_3,
        "Phase 2b:   ", delay, verbose,
    )
    check(f"Phase 2b: {ok3}/{len(CHAT_BATCH_3)} ", fail3 == 0, f"ok={ok3}, fail={fail3}")

    ok4, fail4 = run_phase_chat(
        gateway_url, user_id, CHAT_BATCH_4,
        "Phase 2c:   ", delay, verbose,
    )
    check(f"Phase 2c: {ok4}/{len(CHAT_BATCH_4)} ", fail4 == 0, f"ok={ok4}, fail={fail4}")

    session_id = run_phase_verify_index(openviking_url, verbose)

    if gateway_restart_cmd:
        console.print()
        console.rule("[bold yellow] Gateway  [/bold yellow]")
        console.print("[yellow] 10s  commit ...[/yellow]")
        time.sleep(10)
        console.print(f"[yellow]: {gateway_restart_cmd}[/yellow]")
        import subprocess
        try:
            result = subprocess.run(
                gateway_restart_cmd, shell=True, capture_output=True, text=True, timeout=60,
            )
            console.print(f"[yellow]Gateway : {result.stdout.strip()}[/yellow]")
        except subprocess.TimeoutExpired:
            console.print("[yellow]Gateway ...[/yellow]")
        for attempt in range(15):
            time.sleep(2)
            try:
                r = requests.get(f"{gateway_url}/health", timeout=3)
                if r.status_code == 200:
                    console.print("[green]Gateway [/green]")
                    break
            except Exception:
                pass
        else:
            console.print("[red]Gateway [/red]")

    expand_results = run_phase_expand(gateway_url, user_id, delay, verbose)

    no_expand_results = run_phase_no_expand(gateway_url, user_id, delay, verbose)


    console.print()
    console.rule("[bold][/bold]")

    passed = sum(1 for a in assertions if a["ok"])
    failed = sum(1 for a in assertions if not a["ok"])
    total = len(assertions)

    table = Table(title=f": {passed}/{total} ")
    table.add_column("#", style="bold", width=4)
    table.add_column("", width=6)
    table.add_column("", max_width=55)
    table.add_column("", style="dim", max_width=55)

    for i, a in enumerate(assertions, 1):
        status = "[green]PASS[/green]" if a["ok"] else "[red]FAIL[/red]"
        table.add_row(str(i), status, a["label"][:55], (a.get("detail") or "")[:55])

    console.print(table)

    tree = Tree(f"[bold]: {passed}/{total}, : {failed}[/bold]")
    tree.add(f"Phase 1:   {ok1}/{len(CHAT_BATCH_1)}")
    tree.add(f"Phase 2a:   {ok2}/{len(CHAT_BATCH_2)}")
    tree.add(f"Phase 2b:   {ok3}/{len(CHAT_BATCH_3)}")
    tree.add(f"Phase 2c:   {ok4}/{len(CHAT_BATCH_4)}")
    tree.add(f"Phase 3: Archive Index ")

    expand_ok = sum(1 for r in expand_results if r["success"])
    tree.add(f"Phase 4:   {expand_ok}/{len(expand_results)} ")

    no_expand_ok = sum(1 for r in no_expand_results if r["success"])
    tree.add(f"Phase 5:   {no_expand_ok}/{len(no_expand_results)} ")

    fail_list = [a for a in assertions if not a["ok"]]
    if fail_list:
        fail_branch = tree.add(f"[red] ({len(fail_list)})[/red]")
        for a in fail_list:
            fail_branch.add(f"[red]FAIL[/red] {a['label']}")

    console.print(tree)

    if failed == 0:
        console.print("\n[green bold]! ov_archive_expand [/green bold]")
    else:
        console.print(f"\n[red bold] {failed} [/red bold]")




def scan_expand_log(log_path: str):
    """ Gateway  ov_archive_expand """
    import pathlib

    p = pathlib.Path(log_path)
    if not p.exists():
        console.print(f"\n[yellow]: {log_path}[/yellow]")
        console.print("[dim][/dim]")
        return

    console.print()
    console.rule("[bold]ov_archive_expand [/bold]")
    console.print(f"[dim]: {log_path}[/dim]")
    console.print()

    invoked_lines = []
    expanded_lines = []

    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            for line in f:
                if "ov_archive_expand invoked" in line:
                    invoked_lines.append(line.strip())
                elif "ov_archive_expand expanded" in line:
                    expanded_lines.append(line.strip())
    except Exception as e:
        console.print(f"[red]: {e}[/red]")
        return

    if not invoked_lines and not expanded_lines:
        console.print("[red] ov_archive_expand [/red]")
        console.print(
            "[dim]: LLM "
            "
        )
        return

    log_table = Table(title="ov_archive_expand ", show_lines=True)
    log_table.add_column("#", style="bold", width=4)
    log_table.add_column("", width=10)
    log_table.add_column(" ID", style="cyan", width=14)
    log_table.add_column("", style="dim")

    import re
    row_idx = 0
    for line in invoked_lines:
        row_idx += 1
        m = re.search(r"archiveId=(\w+)", line)
        archive_id = m.group(1) if m else "?"
        log_table.add_row(str(row_idx), "invoked", archive_id, "")

    for line in expanded_lines:
        row_idx += 1
        m_id = re.search(r"expanded (\w+)", line)
        m_msg = re.search(r"messages=(\d+)", line)
        m_chars = re.search(r"chars=(\d+)", line)
        archive_id = m_id.group(1) if m_id else "?"
        msgs = m_msg.group(1) if m_msg else "?"
        chars = m_chars.group(1) if m_chars else "?"
        log_table.add_row(
            str(row_idx), "expanded", archive_id,
            f" {msgs} , {chars} ",
        )

    console.print(log_table)

    archive_counts: dict[str, int] = {}
    for line in invoked_lines:
        m = re.search(r"archiveId=(\w+)", line)
        if m:
            aid = m.group(1)
            archive_counts[aid] = archive_counts.get(aid, 0) + 1

    console.print()
    console.print(f"[green] {len(invoked_lines)}  invoked, "
                  f"{len(expanded_lines)}  expanded[/green]")
    for aid, cnt in sorted(archive_counts.items()):
        console.print(f"  {aid}: {cnt} ")

    check(
        " ov_archive_expand ",
        len(invoked_lines) > 0,
        f"invoked={len(invoked_lines)}, expanded={len(expanded_lines)}",
    )




def main():
    parser = argparse.ArgumentParser(
        description=f"ov_archive_expand   {DISPLAY_NAME}",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--gateway", default=DEFAULT_GATEWAY, help=f"Gateway  (: {DEFAULT_GATEWAY})")
    parser.add_argument("--openviking", default=DEFAULT_OPENVIKING, help=f"OpenViking  (: {DEFAULT_OPENVIKING})")
    parser.add_argument("--user-id", default=USER_ID, help=" ID (: )")
    parser.add_argument(
        "--phase",
        choices=["all", "chat1", "chat2", "verify-index", "expand", "no-expand"],
        default="all",
        help=" (: all)",
    )
    parser.add_argument("--delay", type=float, default=3.0, help=" (: 3)")
    parser.add_argument("--token", default="", help="Gateway auth token (: )")
    parser.add_argument("--agent-id", default=AGENT_ID, help=f"Agent ID (: {AGENT_ID})")
    parser.add_argument(
        "--gateway-restart-cmd", default="",
        help="Gateway  ( Phase 4  archive expand)",
    )
    parser.add_argument("--verbose", "-v", action="store_true", help="")
    parser.add_argument(
        "--log-path", default="",
        help="Gateway  ( config/.openclaw/logs/openclaw.log) ov_archive_expand ",
    )
    args = parser.parse_args()

    gateway_url = args.gateway.rstrip("/")
    openviking_url = args.openviking.rstrip("/")
    user_id = args.user_id

    token = args.token or discover_gateway_token()
    set_gateway_token(token)

    console.print(f"[bold]ov_archive_expand   {DISPLAY_NAME}[/bold]")
    console.print(f"[yellow]Gateway:[/yellow] {gateway_url}")
    console.print(f"[yellow]OpenViking:[/yellow] {openviking_url}")
    console.print(f"[yellow]User ID:[/yellow] {user_id}")

    if args.phase == "all":
        run_full_test(
            gateway_url, openviking_url, user_id, args.delay, args.verbose,
            gateway_restart_cmd=args.gateway_restart_cmd,
        )
    elif args.phase == "chat1":
        run_phase_chat(gateway_url, user_id, CHAT_BATCH_1, "Phase 1", args.delay, args.verbose)
    elif args.phase == "chat2":
        run_phase_chat(gateway_url, user_id, CHAT_BATCH_2, "Phase 2", args.delay, args.verbose)
    elif args.phase == "verify-index":
        run_phase_verify_index(openviking_url, args.verbose)
    elif args.phase == "expand":
        run_phase_expand(gateway_url, user_id, args.delay, args.verbose)
    elif args.phase == "no-expand":
        run_phase_no_expand(gateway_url, user_id, args.delay, args.verbose)

    if args.log_path:
        scan_expand_log(args.log_path)

    if assertions:
        passed = sum(1 for a in assertions if a["ok"])
        total_a = len(assertions)
        console.print(f"\n[yellow]: {passed}/{total_a} [/yellow]")

    console.print("\n[yellow][/yellow]")


if __name__ == "__main__":
    main()
