<img src="assets/nanjing.svg" width="100%" alt="Rain over Nanjing. On the desk: rosie on vinyl, a Ferrari and a United scarf.">

## Cunyuan Dang · 党存远

<img src="assets/intro.svg" width="100%" alt="I’m a master’s student at Southeast University in Nanjing. I study how AI agents learn from experience and what they can reuse when tasks change.">

**AI Agents** · **Agent Systems** · **Experience Learning**

[Email](mailto:klaus.dangcun@gmail.com) · [Multimodal GraphRAG — Findings of ACL 2025](https://aclanthology.org/2025.findings-acl.1100/)

## Projects

### [IVMS](https://github.com/DStevenFelix/IVMS) · Reusing intermediate views across semantic queries

Suppose I ask how many photos show a red car, then ask for a breakdown by make. Why run the same visual check twice?

IVMS splits a query into steps and looks up each step’s logical expression in a DuckDB catalog. A matching view lets the engine reuse a stored result. The system tracks dependencies so it can invalidate affected views when source data changes.

<img src="assets/reuse.svg" width="100%" alt="Example: both queries need the same red-car filter. Save the filtered rows once, then reuse them for a different aggregation.">

[Query planner](https://github.com/DStevenFelix/IVMS/blob/main/src/ivms/planner/logic.py) · [Execution](https://github.com/DStevenFelix/IVMS/blob/main/src/ivms/engine_bridge.py) · [View maintenance](https://github.com/DStevenFelix/IVMS/blob/main/src/ivms/manager/maintenance.py) · [Project notes](https://dstevenfelix.github.io/projects/ivms/)

### [Fire Localization Demo](https://github.com/DStevenFelix/fire-localization-demo) · From a witness report to a fire scene

A witness can describe where they saw smoke without knowing the tank number. Our simulator uses landmarks and spatial clues from posts to rank eight possible tanks. The 2D dispatch map and the 3D fire scene share coordinates and vehicle state as the response unfolds.

[Localization](https://github.com/DStevenFelix/fire-localization-demo/blob/main/socialnet/app/localization.py) · [FastAPI bridge](https://github.com/DStevenFelix/fire-localization-demo/blob/main/frontend/bridge/server.py) · [End-to-end tests](https://github.com/DStevenFelix/fire-localization-demo/tree/main/frontend/web/e2e)

## Skills & tools

<p><img src="assets/skills/Python-Dark.svg" width="44" height="44" title="Python" alt="Python"> &nbsp; <img src="assets/skills/CPP.svg" width="44" height="44" title="C++" alt="C++"> &nbsp; <img src="assets/skills/Java-Dark.svg" width="44" height="44" title="Java" alt="Java"> &nbsp; <img src="assets/skills/TypeScript.svg" width="44" height="44" title="TypeScript" alt="TypeScript"> &nbsp; <img src="assets/skills/FastAPI.svg" width="44" height="44" title="FastAPI" alt="FastAPI"> &nbsp; <img src="assets/skills/ThreeJS-Dark.svg" width="44" height="44" title="Three.js" alt="Three.js"> &nbsp; <img src="assets/skills/Git.svg" width="44" height="44" title="Git" alt="Git"> &nbsp; <img src="assets/skills/Github-Dark.svg" width="44" height="44" title="GitHub" alt="GitHub"> &nbsp; <img src="assets/skills/Linux-Dark.svg" width="44" height="44" title="Linux" alt="Linux"> &nbsp; <img src="assets/skills/Docker.svg" width="44" height="44" title="Docker" alt="Docker"></p>

**IVMS**　Python · SQL · DuckDB · ThalamusDB  
**Fire simulation**　FastAPI · TypeScript · Three.js

## Away from the desk

<img align="right" src="assets/rosie.svg" width="175" alt="ROSÉ · rosie">

I play football and basketball. I root for Manchester United and Ferrari. The record in the banner is *rosie* — ROSÉ is my favorite artist.
