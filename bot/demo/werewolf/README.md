

- OpenViking + bot 
- Web UI `1995`
- 



- `python` 3.10+
- `openviking-server`


- `~/.openviking/ov.conf`




```bash
python start_werewolf_demo.py --config ~/.openviking/ov.conf
```


-  channel`god``player_1`...`player_6`
-  SOUL 
-  OpenViking 
-  bot  UI 


- UI `1995`
- OpenViking host`127.0.0.1`
- OpenViking port`1933`
- Vikingbot URL`http://localhost:18790`
- game mode`all_agents`



```bash
python start_werewolf_demo.py \
  --config ~/.openviking/ov.conf \
  --ui-port 1995 \
  --game-mode all_agents \
  --smart-buttons
```


- `--game-mode` `all_agents` / `human_player`
- `--smart-buttons`/





```bash
openviking-server \
  --config ~/.openviking/ov.conf \
  --host 127.0.0.1 \
  --port 1933 \
  --with-bot \
  --bot-port 18790
```


```bash
python werewolf_server.py \
  --config ~/.openviking/ov.conf \
  --port 1995 \
  --game-mode all_agents
```




- `http://localhost:1995/`
- `http://localhost:1995/test`
- `http://localhost:1995/debug`



- ****
- **** OpenViking memory 
- ****
- ****


 API 

- ****
  - `POST /api/start`
  - 

- ****
  - `POST /api/continue`
  -  god 

- **N**
  - `POST /api/auto-run`
  - /
  -  `3`  3 

- ****
  - `POST /api/stop`
  - 

- ** / **
  - `POST /api/restart`
  -  session 


 `start/restart`  `game_mode`
- `all_agents` AI 
- `human_player`human


 `human_player` 

- ** god**
  - `POST /api/human/send``target=god`
- ****
  - `POST /api/human/send``target=all`
- ** GAME.md**
  - `GET /api/human/game-md`

 `waiting_for_human`


 `--smart-buttons`  `GET /api/status` 
- /
- 


- **/**
  - `/api/status`
  -  `vikingbot_url`  `/bot/v1/health`

- ****
  -  `human_player`

- ****
  - 
