from __future__ import annotations

from html import escape

from harnessdb.context import (
    list_memories,
    prepare_context,
    project_status,
    read_resource,
    remember_decision,
    search_project,
)
from harnessdb.filesystem import add_skill, project_tree
from harnessdb.project import ProjectRegistry
from harnessdb.retrieval import recursive_retrieve


def dashboard_html(project_id: str | None) -> bytes:
    project_json = escape(project_id or "")
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>HarnessDB Dashboard</title>
  <style>
    :root {{
      color-scheme: light;
      --bg: #f7f7f4;
      --panel: #ffffff;
      --text: #171717;
      --muted: #6b6f76;
      --line: #deded8;
      --accent: #0f766e;
      --accent-dark: #115e59;
      --warn: #b45309;
      --code: #f1f5f9;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: var(--bg);
      color: var(--text);
      font: 14px/1.45 -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }}
    header {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding: 14px 20px;
      border-bottom: 1px solid var(--line);
      background: #fff;
      position: sticky;
      top: 0;
      z-index: 2;
    }}
    h1 {{ margin: 0; font-size: 18px; font-weight: 650; }}
    main {{
      display: grid;
      grid-template-columns: 290px minmax(0, 1fr);
      gap: 18px;
      padding: 18px;
      max-width: 1500px;
      margin: 0 auto;
    }}
    section, aside {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      min-width: 0;
    }}
    aside {{ padding: 14px; align-self: start; position: sticky; top: 68px; }}
    .content {{ display: grid; gap: 18px; }}
    .panel {{ padding: 16px; }}
    h2 {{ margin: 0 0 12px; font-size: 15px; font-weight: 650; }}
    label {{ display: block; color: var(--muted); font-size: 12px; margin: 12px 0 6px; }}
    input, textarea, select {{
      width: 100%;
      border: 1px solid var(--line);
      border-radius: 6px;
      padding: 9px 10px;
      font: inherit;
      background: #fff;
      color: var(--text);
    }}
    textarea {{ min-height: 92px; resize: vertical; }}
    button {{
      border: 0;
      border-radius: 6px;
      padding: 9px 12px;
      font: inherit;
      font-weight: 600;
      color: white;
      background: var(--accent);
      cursor: pointer;
    }}
    button:hover {{ background: var(--accent-dark); }}
    .row {{ display: flex; gap: 8px; align-items: center; }}
    .row > * {{ min-width: 0; }}
    .muted {{ color: var(--muted); }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
    .stat-grid {{
      display: grid;
      grid-template-columns: repeat(4, minmax(120px, 1fr));
      gap: 10px;
    }}
    .stat {{
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 12px;
      background: #fbfbf8;
    }}
    .stat strong {{ display: block; font-size: 22px; line-height: 1.1; }}
    .list {{ display: grid; gap: 8px; }}
    .item {{
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 10px;
      background: #fff;
      overflow-wrap: anywhere;
    }}
    pre {{
      margin: 0;
      overflow: auto;
      max-height: 360px;
      background: var(--code);
      border-radius: 8px;
      padding: 12px;
      white-space: pre-wrap;
    }}
    .tabs {{ display: flex; gap: 6px; margin-bottom: 12px; flex-wrap: wrap; }}
    .tab {{
      background: #eef2f2;
      color: #123;
      border: 1px solid var(--line);
      padding: 7px 10px;
    }}
    .tab.active {{ background: var(--accent); color: #fff; border-color: var(--accent); }}
    .error {{ color: var(--warn); }}
    @media (max-width: 850px) {{
      main {{ grid-template-columns: 1fr; padding: 12px; }}
      aside {{ position: static; }}
      .stat-grid {{ grid-template-columns: repeat(2, minmax(120px, 1fr)); }}
    }}
  </style>
</head>
<body>
  <header>
    <h1>HarnessDB</h1>
    <div class="mono muted" id="project-pill"></div>
  </header>
  <main>
    <aside>
      <h2>Project</h2>
      <label for="project">Project ID</label>
      <input id="project" class="mono" value="{project_json}" placeholder="project id">
      <div class="row" style="margin-top:10px">
        <button id="load">Load</button>
        <button id="copy-url" type="button">Copy URL</button>
      </div>
      <label>Status</label>
      <div id="status-mini" class="muted">Not loaded</div>
      <label>URI Roots</label>
      <pre id="roots"></pre>
    </aside>
    <div class="content">
      <section class="panel">
        <h2>Overview</h2>
        <div class="stat-grid">
          <div class="stat"><span class="muted">Files</span><strong id="files">-</strong></div>
          <div class="stat"><span class="muted">Sessions</span><strong id="sessions">-</strong></div>
          <div class="stat"><span class="muted">Memories</span><strong id="memories-count">-</strong></div>
          <div class="stat"><span class="muted">Skills</span><strong id="skills">-</strong></div>
          <div class="stat"><span class="muted">Trajectories</span><strong id="trajectories">-</strong></div>
          <div class="stat"><span class="muted">Index</span><strong id="index">-</strong></div>
        </div>
      </section>
      <section class="panel">
        <div class="tabs">
          <button class="tab active" data-tab="context">Context</button>
          <button class="tab" data-tab="search">Search</button>
          <button class="tab" data-tab="memory">Memory</button>
          <button class="tab" data-tab="skills">Skills</button>
        </div>
        <div id="context-tab">
          <h2>Prepare Context</h2>
          <textarea id="task" placeholder="Describe the coding task"></textarea>
          <div class="row" style="margin-top:10px">
            <input id="budget" type="number" min="1000" step="1000" value="16000" aria-label="Token budget">
            <button id="prepare">Prepare</button>
          </div>
          <label>Context Packet</label>
          <pre id="packet"></pre>
          <label>Retrieval Trajectory</label>
          <div id="trajectory" class="list"></div>
        </div>
        <div id="search-tab" hidden>
          <h2>Search Project</h2>
          <div class="row">
            <input id="query" placeholder="Search text or path">
            <button id="search">Search</button>
          </div>
          <div id="results" class="list" style="margin-top:12px"></div>
          <label>Resource Preview</label>
          <pre id="resource"></pre>
        </div>
        <div id="memory-tab" hidden>
          <h2>Durable Memory</h2>
          <textarea id="decision" placeholder="Record a durable project decision"></textarea>
          <div class="row" style="margin-top:10px">
            <button id="remember">Remember</button>
            <button id="refresh-memory" type="button">Refresh</button>
          </div>
          <div id="memories" class="list" style="margin-top:12px"></div>
        </div>
        <div id="skills-tab" hidden>
          <h2>Project Skills</h2>
          <input id="skill-name" placeholder="Skill name">
          <textarea id="skill-body" placeholder="Skill instructions"></textarea>
          <div class="row" style="margin-top:10px">
            <button id="save-skill">Save Skill</button>
            <button id="refresh-tree" type="button">Refresh Tree</button>
          </div>
          <label>Filesystem View</label>
          <div id="tree" class="list"></div>
        </div>
      </section>
    </div>
  </main>
  <script>
    const $ = (id) => document.getElementById(id);
    const state = {{ project: "{project_json}" }};

    function api(path, options = {{}}) {{
      const url = new URL(path, window.location.origin);
      if (state.project) url.searchParams.set("project", state.project);
      return fetch(url, {{
        ...options,
        headers: {{ "Content-Type": "application/json", ...(options.headers || {{}}) }}
      }}).then(async (res) => {{
        const body = await res.json();
        if (!res.ok) throw new Error(body.error || res.statusText);
        return body;
      }});
    }}

    function showError(target, error) {{
      target.textContent = error.message || String(error);
      target.classList.add("error");
    }}

    async function loadStatus() {{
      state.project = $("project").value.trim();
      const url = new URL(window.location.href);
      url.searchParams.set("project", state.project);
      history.replaceState(null, "", url);
      $("project-pill").textContent = state.project;
      const status = await api("/api/project/status");
      $("status-mini").textContent = status.name + " - " + status.workspace_path;
      $("files").textContent = status.file_count_sample;
      $("sessions").textContent = status.session_count;
      $("memories-count").textContent = status.memory_count;
      $("skills").textContent = status.skill_count;
      $("trajectories").textContent = status.trajectory_count;
      $("index").textContent = status.index_status;
      $("roots").textContent = JSON.stringify(status.uri_roots, null, 2);
      await loadMemories();
    }}

    async function prepare() {{
      const packet = $("packet");
      packet.classList.remove("error");
      packet.textContent = "Preparing...";
      try {{
        const body = {{ task: $("task").value, budget: Number($("budget").value || 16000) }};
        const result = await api("/api/project/context", {{ method: "POST", body: JSON.stringify(body) }});
        packet.textContent = JSON.stringify(result, null, 2);
        renderTrajectory(result.retrieval_trajectory?.visited || []);
        await loadStatus();
      }} catch (error) {{ showError(packet, error); }}
    }}

    function renderTrajectory(rows) {{
      const target = $("trajectory");
      target.innerHTML = "";
      if (!rows.length) {{
        target.innerHTML = '<div class="muted">No trajectory yet.</div>';
        return;
      }}
      for (const row of rows.slice(0, 80)) {{
        const div = document.createElement("div");
        div.className = "item";
        div.innerHTML = `<strong>${{row.type}}</strong> <span class="mono">${{row.path}}</span><div class="muted">score ${{row.score}} - ${{row.reason}}</div>`;
        target.appendChild(div);
      }}
    }}

    async function search() {{
      const results = $("results");
      results.innerHTML = "";
      try {{
        const url = new URL("/api/project/search", window.location.origin);
        url.searchParams.set("project", state.project);
        url.searchParams.set("query", $("query").value);
        const matches = await fetch(url).then((res) => res.json());
        for (const item of matches) {{
          const div = document.createElement("button");
          div.className = "item";
          div.style.color = "var(--text)";
          div.style.background = "#fff";
          div.style.textAlign = "left";
          div.innerHTML = `<strong>${{item.path}}</strong><div class="mono muted">${{item.uri}}</div><div>${{item.snippet || ""}}</div>`;
          div.onclick = () => readResource(item.uri);
          results.appendChild(div);
        }}
      }} catch (error) {{
        results.innerHTML = `<div class="error">${{error.message}}</div>`;
      }}
    }}

    async function readResource(uri) {{
      const target = $("resource");
      target.classList.remove("error");
      target.textContent = "Loading...";
      try {{
        const url = new URL("/api/project/resource", window.location.origin);
        url.searchParams.set("project", state.project);
        url.searchParams.set("uri", uri);
        const resource = await fetch(url).then((res) => res.json());
        target.textContent = resource.content;
      }} catch (error) {{ showError(target, error); }}
    }}

    async function remember() {{
      await api("/api/project/memories", {{
        method: "POST",
        body: JSON.stringify({{ text: $("decision").value }})
      }});
      $("decision").value = "";
      await loadMemories();
      await loadStatus();
    }}

    async function saveSkill() {{
      await api("/api/project/skills", {{
        method: "POST",
        body: JSON.stringify({{ name: $("skill-name").value, body: $("skill-body").value }})
      }});
      $("skill-body").value = "";
      await loadTree();
      await loadStatus();
    }}

    async function loadTree() {{
      const target = $("tree");
      target.innerHTML = "";
      const tree = await api("/api/project/tree");
      for (const row of tree.entries.slice(0, 200)) {{
        const div = document.createElement("div");
        div.className = "item";
        div.innerHTML = `<strong>${{row.type}}</strong> <span class="mono">${{row.path}}</span><div class="mono muted">${{row.uri}}</div>`;
        target.appendChild(div);
      }}
    }}

    async function loadMemories() {{
      const target = $("memories");
      target.innerHTML = "";
      const rows = await api("/api/project/memories");
      if (!rows.length) {{
        target.innerHTML = '<div class="muted">No durable decisions yet.</div>';
        return;
      }}
      for (const row of rows.slice().reverse()) {{
        const div = document.createElement("div");
        div.className = "item";
        div.innerHTML = `<div>${{row.text}}</div><div class="mono muted">${{row.uri}}</div>`;
        target.appendChild(div);
      }}
    }}

    for (const tab of document.querySelectorAll(".tab")) {{
      tab.addEventListener("click", () => {{
        for (const other of document.querySelectorAll(".tab")) other.classList.remove("active");
        tab.classList.add("active");
        $("context-tab").hidden = tab.dataset.tab !== "context";
        $("search-tab").hidden = tab.dataset.tab !== "search";
        $("memory-tab").hidden = tab.dataset.tab !== "memory";
        $("skills-tab").hidden = tab.dataset.tab !== "skills";
        if (tab.dataset.tab === "skills") loadTree().catch((error) => alert(error.message));
      }});
    }}
    $("load").onclick = () => loadStatus().catch((error) => showError($("roots"), error));
    $("copy-url").onclick = () => navigator.clipboard.writeText(window.location.href);
    $("prepare").onclick = prepare;
    $("search").onclick = search;
    $("remember").onclick = () => remember().catch((error) => alert(error.message));
    $("refresh-memory").onclick = () => loadMemories().catch((error) => alert(error.message));
    $("save-skill").onclick = () => saveSkill().catch((error) => alert(error.message));
    $("refresh-tree").onclick = () => loadTree().catch((error) => alert(error.message));
    if (state.project) loadStatus().catch((error) => showError($("roots"), error));
  </script>
</body>
</html>
""".encode("utf-8")


def api_project_status(project_id: str | None) -> dict:
    project = _project(project_id)
    return project_status(project)


def api_project_memories(project_id: str | None) -> list[dict]:
    project = _project(project_id)
    return list_memories(project)


def api_remember_decision(project_id: str | None, payload: dict) -> dict:
    project = _project(project_id)
    return remember_decision(project, str(payload.get("text", "")), session_id=payload.get("session_id"))


def api_prepare_context(project_id: str | None, payload: dict) -> dict:
    project = _project(project_id)
    return prepare_context(
        project,
        str(payload.get("task", "")),
        budget=int(payload.get("budget", 16_000)),
        session_id=payload.get("session_id"),
        agent_id=str(payload.get("agent_id", "default")),
    )


def api_search_project(project_id: str | None, query: str) -> list[dict]:
    project = _project(project_id)
    return search_project(project, query, limit=50)


def api_read_resource(project_id: str | None, uri: str) -> dict:
    project = _project(project_id)
    return read_resource(project, uri)


def api_recursive_retrieve(project_id: str | None, query: str) -> dict:
    project = _project(project_id)
    return recursive_retrieve(project, query, limit=50)


def api_project_tree(project_id: str | None) -> dict:
    project = _project(project_id)
    return project_tree(project)


def api_add_skill(project_id: str | None, payload: dict) -> dict:
    project = _project(project_id)
    return add_skill(project, str(payload.get("name", "")), str(payload.get("body", "")))


def _project(project_id: str | None):
    if not project_id:
        raise ValueError("project required")
    return ProjectRegistry().get(project_id)
