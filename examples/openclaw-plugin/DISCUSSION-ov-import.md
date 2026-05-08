

 `examples/openclaw-plugin`  OpenClaw  OpenViking  context-engine  session contextmemory recall/store/forgetarchive expand local/remote OpenViking runtime 

 OpenViking  resource  skill OpenClaw  OpenClaw  OpenViking

- ResourcePDFMarkdown `viking://resources/...`
- Skill`SKILL.md`skill raw skill  MCP tool dict `viking://agent/skills/...`

 RFC  OpenClaw plugin HTTP 


1.  OpenClaw  OpenViking resource
2.  OpenClaw  OpenViking skill
3. 
   - LLM tool`ov_import`
   - slash command`/ov-import`
4.  `kind: "resource" | "skill"`  `resource`
5.  HTTP server  OpenViking 
6.  `OpenVikingClient.addResource()` / `OpenVikingClient.addSkill()` resource  skill 
7.  OpenClaw  resource  skill


-  OpenViking  resource/skill API
-  OpenViking parser 
- 
- slash command  raw `SKILL.md`  MCP dict JSON LLM tool  `data` 


OpenViking resource 

-  URL`http://``https://`
- Git  URL`git@``ssh:
- /Lark  URL
- `.zip`
- raw text content

 parser 

- /`.txt``.text``.md``.markdown``.mdown``.mkd``.pdf``.html``.htm`
- Office/`.docx``.doc``.pptx``.xlsx``.xls``.xlsm``.epub`
- `.png``.jpg``.jpeg``.gif``.bmp``.webp``.svg`
- `.mp3``.wav``.ogg``.flac``.aac``.m4a``.opus`
- `.mp4``.avi``.mov``.mkv``.webm``.flv``.wmv`
-  text  `.py``.js``.ts``.go``.rs``.java``.cpp``.json``.yaml``.toml``.csv``.rst``.proto``.tf``.vue`

media parser 


OpenViking  skill 

- HTTP API`POST /api/v1/skills`
- Service `ResourceService.add_skill(...)`
- Processor`SkillProcessor.process_skill(...)`
- `viking://agent/skills/{skill_name}`



-  `SKILL.md` 
-  `SKILL.md`  skill 
- zip /
- raw `SKILL.md` 
- dict  skill 
- MCP tool dict `mcp_to_skill()`  skill

HTTP  HTTP  `/api/v1/skills` / `/api/v1/resources/temp_upload` `temp_file_id`  `/api/v1/skills`



 LLM 

- LLM tool`ov_import`
- slash command`/ov-import`

 `kind` 

```ts
kind?: "resource" | "skill";
```



```ts
kind = "resource";
```

 resource 

```text
/ov-import ./README.md --to viking://resources/openviking-readme --wait
```

 skill 

```text
/ov-import ./skills/install-openviking-memory --kind skill --wait
```




- `ov_resource_import`
- `ov_skill_import`



- `/ov-import`
- LLM `ov_import`
-  resource 
- `kind=skill` 
-  resource  skill






```text
ov_import
```



```ts
{
  kind?: "resource" | "skill"; // default: resource

  source?: string; // local path, directory path, public URL, Git URL

  data?: unknown;

  to?: string;
  parent?: string;
  reason?: string;
  instruction?: string;

  wait?: boolean;
  timeout?: number;
}
```



- `kind`  `resource`
- `kind=resource`
  -  `source`
  - `source`  URL  Git URL
  - `to`  `parent` 
  -  `data`
- `kind=skill`
  -  `source`  `data`
  - `source`  `SKILL.md`skill  zip
  - `data`  raw `SKILL.md`  MCP tool dict
  -  resource-only `to``parent``reason``instruction`

 OpenViking resource/skill 


Resource  `to`  `parent` 

- `to` resource URI
- `parent` OpenViking URL 
-  OpenViking  `viking:

 URI  `to`

```text
/ov-import ./README.md --to viking://resources/openviking-readme --wait
```



```text
viking://resources/openviking-readme
```

 `parent`

```text
/ov-import ./README.md --parent viking://resources/docs --wait
```



```text
viking://resources/docs/README
```




```text
/ov-import <source> [--kind resource|skill] [--to URI] [--parent URI] [--reason TEXT] [--instruction TEXT] [--wait] [--timeout SEC]
```

 resource

```text
/ov-import ./README.md --to viking://resources/openviking-readme --wait
```

 resource

```text
/ov-import https://github.com/volcengine/OpenViking --to viking://resources/openviking-repo --reason "OpenViking source docs"
```

 skill

```text
/ov-import ./skills/install-openviking-memory --kind skill --wait
/ov-import ./SKILL.md --kind skill --wait
```

Slash command  raw multi-line `SKILL.md`  MCP dict JSON LLM tool  `data` 

 v1 

```ts
strict?: boolean;
ignoreDirs?: string;
include?: string;
exclude?: string;
preserveStructure?: boolean;
```


 `OpenVikingClient` 

- `uploadTempFile(filePath)`
- `zipDirectoryForUpload(dirPath)`
- `addResource(input)`
- `addSkill(input)`

`ov_import`  `/ov-import`  `kind` 

```ts
if (kind === "skill") {
  return client.addSkill(...);
}
return client.addResource(...);
```

/

```text
local file/dir
  -> if dir: zip locally
  -> POST /api/v1/resources/temp_upload
  -> POST /api/v1/resources or /api/v1/skills with temp_file_id
```

 resource 

```text
remote URL / Git URL
  -> POST /api/v1/resources with path
```

Skill raw data 

```text
raw SKILL.md or MCP dict
  -> POST /api/v1/skills with data
```


 OpenViking HTTP server 

- 
-  `/api/v1/resources/temp_upload`
-  zip
- zip  JavaScript  `zip` 
- resource  `to`  `parent` 


 `ov_import`  resource  skill  OpenViking OpenClaw 



- LLM tool`memory_search`
- slash command`/memory-search`

`memory_search`  OpenViking CLI 

1.  resource  skill
2.  resource  `root_uri`  skill  `uri`
3.  LLM  URI 


`ov_import`  resource 

- `root_uri`
- `status`
- `queue_status` `wait=true`
- warnings/errors
- 



```text
Imported OpenViking resource: viking://resources/openviking-readme
Processing: completed
Try: /memory-search "OpenViking install" --uri viking://resources/openviking-readme
```

`ov_import`  skill  skill URI skill 

```text
Imported OpenViking skill: viking://agent/skills/install-openviking-memory
Processing: completed
Try: /memory-search "<query>" --uri viking://agent/skills
```


v1 

```ts
{
  query: string;
  uri?: string;   // default: search resources and skills
  limit?: number; // default: plugin config or 10
}
```



```text
/memory-search "OpenViking install" --uri viking://resources/openviking-readme
/memory-search "API usage" --uri viking://resources
/memory-search "<query>" --uri viking://agent/skills
```

 LLM tool 

```ts
{
  query: "OpenViking install",
  uri: "viking://resources/openviking-readme",
  limit: 5
}
```


`memory_search`  OpenViking  `/api/v1/search/find` OpenViking find  raw HTTP 

```ts
{
  status: "ok",
  result: {
    memories: MatchedContext[];
    resources: MatchedContext[];
    skills: MatchedContext[];
    total: number;
    query_plan?: unknown;
    provenance?: unknown;
  }
}
```

 `MatchedContext` 

```ts
{
  context_type: "memory" | "resource" | "skill";
  uri: string;
  level: number;
  score: number;
  category: string;
  match_reason: string;
  relations: Array<{
    uri: string;
    abstract: string;
  }>;
  abstract: string;
  overview?: string | null;
}
```

 `memory_search` 

1.  `content.text`
2.  OpenViking  `details`



```text
Found 4 OpenViking results for "OpenViking install"

Resources
1. viking://resources/openviking-readme/README.md
   OpenViking installation guide and setup commands...
   score: 0.82

2. viking://resources/openviking-readme/INSTALL.md
   Plugin install flow for OpenClaw and OpenViking...
   score: 0.76

Skills
1. viking://agent/skills/install-openviking-memory
   Install and operate OpenViking memory integration...
   score: 0.69
```



```ts
{
  content: [
    {
      type: "text",
      text: "Found 4 OpenViking results..."
    }
  ],
  details: {
    action: "searched",
    query: "OpenViking install",
    uri: "viking://resources/openviking-readme",
    total: 4,
    memories: [],
    resources: [
      {
        context_type: "resource",
        uri: "viking://resources/openviking-readme/README.md",
        level: 2,
        score: 0.82,
        category: "",
        match_reason: "...",
        relations: [],
        abstract: "OpenViking installation guide and setup commands...",
        overview: "..."
      }
    ],
    skills: [
      {
        context_type: "skill",
        uri: "viking://agent/skills/install-openviking-memory",
        level: 0,
        score: 0.69,
        category: "",
        match_reason: "...",
        relations: [],
        abstract: "Install and operate OpenViking memory integration...",
        overview: "..."
      }
    ]
  }
}
```



```text
No OpenViking resource or skill results found for "OpenViking install".
```



```ts
{
  action: "searched",
  query: "OpenViking install",
  uri: "viking://resources/openviking-readme",
  total: 0,
  memories: [],
  resources: [],
  skills: []
}
```

v1  `resources`  `skills` `resources`  `skills``details`  OpenViking  `memories/resources/skills/total`  v1  memory`memories` 

v1  URI

- 
-  LLM  URI  `/ov-read`  `ov_read`
-  `memory_search` 


`memory_recall`  resource/skill `memory_search` v1 

```ts
uris = ["viking://resources", "viking://agent/skills"]
```

 memory/resource/skill

```ts
targetTypes?: Array<"memory" | "resource" | "skill">;
```

 v1  memory `memory_recall` 


`memory_search` 

- `/ov-read <uri>`
- `/ov-tree <uri>`

v1  RFC  OpenViking CLI replica


### Unit tests

 `OpenVikingClient`

- `addResource`
  -  URL  POST `path`
  -  temp upload
  -  zip  temp upload
  - `wait=true`  `queue_status`
  - OpenViking error response 
- `addSkill`
  -  `SKILL.md`  temp upload
  - skill  zip  temp upload
  - raw `SKILL.md`  `data` 
  - MCP tool dict  `data` 

 `ov_import`

-  tool`ov_import`
-  command`/ov-import`
- `kind`  `resource`
- `kind=skill`  `addSkill`
- `--kind skill`
- quoted args
- `--flag`
- `--key value`
- `--key=value`
- `--to`  `--parent` 
- `kind=skill`  `to``parent``reason``instruction`

 `memory_search`

-  tool`memory_search`
-  command`/memory-search`
-  `uri`  `viking:
-  `--uri` 
- OpenViking error response 
-  usage error

### Manual smoke

```text
/ov-import ./README.md --to viking://resources/openviking-readme --wait
/memory-search "OpenViking install" --uri viking://resources/openviking-readme
/ov-import ./skills/install-openviking-memory --kind skill --wait
/memory-search "install OpenViking memory" --uri viking://agent/skills
```



```text
 ./README.md  OpenViking resource viking:
```

```text
 ./skills/install-openviking-memory  OpenViking skill 
```


1. `ov_import`  `wait=false`
   -  `wait=true` 
2. `kind=skill`  resource-only 
   -  `to/parent`  skill 
3.  skill
   -  `SKILL.md`  `SKILL.md`  `kind=skill`
   -  `--kind skill` resource
4. 
   - /zip 
5. `memory_search` v1  `viking:
   - memory  `memory_recall`
6.  v1  `/ov-read`  `/ov-tree`
   -  `memory_search` 
