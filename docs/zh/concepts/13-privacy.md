
 OpenViking  Skill 


 `api_key``token``base_url` `SKILL.md` 



- 
- 
- 

---


`category + target_key`

- `category` Skill  `skill`
- `target_key` skill 



```
viking://user/{user_space}/privacy/{category}/{target_key}/
 .meta.json
 current.json
 history/
     version_1.json
     version_2.json
     ...
```

`current.json`  `history/version_x.json` `values` 

---



-  upsert  `values` 
-  `values` 
- 
-  key key


-  `current.json`
-  `.meta.json`  `active_version`

---


 `add_skill`  Skill 

```
add_skill
  -> SkillProcessor._sanitize_skill_privacy
    -> extract_skill_privacy_values (LLM  values)
    -> placeholderize_skill_content_with_blocks ()
    -> privacy.upsert(category="skill", target_key=skill_name, values=...)
  ->  SKILL.md
```


1. **** JSON `values`   
2. ****
   - <code>&#123;&#123;ov_privacy:skill:&#123;skill_name&#125;:&#123;field_name&#125;&#125;&#125;</code>
3. ****
   - `original_content_blocks`
   - `replacement_content_blocks`
4. ****`SKILL.md` 

---


 `SKILL.md` `FSService.read` 

```
fs.read(uri)
  -> get_skill_name_from_uri(uri)
  -> privacy.get_current(category="skill", target_key=skill_name)
  -> restore_skill_content(content, skill_name, current.values)
```


 Skill`/skills/{name}/SKILL.md`

- `viking://agent/skills/{name}/SKILL.md`
- `viking://agent/{agent_id}/skills/{name}/SKILL.md`


`restore_skill_content` 

1. **content  privacy value **  
   -> 

2. **content  privacy value **  
   ->  `unresolved_entries`

3. **privacy  key  content **  
   -> `Configured but not referenced in content`

4.  `unresolved_entries` 
   - `[OpenViking Privacy Notice]`
   - `Related configured privacy values: ...`
   - `Not replaced (missing config): ...`
   - `Configured but not referenced in content: ...`

>  skill  `current`  restore notice

---


-  Privacy API/CLI 
-  `read` 
- 



```bash
openviking privacy categories
openviking privacy list skill
openviking privacy skill <target_key>
openviking privacy upsert skill <target_key> --values-json '{"api_key":"..."}'
openviking privacy activate skill <target_key> <version>
openviking read viking://agent/default/skills/<target_key>/SKILL.md
```

---


- 
- 
- `read` 
- 

---


- [](../api/04-skills.md) - Skill  API
- [ API](../api/10-privacy.md) - 
- [](./06-extraction.md) - 
- [](./01-architecture.md) - 
