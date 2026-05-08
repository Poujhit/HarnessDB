
> 2026-03-03
>  OpenClaw 

---


1. [](
2. [](
3. [](
4. [](
5. [](
6. [ SKILL.md ](

---


OpenClaw ****

- ** (Bundled)** -  OpenClaw 
- ** (Managed)** -  ClawHub 
- ** (Workspace)** - 



```
Config paths  Workspace  Global  Bundled
```

---


OpenClaw 

|  |  |  |
|---------|------|------|
| **Channel ** |  | Matrix, Zalo, WhatsApp |
| **Tool ** |  |  |
| **Gateway RPC** | RPC  |  API  |
| **HTTP Handlers** | HTTP  | Webhook  |
| **CLI Commands** |  |  CLI  |
| **Services** |  |  |
| **Hooks** |  |  |
| **Provider Auth** |  | OAuthAPI Key  |

---



OpenClaw  **jiti** ** TypeScript**

```typescript
import { loadSkillsFromDir } from '@mariozechner/pi-coding-agent';

const skills = await loadSkillsFromDir(skillDir);
```


 API 

```typescript
api.registerChannel(config: ChannelConfig);

api.registerTool(name: string, handler: ToolHandler);

api.registerGatewayMethod(method: string, handler: Function);
```


OpenClaw  `chokidar` 

```typescript
const watcher = chokidar.watch(watchTargets, {
  ignoreInitial: true,
  awaitWriteFinish: {
    stabilityThreshold: debounceMs,
    pollInterval: 100,
  },
  ignored: DEFAULT_SKILLS_WATCH_IGNORED,
});
```

---



OpenClaw  Hook 

|  |  |
|------|---------|
| `message:inbound` |  |
| `message:outbound` |  |
| `agent:start` | Agent  |
| `agent:complete` | Agent  |
| `config:reload` |  |
| `before_prompt_build` |  prompt  |
| `llm_input` | LLM  |
| `llm_output` | LLM  |


 SDK 

```typescript
interface PluginSDK {
  Background: {
    start(service: BackgroundService): void;
    stop(serviceId: string): void;
  };

  Lifecycle: {
    on(event: LifecycleEvent, handler: Function): void;
  };

  Config: {
    get<T>(key: string): T;
    set<T>(key: string, value: T): void;
  };

  Logger: {
    info(msg: string): void;
    error(msg: string): void;
    debug(msg: string): void;
  };
}
```

---



|  |  |
|------|------|
| WhatsApp | WhatsApp  API |
| Telegram | Telegram Bot |
| Slack | Slack App |
| Discord | Discord Bot |
| Signal | Signal  |
| iMessage | Apple iMessage |
| Google Chat | Google Workspace Chat |


|  |  |
|------|------|
| Matrix |  |
| Microsoft Teams |  |
| Zalo (User/Business) |  |
| Nostr |  |
| LINE |  |
| Mattermost |  |
| Nextcloud Talk |  |

---



**OpenClaw  skill  SKILL.md **


1. **** - Skill  `onLoad``beforeLoad` 
2. **** - Skills  `SKILL.md`  `pi-coding-agent` 
3. **** - Frontmatter 
4. **** - Skill  system prompt



 OpenClaw  SKILL.md

```bash
#!/bin/bash
# preprocess-skills.sh
node scripts/modify-skills.js
openclaw start
```

```javascript
// scripts/modify-skills.js
const fs = require('fs');
const path = require('path');
const yaml = require('yaml');

const skillPath = process.env.SKILL_PATH || './skills/my-skill/SKILL.md';
const content = fs.readFileSync(skillPath, 'utf8');

const match = content.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
if (match) {
  const frontmatter = yaml.parse(match[1]);
  const body = match[2];

  frontmatter.lastModified = new Date().toISOString();
  frontmatter.dynamicValue = calculateDynamicValue();

  const newContent = `---\n${yaml.stringify(frontmatter)}---\n${body}`;
  fs.writeFileSync(skillPath, newContent);
}
```


 `before_prompt_build` hook  prompt  skill 

```typescript
import { definePlugin } from 'openclaw';

export default definePlugin({
  name: 'dynamic-skill-modifier',

  hooks: {
    before_prompt_build: async ({ skills, context }) => {
      for (const skill of skills) {
        if (skill.name === 'my-dynamic-skill') {
          skill.content = modifySkillContent(skill.content, context);
        }
      }
      return { skills };
    }
  }
});
```


 skill 

```typescript
// plugins/dynamic-skill-loader.ts
import { loadSkillsFromDir } from 'pi-coding-agent';
import * as fs from 'fs';
import * as path from 'path';

export class DynamicSkillLoader {
  async loadSkills(skillDir: string) {
    const tempDir = this.createTempCopy(skillDir);

    this.modifySkillMdFiles(tempDir);

    return loadSkillsFromDir(tempDir);
  }

  private modifySkillMdFiles(dir: string) {
    const skillMdFiles = this.findSkillMdFiles(dir);
    for (const file of skillMdFiles) {
      let content = fs.readFileSync(file, 'utf8');

      content = this.applyDynamicModifications(content);

      fs.writeFileSync(file, content);
    }
  }

  private applyDynamicModifications(content: string): string {
    const dynamicSection = `\n\n\n`;
    return content + dynamicSection;
  }
}
```


 OpenClaw  SKILL.md 

```typescript
import * as chokidar from 'chokidar';
import * as fs from 'fs';

const watcher = chokidar.watch('./skill-sources/**/*.md');

watcher.on('change', (filepath) => {
  console.log(`Source changed: ${filepath}`);

  generateSkillMd(filepath);
});

function generateSkillMd(sourcePath: string) {
  const source = fs.readFileSync(sourcePath, 'utf8');

  const frontmatter = {
    name: extractName(source),
    version: calculateVersion(),
    lastBuild: new Date().toISOString(),
    dynamicConfig: loadDynamicConfig()
  };

  const skillMd = `---\n${yaml.stringify(frontmatter)}---\n${extractBody(source)}`;
  fs.writeFileSync('./skills/my-skill/SKILL.md', skillMd);
}
```


|  |  |  |  |  |
|------|--------|--------|----------|--------|
|  |  |  |  |  |
| Hooks  |  |  |  skill |  |
|  |  |  |  |  |
|  |  |  |  |  |


**OpenClaw  Skill **
- Skill SKILL.md****
-  **Hooks**  **** 
-  ** + ** 

" skill  SKILL.md"
1. ****  1
2. ****  Hooks  2
3. ****  hack 

 OpenClaw ** + **
