<img src="assets/nanjing.svg" width="100%" alt="Rain over Nanjing. On the desk: rosie on vinyl, a Ferrari and a United scarf.">

# Cunyuan Dang · 党存远

**AI Agents** · **Agent Systems** · **Agent Experience Learning**

<img src="assets/intro.svg" width="100%" alt="I’m a master’s student at Southeast University in Nanjing. I study how AI agents learn from experience and what they can reuse when tasks change.">

[Email](mailto:klaus.dangcun@gmail.com) · [Query-Driven Multimodal GraphRAG](https://aclanthology.org/2025.findings-acl.1100/) · Findings of ACL 2025

## Selected projects

### [IVMS](https://github.com/DStevenFelix/IVMS) · Intermediate View Management System

How many photos show a red car? Which makes appear most often in those photos?

Both queries need the same visual filter. IVMS saves the matching rows as a view and records the filter in DuckDB. The second query can group those rows by make without running the vision model again. When the source data changes, IVMS tracks which views need to be refreshed.

<img src="assets/reuse.svg" width="100%" alt="Example: both queries need the same red-car filter. Save the filtered rows once, then reuse them for a different aggregation.">

[Query planner](https://github.com/DStevenFelix/IVMS/blob/main/src/ivms/planner/logic.py) · [Execution](https://github.com/DStevenFelix/IVMS/blob/main/src/ivms/engine_bridge.py) · [View maintenance](https://github.com/DStevenFelix/IVMS/blob/main/src/ivms/manager/maintenance.py)

### [Fire Localization Demo](https://github.com/DStevenFelix/fire-localization-demo) · From eyewitness reports to dispatch

A witness might say “I see smoke east of the warehouse” without knowing which tank is on fire. The simulator combines landmarks and directions from multiple reports to rank eight storage tanks. As crews respond, the dispatch map and the 3D scene show the same vehicle positions.

<img src="assets/fire.svg" width="100%" alt="Illustrative example. Two reports narrow the search to one of eight tanks. A fire engine follows the highlighted route to the leading candidate.">

[Localization](https://github.com/DStevenFelix/fire-localization-demo/blob/main/socialnet/app/localization.py) · [FastAPI bridge](https://github.com/DStevenFelix/fire-localization-demo/blob/main/frontend/bridge/server.py)

## Skills & tools

<p><img src="assets/skills/Python-Dark.svg" width="44" height="44" title="Python" alt="Python"> &nbsp; <img src="assets/skills/CPP.svg" width="44" height="44" title="C++" alt="C++"> &nbsp; <img src="assets/skills/Java-Dark.svg" width="44" height="44" title="Java" alt="Java"> &nbsp; <img src="assets/skills/TypeScript.svg" width="44" height="44" title="TypeScript" alt="TypeScript"> &nbsp; <img src="assets/skills/FastAPI.svg" width="44" height="44" title="FastAPI" alt="FastAPI"> &nbsp; <img src="assets/skills/ThreeJS-Dark.svg" width="44" height="44" title="Three.js" alt="Three.js"> &nbsp; <img src="assets/skills/Git.svg" width="44" height="44" title="Git" alt="Git"> &nbsp; <img src="assets/skills/Github-Dark.svg" width="44" height="44" title="GitHub" alt="GitHub"> &nbsp; <img src="assets/skills/Linux-Dark.svg" width="44" height="44" title="Linux" alt="Linux"> &nbsp; <img src="assets/skills/Docker.svg" width="44" height="44" title="Docker" alt="Docker"></p>

**IVMS**　Python · SQL · DuckDB · ThalamusDB  
**Fire simulation**　FastAPI · TypeScript · Three.js

## Away from the desk

<img align="right" src="assets/rosie.svg" width="175" alt="ROSÉ · rosie">

I play football and basketball, support Manchester United and cheer for Ferrari in F1. The record by the window is *rosie* by ROSÉ, my favorite artist.
