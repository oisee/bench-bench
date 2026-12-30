# Bench Bench
English · [Русский](README.ru.md) · [Українська](README.uk.md) · [Deutsch](README.de.md)

A small, reproducible benchmark of **coding agents** (model + harness + effort) on tasks cut from
**real merged pull requests**. Each agent gets the repository at the PR's parent commit and a written
brief, works alone in a sandbox under a time limit, and is graded by the PR's own tests, which it never sees.

**Report:** [`reports/summary.html`](reports/summary.html) (download and open in a browser) ·
[live version](https://claude.ai/artifact/55YCFRr4r2C6hSLUE2sRXu) ([на русском](https://claude.ai/artifact/RJ9CyqqUJtiEj8Jy9zkmPm)) ·
**Method:** [METHODOLOGY.md](METHODOLOGY.md) · **Data:** [data/](data/README.md)

## TL;DR

- **Best result: 6 of 6.** Opus and GLM-5.3, both in Claude Code, solved every task. The tasks are named L1a to L3b, from easiest to hardest.
- **Best value in the cloud: 5 of 6.** Sol 6.1 took 30 minutes and about $2.30. Luna at its *xhigh* effort setting took 41 minutes and about $0.42.
- **A home PC gets close: 5 of 6.** Swift 1.5, Qwen4-35B-A3B and Swift-Qwen4-35B-A3B each did it on two 16 GB gaming GPUs,
  with time limits three to four times longer than in the cloud runs. In an earlier series Qwen4 solved 4.
- **Fastest at home: Muse Glimmer 1.5 30B**, with 4 of 6 solved.
- **The hardest task is L3b.** Opus, GLM-5.3 in Claude Code and one local model solved it in the runs shown here.
- **Read small gaps with care.** Almost every result is a single run, so one task more or less can be luck.

### Who solved what

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/solved-dark.svg">
  <img alt="Grid: which of the six tasks each cloud and local agent solved" src="docs/img/solved-light.svg" width="860">
</picture>

The grid has the agents of the [full table](#results-baseline-round-1-plus-local-models-from-round-4) that tried at least four tasks,
plus the two newest local models, which have three or four tasks so far. *Strata*, *llama.cpp* and *vLLM* are the programs that ran the model.
A stopped run is not counted as solved or failed. DSLab K224 also started L3b; that run was stopped and has no graded result, so it shows as not run.

### How long it took

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/time-dark.svg">
  <img alt="Bars: total time for the four tasks L1a, L1b, L2a and L3a" src="docs/img/time-light.svg" width="860">
</picture>

Real clock time. Cloud runs and the 96 GB GPU runs had limits of 30 to 60 minutes per task; some GLM-5.3 and Opus runs and one run of the
96 GB model were graded at that limit.

### What it costs

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/cost-dark.svg">
  <img alt="Bars: list-price API cost of all six tasks" src="docs/img/cost-light.svg" width="860">
</picture>

### Local models: speed is not everything

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/speed-dark.svg">
  <img alt="Three small bar charts: tokens per second, tokens written and model time for four local models" src="docs/img/speed-light.svg" width="860">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/smoke4-dark.svg">
  <img alt="Bars: total time on the four SMOKE-4 ABAP tasks for local models on two kinds of home GPU, with engine and tasks solved" src="docs/img/smoke4-light.svg" width="860">
</picture>

A *drafter* is a small helper model that guesses the next few tokens; the number is how many it guesses at once.
On the MI50, guessing 7 instead of 15 made Glimmer write 46% faster over these tasks.

The charts are drawn from [data/](data/README.md) by `bin/readme-charts.py`. More findings: [Findings in detail](#findings-in-detail).

## News

- **2026-12-29: the hardest task, L3b, stays unsolved on the MI50.** Qwen4-35B-A3B and Agent-Venus at effort xhigh and Cascade 3 with
  thinking on all failed it, one run each. Details: [L3b on the MI50](#l3b-on-the-mi50).
- **2026-12-29: correction.** We wrote that Claude Code's `Agent` and `Workflow` tools were both blocked in our "subagents off" runs.
  `Workflow` was still offered in most of them. No model called it: see [the correction](#correction-workflow-was-still-offered).
- **2026-12-29: two new models, neither better than what we had.** On one AMD MI50 32 GB with llama.cpp,
  [Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B) and
  [Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B) each solved 5 of 7 tasks
  (SMOKE-4 plus L1a, L1b and L2a), one run per task. Details: [December: Agent-Venus and Cascade 3](#december-agent-venus-and-cascade-3-on-the-mi50).
- **2026-12-29: the results table and the charts now name the engine** of every local model.
- **2026-12-24: three more local models solve 5 of 6 PR tasks** on the home PC (i7, 2× 16 GB GPUs, limits ×5, Claude Code 2.1.288 at
  effort high, 262K context, subagents off, one run per task). [Swift 1.5](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF),
  [Qwen4-35B-A3B](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) and [Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF)
  each solved L1a, L1b, L2a, L2b and L3a and failed L3b. All three also solved SMOKE-4 4/4.
  Details: [December: Swift 1.5, Qwen4 and Swift-Qwen4](#december-swift-15-qwen4-and-swift-qwen4-on-the-home-pc).
- **2026-12-24: two cache leaks found in our sandbox.** An agent could see the host's Go caches, and one run copied an answer from there.
  That run is not counted. See [Leaks through the Go caches](#leaks-through-the-go-caches).
- **2026-12-23: two more local models on the home PC (PR-6).** i7 with 2× 16 GB GPUs, limits ×5, Claude Code 2.1.288 at
  effort high, 262K context, one run per task. **Mistral 5 Nano** (NemoChonk-Nano-95B-A7B, Strata engine, Compact pack,
  subagents on) solved L1a, L1b, L2a and L3a and failed L3b. Its L2b run was stopped at the run driver's 150-minute time box and
  graded as failed.
  With the larger Ultra pack on the three hardest tasks, it solved L2b, failed L3a at its time box, and its L3b was cut
  short at 33 minutes. **Muse Glimmer 1.5 30B** (INT4 Q4_K + DFlash-2 drafter, llama.cpp, subagents off) solved
  L1a, L1b, L2a and L3a in 4.5–33 minutes each and failed L2b and L3b.
  Details: [December: Mistral 5 Nano and Muse Glimmer 1.5](#december-mistral-5-nano-and-muse-glimmer-15-on-the-home-pc).
- **2026-12-23: native ABAP SMOKE-4 with local models** (the 4 ember-tier tasks, one run per task, Claude Code, egress allowlist,
  limits ×5). Muse Glimmer 1.5 solved 4/4 on i7 and 4/4 on a second home PC with an AMD Instinct MI50 32 GB (llama.cpp, subagents off).
  Qwen4-35B-A3B UD-Q4_K_XL (Strata, i7) solved 4/4 (a December 9 run with subagents on; the charts use the December 24 run). Mistral 5 Nano Compact (Strata) solved 4/4 on the MI50 and 3/4 on i7;
  on i7, abapgit-l0-block-015 was stopped by the operator after 60 identical tool calls in a row and graded as failed.
  Its 2-bit UD-IQ2_XXS GGUF (llama.cpp, MI50) solved 3/4. Qwen3.6-35B-A3B Q4_K_M (llama.cpp, i7, effort xhigh) solved 3/4.
  Effort was high unless noted; subagents were on unless noted. With one run per task, these are not pass rates.
  Not yet in the report page.
- **2026-10-26: one command.** `docker/Dockerfile` + `bin/abap-bench` run the native ABAP tasks against your own endpoint:
  `--agent claude|codex|pi --model <m> --api-base <url> --api-key-env <VAR> --tier ember|smoke|medium|full [--no-internet] [--port 8080]`.
  The image pins Claude Code, Codex and Pi. `--port` serves a live progress page (`bin/live-page.py`: per task status, time,
  requests, the tail of the agent's live log). `--dry-run` prints the plan. Details: [One-command native ABAP runs](#one-command-native-abap-runs).
- **2026-10-26: keys stay outside the sandbox** for custom endpoints, z.ai, Alibaba, the Anthropic API key and Azure: the agent gets a
  dummy key, a proxy on the host swaps in the real one and redacts it in the recorded traffic. Logins (Claude OAuth, ChatGPT for Codex)
  still enter the sandbox; see [API keys and network isolation](#api-keys-and-network-isolation).
  `--no-internet` leaves the agent only the model endpoint; otherwise ABAP runs may also reach three documentation hosts.
- **2026-10-26: native ABAP results.** MEDIUM (69 tasks, package v2.2.1): Sol 6.1 67, GLM-5.3 in Claude Code 65, Luna xhigh 60,
  Qwen3.8-Flash-Next (full model, cloud GPU) 58, GLM-5.3 in Codex 58, Luna high 57, Luna medium 51.
  SMOKE (12, package v2.3): Qwen3.8-Flash-Next 11/12 both full in the cloud and as the local 192-expert cut K192p on a home GPU.
  Not yet in the report page.
- **2026-10-25: native ABAP tasks** (infill and method tasks from abapGit, open-abap and others, hidden tests, graded offline) join the
  PR tasks as a separate protocol; see [Native ABAP tasks](#native-abap-tasks).

## Tasks and tools

**Choose a task set; compare results within that set.** The harnesses are Claude Code, Codex and Pi.
No SAP system is needed. To run your own model, start with the Docker image and `bin/abap-bench` in
[One-command native ABAP runs](#one-command-native-abap-runs); add `--port` for a live progress page.
The native ABAP tasks need a package that is not in this repository: it holds the tasks, the hidden tests and the correct answers, and
publishing it would let models look the answers up. To get it, write to the author, [@oisee](https://github.com/oisee), in
[Issues](https://github.com/oisee/bench-bench/issues). The six PR-6 tasks do not need it: see [Quick start](#quick-start-run-your-own-model).

- **PR-6:** six tasks from real merged pull requests, at levels L1–L3. The agent gets the repository at
  the PR's parent commit and a brief, then implements the change within a time limit. The PR's own
  hidden tests grade the result. The briefs are in `tasks/`: `L1a-osg678`, `L1b-osg680`, `L2a-osg693`,
  `L2b-abapiti87`, `L3a-minz39`, `L3b-abapiti95`; see [The tasks](#the-tasks).
- **Native ABAP:** 337 tasks from abapGit, open-abap-core, open-abap-apc, open-steamgate (osg), osg-demo,
  pia, zllm, zork-abap, zvdb and zmjs. The source groups are old public code (190), fresh code (109), and
  the benchmark author's own public repositories (38). **L0 infill** restores a missing line, block or body
  inside a method; **L1** completes a whole method. Hidden tests grade only the target method body,
  spliced into the original sources. A wrong-answer gate checks that the grader rejects incorrect answers.
  Tiers: **ember / SMOKE-4 (4)**, **SMOKE (12)**, **MEDIUM (69 in v2.2–v2.3; 54 from v2.4)**,
  **FULL (337)**. Tasks are versioned (`id@n`); each run records its environment version (v2.3 = env 3).
  See [Native ABAP tasks](#native-abap-tasks) and the [adapter](bin/abap-tasks.sh).
- **Extra ABAP sets, in separate tables:** agentic has 10 tasks from real merged changes, levels L1–L3,
  with 30–60 minute limits; synthetic has 15 tasks with injected bugs or removed features. Grading uses
  the change's tests, tests derived from the reference solution, and 200 seeded differential scenarios per task.

**The agent has a local ABAP tool.** `osg-abap` is on PATH inside the sandbox:

| Command | What the agent can check |
|---|---|
| `osg-abap lint` | Fast source diagnostics |
| `osg-abap check` | Syntax and activation |
| `osg-abap test` | Workspace unit tests, including tests the agent writes in `<class>.clas.testclasses.abap` |

Hidden tests remain invisible. Workspace `AGENTS.md` / `CLAUDE.md` explain the commands and, from v2.3,
encourage agents to write their own tests. The bundled tool works offline; the source repository's build
scripts are not needed.

**Network and credentials.** For ABAP, harness web tools are off. Egress permits only the model endpoint
and `help.sap.com`, `rules.abaplint.org`, `abaplint.app`; `--no-internet` permits only the endpoint.
Custom endpoint, z.ai, Alibaba, Anthropic API and Azure keys stay outside the sandbox; Claude OAuth and
ChatGPT logins still enter it. See [API keys and network isolation](#api-keys-and-network-isolation).

## Findings in detail

- **66 baseline runs + 3 pilot runs**, 6 tasks, 15 model + harness combinations, 8 models, 3 harnesses
  (Claude Code, Codex, Pi). One run per cell, so treat one-task differences as noise.
- **Opus in Claude Code solved 6/6.** Sol 6.1 in Codex solved 5/6 in a quarter of the time, failing only the hardest task (L3b).
  Luna xhigh in Codex also solved 5/6, failing the same task, for about $0.42 in total at list price versus about $2.30 for Sol.
- **The harness matters as much as the model.** The same GLM-5.3 solved 6/6 in Claude Code (3 only at the time limit), 5/6 in Pi and 4/6 in Codex.
- **Cheap per token is not cheap per task.** GLM-5.3 in Claude Code burned 112M input tokens on the six tasks, about $32 at list price; Opus used 39M, about $18. Sol solved 5 tasks for about $2.30, and Luna in Codex costs cents per task.
- **Hidden tests are not the whole truth.** A blind critic (Sol) found real bugs in three patches that pass the
  tests (two by Opus, one by Luna xhigh); each was confirmed by running the critic's repro against the upstream solution.
- **Round 3 (effort vs executable checks, one run each):** Sol 6.1 at high effort solved L3b, which it failed at medium.
  Luna high solved L2b when half of the held-out cases were in the repo as runnable examples; Luna medium gave up even with them.
- **Round 4, the first local model:** Qwen3.8-Flash-Next, 4-bit, on a single 96 GB GPU in a home machine, solved
  5 of 6 tasks in Claude Code (L3a at the time limit), as many as Sol 6.1 and Luna xhigh. Like them it failed L3b,
  also on a second attempt with Sol as critic. One run per task.
- **Reproduced on a simpler, slower home setup:** the same model as a 4-bit GGUF in llama.cpp on a PC with one
  consumer CPU and two 16 GB gaming GPUs (about 16 tokens/s, a tenth of the speed, so limits ×10) solved L1a in
  26 minutes; its L1b session was rated on track by two blind judges when it was stopped at 47 minutes.
- **A pruned build on the same home PC solved all four L1–L2 tasks:** ISTA-DASLab's 3.5-bit
  GSQ-RCO-Coder build of Qwen3.8-Flash-Next (256 of 512 experts), cut further to 224 experts on our own
  routing statistics, fits in 32 GB of VRAM and runs at 20–35 tokens/s. With limits ×5 it solved L1a, L2a, L1b
  and L2b (8, 38, 88 and 99 minutes). L3b was stopped after 94 minutes to free the machine; the session is kept.
- **Smaller builds and small models on the same home PC (October 24–25):** K192p-implant16, a 192-expert cut of
  DSLab's build with 16 experts per layer implanted from our session statistics, solved L1a, L2a, L1b and L3b (L2b was
  stopped by the operator after a reasoning loop). Four small models that fit entirely in VRAM (Ornith-1.5-35B-A3B,
  Flint, Nemotron 3.5 Lightning, Muse Glimmer 30B) each solved L1a in 11–13 minutes. On L2a the fix was in place
  after about 11 minutes in all three runs where we measured it; the rest of each session (12–38 min) went into
  the agent's own tests and checks.
- **Two newer models on the same home PC (December 22–23), one run per task:** Mistral 5 Nano (NemoChonk-Nano-95B-A7B, Strata)
  solved L1a, L1b, L2a and L3a with subagents on (L3b failed, L2b stopped at the driver's time box); Muse Glimmer 1.5
  30B (llama.cpp) solved the same four with subagents off and failed L2b and L3b.
  On a server with one slot, Claude Code's background subagents made the main thread and the subagent evict each other's
  prompt cache; in Mistral's failed L2b run, 62% of the wall time went into re-reading prompts.
- **Three local models at 5 of 6 (December 23–24), one run per task:** Swift 1.5, Qwen4-35B-A3B and Swift-Qwen4-35B-A3B on the same
  home PC, with subagents off. All three solved L2b, which Muse Glimmer 1.5 failed under the same harness settings, and all three failed L3b.
  Qwen4 generates about 104 tokens/s against Glimmer's 47, but wrote five times as many tokens on the eight tasks both solved, so
  Glimmer finished them in less than half the time. The Swift fine-tune of Qwen4 wrote 38% fewer tokens than Qwen4 itself.
- **A two-critic build loop did not help** in a 3-run pilot. It did not solve more tasks, and runs took 2–10× longer.

## Results (baseline, round 1, plus local models from round 4)

| Model | Harness | Solved | at limit | Tasks (**solved**, ~~failed~~) | Total time | Input tok | Output tok | API cost |
|---|---|---|---|---|---|---|---|---|
| Opus | Claude Code | 6/6 | 1 | **L1a** **L1b** **L2a** **L2b** **L3a** **L3b** | 117 min | 39.3M | 233k | $18.24 |
| GLM-5.3 | Claude Code | 6/6 | 3 | **L1a** **L1b** **L2a** **L2b** **L3a** **L3b** | 221 min | 112.3M | 428k | $32.21 |
| Sol 6.1 (medium) | Codex | 5/6 | 0 | **L1a** **L1b** **L2a** **L2b** **L3a** ~~L3b~~ | 30 min | 8.3M | 61k | $2.32 |
| Luna (xhigh) | Codex | 5/6 | 0 | **L1a** **L1b** **L2a** **L2b** **L3a** ~~L3b~~ | 41 min | 25.8M | 176k | $0.42 |
| GLM-5.3 | Pi | 5/6 | 3 | **L1a** **L1b** **L2a** **L2b** **L3a** ~~L3b~~ | 234 min | 76.6M | 340k | $22.35 |
| GLM-5.3 | Codex | 4/6 | 0 | **L1a** **L1b** **L2a** ~~L2b~~ **L3a** ~~L3b~~ | 72 min | 36.7M | 157k | $10.93 |
| Luna (medium) | Codex | 3/4 | 0 | **L1a** **L1b** **L2a** ~~L2b~~ | 6 min | 2.0M | 17k | $0.04 |
| Luna (high) | Codex | 3/4 | 0 | **L1a** **L1b** **L2a** ~~L2b~~ | 17 min | 10.0M | 65k | $0.16 |
| Qwen 3.7 Plus | Pi | 3/4 | 0 | **L1a** **L1b** **L2a** ~~L2b~~ | 109 min | 10.4M | 95k | $0.87 |
| GLM-5 | Pi | 2/4 | 1 | **L1a** ~~L1b~~ **L2a** ~~L2b~~ | 131 min | 12.8M | 77k | $3.46 |
| Qwen 3.7 Plus | Codex | 1/2 | 0 | **L2a** ~~L2b~~ | 22 min | 3.9M | 52k | $0.34 |
| MiniMax M2.5 | Codex | 1/2 | 0 | **L2a** ~~L2b~~ | 44 min | 15.0M | 102k | $0.86 |
| Kimi K2.5 | Codex | 1/2 | 0 | **L2a** ~~L2b~~ | 66 min | 29.2M | 129k | $3.64 |
| Kimi K2.5 | Pi | 1/4 | 0 | **L1a** ~~L1b~~ ~~L2a~~ ~~L2b~~ | 116 min | 9.6M | 74k | $1.47 |
| MiniMax M2.5 | Pi | 0/4 | 0 | ~~L1a~~ ~~L1b~~ ~~L2a~~ ~~L2b~~ | 118 min | 13.1M | 79k | $0.74 |
| *Local, round 4:* | | | | | | | | |
| Qwen3.8-Flash-Next NVFP4, vLLM, one 96 GB GPU | Claude Code | 5/6 | 1 | **L1a** **L1b** **L2a** **L2b** **L3a** ~~L3b~~ | 153 min | 68.3M | 540k | $0 local (hosted ≈ $11.19) |
| Qwen3.8-Flash-Next DSLab K224 (pruned to 224/512 experts), llama.cpp, i7 + 2× 16 GB GPUs, limits ×5 | Claude Code | 4/4 | 0 | **L1a** **L1b** **L2a** **L2b** (L3b stopped at 94 min) | 233 min | 33.8M | 268k | $0 local (hosted ≈ $5.53) |
| Qwen3.8-Flash-Next IQ4_XS, llama.cpp, i7 + 2× 16 GB GPUs, limits ×10 | Claude Code | 1/1 | 0 | **L1a** (L1b stopped, on track) | 26 min | 0.7M | 17k | $0 local (hosted ≈ $0.11) |
| *Local, October 24–25, home PC (i7, 2× 16 GB GPUs), all on llama.cpp, limits ×5:* | | | | | | | | |
| Qwen3.8-Flash-Next K192p-implant16 | Claude Code | 4/4 | 0 | **L1a** **L1b**¹ **L2a** **L3b** (L2b stopped by the operator at 49.5 min; L1a and L2a solved twice) | 221 min | 42.8M | 339k | $0 local (hosted ≈ $7.01) |
| Qwen3.8-27B (dense) Q4 + MTP | Claude Code | 3/3 | 0 | **L1a** **L2a** **L3a** | 226 min | 31.5M | 226k | $0 local |
| Qwen3.8-Flash-Next K224-implant16 | Claude Code | 2/2 | 0 | **L1a** **L2a** | 31 min | 4.4M | 36k | $0 local (hosted ≈ $0.73) |
| Qwen3.8-Flash-Next DSLab 192p | Claude Code | 2/2 | 0 | **L1a** **L2a** | 38 min | 12.0M | 53k | $0 local (hosted ≈ $1.94) |
| Qwen3.8-Flash-Next DSLab 192, Q4 MTP head | Claude Code | 2/2 | 0 | **L2a** **L3a**² | 133 min | 33.2M | 140k | $0 local (hosted ≈ $5.38) |
| Qwen3.8-Flash-Next 2-bit, 192 experts | Claude Code | 2/2 | 0 | **L1a** **L2a** | 38 min | 13.7M | 65k | $0 local (hosted ≈ $2.22) |
| Qwen3.8-Flash-Next 2-bit, 280 experts | Claude Code | 2/2 | 0 | **L1a** **L2a** | 84 min | 12.8M | 133k | $0 local (hosted ≈ $2.11) |
| Qwen3.8-Flash-Next DSLab 192, MTP + n-gram | Claude Code | 1/1 | 0 | **L1a** | 16 min | 0.9M | 43k | $0 local (hosted ≈ $0.17) |
| Qwen3.8-Flash-Next DSLab 192, V cache q5_1 | Claude Code | 1/1 | 0 | **L1a** | 8 min | 1.1M | 15k | $0 local (hosted ≈ $0.18) |
| Flint Q4_K_M | Claude Code | 1/1 | 0 | **L1a** | 11 min | 1.6M | 28k | $0 local |
| Muse Glimmer 30B Q4_K_XL + DFlash | Claude Code | 1/1 | 0 | **L1a** | 11 min | 2.0M | 18k | $0 local |
| Nemotron 3.5 Lightning 30B-A3B UD-Q4_K_XL | Claude Code | 1/1 | 0 | **L1a** | 12 min | 5.6M | 52k | $0 local |
| Ornith-1.5-35B-A3B Q4_K_M | Claude Code | 1/1 | 0 | **L1a** | 13 min | 1.7M | 46k | $0 local |
| *Local, December 22–24, home PC (i7, 2× 16 GB GPUs), limits ×5, effort high, 262K context, one run per task:* | | | | | | | | |
| Mistral 5 Nano (NemoChonk-Nano-95B-A7B) Compact pack, Strata, subagents on | Claude Code | 4/5 | 0 | **L1a** **L1b** **L2a** **L3a** ~~L3b~~ (L2b stopped at the driver's time box at 150 min³) | 374 min | 85.9M | 366k | $0 local |
| Mistral 5 Nano Ultra pack, Strata, subagents on | Claude Code | 1/1 | 0 | **L2b** (L3a stopped at the driver's time box at 180 min³; L3b cut short at 33 min⁴) | 359 min | 17.6M | 137k | $0 local |
| Muse Glimmer 1.5 30B INT4 Q4_K + DFlash-2, llama.cpp, subagents off | Claude Code | 4/6 | 0 | **L1a** **L1b** **L2a** ~~L2b~~ **L3a** ~~L3b~~ | 114 min | 52.7M | 211k | $0 local |
| Swift 1.5 (Qwen3.8-Flash-Next fine-tune) IQ3_S, Strata, subagents off | Claude Code | 5/6 | 0 | **L1a** **L1b** **L2a** **L2b** **L3a** ~~L3b~~ | 240 min | 74.6M | 497k | $0 local |
| Qwen4-35B-A3B UD-Q4_K_XL, Strata, subagents off | Claude Code | 5/6 | 0 | **L1a** **L1b** **L2a** **L2b** **L3a** ~~L3b~~ | 184 min | 92.6M | 637k | $0 local |
| Swift-Qwen4-35B-A3B Q4_K_XL, Strata, subagents off | Claude Code | 5/6 | 0 | **L1a** **L1b** **L2a** **L2b** **L3a** ~~L3b~~ | 201 min | 60.7M | 453k | $0 local |
| *Local, December 28–29, second home PC (one AMD MI50 32 GB), limits ×5, effort high unless noted, 262K context, one run per task:* | | | | | | | | |
| Nemotron-Labs-Cascade-3-30B-A3B Q4_K_M, llama.cpp, subagents off | Claude Code | 3/4 | 0 | **L1a** **L1b** **L2a** ~~L3b~~ | 120 min | 76.0M | 370k | $0 local |
| Agent-Venus-35BA3B (Qwen4 fine-tune) Q4_K_M, llama.cpp, subagents off | Claude Code | 2/3 | 0 | **L1a** ~~L1b~~ **L2a** | 53 min | 15.6M | 153k | $0 local |
| Agent-Venus-35BA3B Q4_K_M, llama.cpp, subagents off, effort **xhigh** | Claude Code | 0/1 | 0 | ~~L3b~~ | 29 min | 14.4M | 56k | $0 local |
| Qwen4-35B-A3B UD-Q4_K_XL, llama.cpp, subagents off, effort **xhigh** | Claude Code | 0/1 | 0 | ~~L3b~~ | 58 min | 26.2M | 168k | $0 local |

*Solved* means all hidden acceptance tests (fail→pass) and regression tests (pass→pass) pass. A run stopped at
the time limit is graded on whatever its working tree held at that moment; *at limit* counts those.
Input tokens include cached input. API cost is what the same tokens would cost at public list prices ([prices.json](prices.json)):
Opus from Claude Code's own cost report, GLM-5.3 from the Z.ai price list, the other models from third-party price trackers.
It is an estimate for comparison, not what was paid; most runs used subscription plans.
The local rows ran on October 23 with the same briefs, sandbox and hidden tests, on the owners' own hardware, so they
cost nothing per token; *hosted* is what the same tokens would cost on QwenCloud's hosted API ([Round 4](#round-4-local-models)).
NVFP4, IQ4_XS and DSLab K224 are different compressed builds of the same model ([what the names mean](#local-builds-what-the-names-mean)).
The October 24–25 rows are described in [Smaller builds and small models](#smaller-builds-and-small-models-on-the-home-pc).
For a row with a repeated task, its first run counts. ¹ In-sample: K192p-implant16's experts were selected on an L1b
session. ² Stopped by the operator at 105 min after the agent had finished; graded on the tree at that moment.
The December rows are described in [December: Mistral 5 Nano and Muse Glimmer 1.5](#december-mistral-5-nano-and-muse-glimmer-15-on-the-home-pc),
[December: Swift 1.5, Qwen4 and Swift-Qwen4](#december-swift-15-qwen4-and-swift-qwen4-on-the-home-pc)
and [December: Agent-Venus and Cascade 3](#december-agent-venus-and-cascade-3-on-the-mi50).
³ Stopped by the run driver's own time box, which was shorter than the bench limit (150 min for L2b and 180 min for L3a,
against 225 and 300 min), and graded on the tree at that moment: both failed the hidden test. Like other operator stops
they are shown, not counted in *Solved*, but their time and tokens are in the totals; `stop = OPERATOR` in
`data/runs.csv`, with an `operator_note` in the run's `result.json`. ⁴ The session's 6-hour budget cut this run's box
to 33 min; it failed the hidden test and is shown the same way.

**How the runs were actually paid.** Almost everything ran on flat-rate coding subscriptions, where a run costs
nothing extra until the plan's rolling limit is reached:

| Provider | Plan | Price | Used for |
|---|---|---|---|
| Anthropic | Claude Max 20x | $200 / month | Opus (agent, critic), Fable (critic) |
| OpenAI | ChatGPT Pro, signed in to Codex | $200 / month | Luna, Sol 6 and Astra (critics, brief drafts) |
| Z.ai | GLM Coding Max | ~$130 / month | GLM-5.3 in all harnesses |
| Alibaba | Coding Plan Pro (~90,000 requests/month) | ~$50 / month | Qwen 3.7+, Kimi K2.5, MiniMax M2.5, GLM-5 |
| Azure OpenAI | pay per token (cloud credits) | metered | Sol 6.1 as agent |

The whole matrix used part of about $580/month of subscriptions plus a few dollars of Azure credits. The list-price
column shows what the same work would cost through the API, which matters for CI or large-scale use.

## Round 4: local models

The first model in the bench that ran on someone's own hardware instead of a cloud API. It solved **5 of 6 tasks**,
as many as Sol 6.1 and Luna xhigh in Codex, and like them it failed L3b. **This is a limited result:** one run per task,
one quantization, one harness, one machine; a one-task difference may be noise.

| | |
|---|---|
| Model | [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next): open weights, MoE with 125B parameters and 6B active per token (512 experts, 10 active), plus a 51B n-gram embedding table; released August 2026 |
| Checkpoint | [`local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD`](https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD): community 4-bit quantization, NVFP4 experts and MXFP8 attention, 102 GB |
| Hardware | Minisforum MS-S1 Max (AMD Ryzen AI Max+ 395, 128 GB unified memory) + NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB) in an external GPU dock |
| Serving | vLLM, Anthropic-compatible `/v1/messages`, 262k context |
| Harness | Claude Code 2.1.309, effort `xhigh` (the server accepts only `low`, `medium`, `xhigh`) |

### Local builds: what the names mean

Every local row is the same model, Qwen3.8-Flash-Next. The rows differ in how the weights were compressed so that they
fit the machine.

| Name in the tables | What it is | Size, speed | Machine |
|---|---|---|---|
| **NVFP4** | [Community 4-bit quantization](https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD) of all 512 experts (NVFP4 experts, MXFP8 attention), served by vLLM | 102 GB; ~176 tokens/s | one 96 GB GPU |
| **IQ4_XS** | unsloth's [UD-IQ4_XS GGUF](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF), all 512 experts, ~4 bits; llama.cpp keeps the most used experts in VRAM and the rest in RAM | 94 GB; 16 tokens/s | i7 + 2× 16 GB GPUs |
| **DSLab K224** | ISTA-DASLab's [GSQ-RCO-Coder](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF) keeps 256 of the 512 experts. They were chosen to keep the pruned model's output closest to the full model's (KL divergence) on a calibration set of code and agentic data ([RCO](https://github.com/IST-DASLab/RCO), [arXiv 2605.00649](https://arxiv.org/abs/2605.00649)), then quantized to ~3.5 bits ([GSQ](https://github.com/IST-DASLab/GSQ), [arXiv 2604.18556](https://arxiv.org/abs/2604.18556)). We removed 32 more experts, the ones our own ABAP agent session routed to least, leaving **224**. DSLab's weights were copied unchanged. Still 10 experts active per token, as in the original model | fits in 32 GB of VRAM; 1,200 tokens/s prefill, 35 tokens/s decode | i7 + 2× 16 GB GPUs |

- **Limits ×5 / ×10.** The home PC is slower, so each task's time limit is multiplied by 5 (K224) or 10 (IQ4_XS)
  (`BENCH_TIME_SCALE`, protocol `time-scaled-v1`). Times in the tables are real wall-clock minutes.
- **Why DSLab and not our own cut.** Our own cuts of unsloth's GGUF either did not fit in VRAM (256 experts) or stopped acting. At 192 experts, and at
  224 experts in IQ3_XXS, the model answered the first L2b turn with a plan sentence and ended the turn without
  calling a tool; that IQ3 224 attempt failed in 17 s and is kept on record. Before going live, every candidate now
  replays the first L2b step 20 times and must call a tool each time; DSLab K224 did 20/20.

| Task | Qwen3.8-Flash-Next (local) | Requests | Input / output tokens | Hosted price | Opus, round 1 | GLM-5.3 in Claude Code, round 1 |
|---|---|---|---|---|---|---|
| L1a | **solved**, 4 min | 22 | 1.0M / 25k | $0.17 | solved, 1 min | solved, 6 min |
| L1b | **solved**, 18 min | 86 | 8.5M / 65k | $1.40 | solved, 4 min | solved, 22 min |
| L2a | **solved**, 17 min | 80 | 8.1M / 46k | $1.32 | solved, 4 min | solved, 21 min |
| L2b | **solved**, 30 min | 111 | 13.1M / 132k | $2.16 | solved, 20 min | solved at the limit |
| L3a | **solved at the limit**, 60 min | 240 | 28.6M / 192k | $4.67 | solved at the limit | solved at the limit |
| L3b | failed, 24 min | 93 | 8.9M / 78k | $1.47 | solved, 28 min | solved at the limit |
| L3b, 2nd attempt with Sol as critic | failed, 6 + 30 min (repair hit its limit) | 200 | 26.9M / 143k | $4.37 | | |

- **L3a at the limit.** It was graded on the tree it left at 60 minutes. A snapshot taken at minute 47 already passed
  every hidden test; the rest of the session went into fixing Z80 code-generator bugs that its own end-to-end tests
  had found beyond the task, without breaking anything.
- **L3b with a critic.** A second attempt started from the failed patch (`bin/run-repair.sh`, protocol
  `critic-repair-v1`). Sol (Codex, xhigh) reviewed it without the hidden tests and reported five gaps, each with a
  reproducing input it ran (not yet checked against the upstream solution; [review](runs/L3b-abapiti95/custom-qwen38fn-claude-critic-S-sol-20261023-172550/critic-review.md)),
  but not the case the hidden test checks: a record `||` an anonymous object. Qwen then had 30 minutes to repair, was
  still refactoring when the time ran out, and the tree it left failed both the held-out test and its own new tests.
  There was no control run without the critic, so this says nothing general about critics.
- **Speed.** No server errors in any run. With time to first byte recorded separately (the L3b repair run), generation
  was 176 tokens/s median on answers of 1k+ tokens, and the first byte arrived after 3.6 s median with contexts up to
  230k tokens. Earlier runs, measured without that split, show 92–125 tokens/s including the wait.
- **How it worked.** On L2b it found the abaplint sources archived in the repository and implemented the indentation
  rules from them, then checked its formatter on 51 real ABAP files; on L2a it ran the project's full semantics
  harness and ABAP Unit fixtures, not only the tests the brief mentions.
- **The same model on a small home machine.** On i7 (Core i7-10700K, 128 GB DDR4, 2× RTX 4060 Ti 16 GB),
  llama.cpp (`--fit`) keeps the most used experts in VRAM and the rest in RAM; the 4-bit
  [UD-IQ4_XS](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF) build (94 GB) runs at 361 tokens/s prefill and
  16 tokens/s decode, about a tenth of the machine above. Time limits were scaled ×10 to match
  (`BENCH_TIME_SCALE=10`, protocol `time-scaled-v1`). It solved **L1a in 26 minutes**, inside even the standard
  30, with 18 requests against 22 on the fast machine. In an open-loop replay (`bin/replay.py`) of 23 steps from
  the fast machine's solved L2b session, with the same context at every step, it made the same move on 9 steps,
  mostly while implementing, and different moves mostly while exploring; blind judging of those steps is pending.
  L1b was stopped at 47 minutes (35 requests) to free the machine for pruning experiments; two blind judges
  rated the session on track (the same plan as the fast machine's solved run, 1–4 steps behind), and the session
  is kept so it can be resumed. A dense Qwen3.8-27B (Q4) run on the same machine was stopped after 31 minutes when the work moved
  to this model, so it has no result.
- **Hosted price** is what the same tokens would cost on QwenCloud's hosted `qwen3.8-flash` at list price
  ([prices.json](prices.json)); the local runs paid nothing per token. The repair row counts Qwen's tokens only.
- The full request/response stream of every run was recorded (`BENCH_RECORD=1`, `bin/traffic-summary.py`); like other
  transcripts, it is not published.

### Smaller builds and small models on the home PC

October 24–25, on the same i7 PC (2× RTX 4060 Ti 16 GB), all with limits ×5, Claude Code at xhigh, llama.cpp. Two
lines of work: Qwen3.8-Flash-Next cut further so that it fits the GPUs, and small open models that fit entirely in
VRAM. Per-run numbers are in the [main table](#results-baseline-round-1-plus-local-models-from-round-4) and in section
05d of the [report](reports/summary.html).

| Build | What it is |
|---|---|
| DSLab 192 | 192 of DSLab's 224 experts. Three server settings: MTP head + n-gram drafts; full MTP head with V cache q5_1; Q4 MTP head with nothing spilled to RAM |
| DSLab 192p | 192 experts chosen inside the 224 with protection for decision tokens, Q4 MTP head |
| K224-implant16 | DSLab 224 with 16 experts per layer replaced by session-ranked ones ([data/expert-sets/qwen38fn-224-implant16.json](data/expert-sets/qwen38fn-224-implant16.json)); 3.5-bit GGUF, implants requantized |
| K192p-implant16 | DSLab 192p with 16 experts per layer implanted the same way; Q4 MTP head + n-gram drafts, 190K context. On Hugging Face: [oisee/Qwen3.8-Flash-Next-GSQ-RCO-Coder-192E-implant16-GGUF](https://huggingface.co/oisee/Qwen3.8-Flash-Next-GSQ-RCO-Coder-192E-implant16-GGUF) |
| 2-bit, 192 / 280 experts | cuts from DSLab's IQ2_XS 512-expert build, MTP + n-gram |
| K224 variants | the K224 build above with other server settings: MTP + n-gram drafts; the same at temperature 0; n-gram only at temperature 0.6 |
| Qwen3.8-27B | the dense 27B model, unsloth UD-Q4_K_XL, with an MTP head |
| Small models | Q4, 131K context, vendor sampling, all in VRAM: [Ornith-1.5-35B-A3B](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF) Q4_K_M (MTP), [Flint](https://huggingface.co/ggml-org/Flint-GGUF) Q4_K_M (no speculation), [NVIDIA Nemotron 3.5 Lightning 30B-A3B](https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF) UD-Q4_K_XL (MTP), [Muse Glimmer 30B](https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF) KQuant-Dynamic-Q4_K_XL (DFlash). Per-model server flags will be published separately |

- **K192p-implant16** solved L1a (5.7 and 5.2 min), L2a (49 and 35 min), L1b (57 min) and L3b (60 min). L3b was
  not solved by any local build before: K224's run was stopped at 94 min, and the NVFP4 build failed it. **L1b is in-sample**: its experts were selected on an L1b session.
  **L2b was stopped by the operator** at 49.5 min after the model looped in its reasoning with no edits. It is shown as
  stopped, not as a failure. L3a was not run. Its second L2a run is flagged `leak_suspect` by the URL audit. That is a
  false positive: the URLs come from the repository's own `ANORMALIES.md`, and the agent made no web calls.
- **Time to first green.** On L2a the fix was in place after 11.9 min (K224-implant16), 10.8 min (DSLab 192p) and
  10.9 min (K192p-implant16). The rest of each run, 12, 21 and 38 min, went into the agent's own tests, docs and
  checks, and every tree stayed green to the end. On L1a the first green came at 4.1–4.4 min.
  [data/first-green.csv](data/first-green.csv) has the details. These were reconstructed from the recorded traffic:
  every edit was replayed and every checkpoint graded with the bench's grader. New runs get it from per-request
  snapshots (`bin/first-green.py`).
- **Fast decoding is not fast solving.** Median decode speeds and L1a times:
  - Nemotron: 78.7 tokens/s, 12.3 min, 86 requests;
  - Ornith: 68.7 tokens/s, 12.9 min;
  - Flint: 50.9 tokens/s, 11.4 min;
  - Muse: 26.9 tokens/s, 11.4 min;
  - K192p-implant16: about 30 tokens/s, 5.7 and 5.2 min.

  [data/decode-speed.csv](data/decode-speed.csv) has the numbers. They come from the llama.cpp server's own timing
  lines.
- **Claude Code sends system messages in the middle of the conversation.** Ornith and gpt-oss drop them with their
  vendor chat templates; Devstral and Muse were served with patched templates. Devstral Small 2's first L1a run is
  not in the table: its tool calls came out as plain text the server did not parse. That is a template problem, a
  rerun is pending, and the run says nothing about the model.
- **At temperature 0** the K224 build failed L2a and L2b, which it solved with default sampling (0.6).

### December: Mistral 5 Nano and Muse Glimmer 1.5 on the home PC

December 22–23, on the same i7 PC (2× RTX 4060 Ti 16 GB). Each task ran once. Some settings differ from October:
Claude Code 2.1.288 at effort **high** instead of xhigh, a 262,144-token server context (`CUSTOM_CONTEXT_WINDOW=249036`),
and a time box per task in the run driver: 90, 120, 150, 150, 180 and 180 min for L1a … L3b. From L2a on, the box is
shorter than the bench limit (225 / 300 min at ×5). PR-6 ran with network policy `open`, as in October. The two models
also differ in whether **subagents** were on, so the rows are not a like-for-like comparison.

| Build | What it is |
|---|---|
| Mistral 5 Nano Compact | NemoChonk-Nano-95B-A7B, MoE, 7B active per token, as the Strata engine's `Compact` pack with DMTP5 draft heads (`--spec 1`). Both GPUs: 73% of the experts in VRAM, the rest in pinned RAM. One slot. Model-card sampling (T 1.0, top_p 1.0, min_p 0.005). Subagents **on** (the harness default) |
| Mistral 5 Nano Ultra | the same model as Strata's larger `Ultra` pack (50.7 GB), same server flags; 52% of the experts in VRAM. Run only on L2b, L3a and L3b. The server kept the model id `nemochonk-compact` so the harness stayed unchanged; the published records say `nemochonk-ultra` |
| Muse Glimmer 1.5 30B | dense 30B, [meta-models/Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF) INT4 Q4_K with its DFlash-2 drafter (`--spec-type draft-dflash --spec-draft-n-max 15`), llama.cpp CUDA (9b63a3c5), both GPUs, f16 KV cache, one slot, stock chat template, model-card sampling (T 1.0, top_p 0.95, top_k 64). Subagents **off**: the run's sandbox disallowed Claude Code's `Agent` tool. `Workflow` was still offered but never called ([correction](#correction-workflow-was-still-offered)) |

- **Mistral 5 Nano Compact** solved L1a (4.7 min), L1b (15 min), L2a (15 min) and L3a (106 min). L3b failed: the
  agent ended by itself at 84 min with a patch the hidden test rejects. L2b was stopped at its 150-min time box with a
  922-line patch that still failed the hidden test.
- **Subagents on a one-slot server.** Claude Code started background subagents in L2b, L3a and L3b (the `Agent` tool,
  1–2 per run). Their requests run in parallel with the main thread's, and the server has one slot and one prompt
  cache, so each thread evicted the other's cached prefix. In the Compact L2b run only 18% of prompt tokens came from
  the cache (server-side count; `cached_input_tokens / input_tokens` in runs.csv gives 22%), against 92–98% in the other tasks; re-reading prompts took 93 of its 150 min. In the Ultra L3a run, 50 of
  95 requests failed on the client side: they waited past Claude Code's 600-second request timeout, and every retry
  queued again.
- **Ultra vs Compact.** Ultra solved L2b, where Compact was stopped at its time box; Compact solved L3a, where Ultra was. In both
  stopped runs the run was hit by the cache thrash above. With one run per task per pack, and outcomes that follow the
  subagent timing at least as much as the pack, these runs say nothing about which pack is better. Ultra's L3b box
  was cut to 33 min by the session's 6-hour budget, so it is not a full attempt.
- **Muse Glimmer 1.5** solved L1a (4.5 min), L1b (12 min), L2a (9 min) and L3a (33 min), and failed L2b (29 min) and L3b (26 min, a 901-line patch); in both the agent ended by itself. It made no `Agent` calls. In L2b it called Claude Code's WebSearch tool twice
  (allowed by the `open` policy); `leak_suspect` is false in every run.
- **Speed.** Per task, as generated tokens over decode time (not medians): Muse Glimmer 1.5 with the DFlash-2
  drafter 38–61 tokens/s; Mistral 5 Nano 39–44 tokens/s decode and about 1,300–1,550 tokens/s prefill with the Compact
  pack, about 36–37 and 700 with Ultra. [data/decode-speed.csv](data/decode-speed.csv) has Glimmer's median over single
  generations of 32+ tokens from the llama.cpp timing lines, 66 tokens/s (DFlash makes short generations fast, so it is
  higher); Strata's log is not in that format.
- **Loops and format.** The driver stops a run at 40 identical consecutive tool calls; it never fired. The longest
  such run was 2 in Mistral's Compact runs and 1 in Glimmer's. Both had no invalid tool-call JSON. The Ultra runs were
  not counted this way.
- **Load.** The PC also ran other people's jobs during these runs: median loadavg 3–20 per Mistral task (max 63),
  15.6 during the Glimmer runs (max 25.5). Times are wall clock.

### December: Swift 1.5, Qwen4 and Swift-Qwen4 on the home PC

December 23–24, on the same i7 PC, with the settings of the Muse Glimmer 1.5 runs: Claude Code 2.1.288 at effort high, a
262,144-token server context, the same time box per task, subagents off, one slot, both GPUs. Each task ran once in this series.

**Earlier runs of the same models** are not in the table or the charts, because the settings differed (subagents on; for Swift 1.5 also
medium effort and a smaller context). Qwen4 solved 4 of 6 on first runs on December 9: L2b failed, then failed and was solved in two
repeats, so over both series Qwen4 solved L2b in 2 of 4 runs. Swift 1.5 solved the same 5 of 6 on November 13.

| Build | What it is |
|---|---|
| Swift 1.5 | [ukisai's fine-tune](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF) of Qwen3.8-Flash-Next, IQ3_S; Strata engine (a build of our own); part of the experts in RAM; MTP drafts. Its template has only low, medium and xhigh, so "high" became xhigh |
| Qwen4 | [Qwen4-35B-A3B](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) UD-Q4_K_XL; Strata 0.1.77; all experts in VRAM; MTP drafts |
| Swift-Qwen4 | [ukisai's fine-tune](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF) of Qwen4-35B-A3B, Q4_K_XL; engine and settings as for Qwen4 |

PR-6, minutes per task (~~failed~~):

| Task | Muse Glimmer 1.5, llama.cpp | Swift 1.5, Strata | Qwen4, Strata | Swift-Qwen4, Strata |
|---|---|---|---|---|
| L1a | 4.5 | 5.0 | 3.6 | 2.2 |
| L1b | 12 | 29 | 23 | 13 |
| L2a | 9.2 | 17 | 17 | 7.7 |
| L2b | ~~29~~ | 39 | 33 | 24 |
| L3a | 33 | 64 | 68 | 135 |
| L3b | ~~26~~ | ~~86~~ | ~~41~~ | ~~20~~ |

Eight tasks that all four solved (SMOKE-4 plus L1a, L1b, L2a and L3a):

| | Muse Glimmer 1.5, llama.cpp | Swift 1.5, Strata | Qwen4, Strata | Swift-Qwen4, Strata |
|---|---|---|---|---|
| Clock time | 81 min | 150 min | 176 min | 192 min |
| Time the model worked, without the agent's own commands | 61 min | 123 min | 135 min | 84 min |
| Requests | 463 | 528 | 929 | 597 |
| Tokens written | 149k | 343k | 757k | 473k |
| Generation speed, all ten tasks | 47 tokens/s | 56 tokens/s | 104 tokens/s | 103 tokens/s |

- **Swift-Qwen4 on L3a took 135 minutes, but the model worked for only 31.** The rest was its own commands, mostly `sleep`
  calls while a test it had started ran into its timeout.
- **Load.** Other people's jobs ran on the PC during all Muse Glimmer 1.5 runs (median loadavg 15.6) and parts of the Swift 1.5 and
  Qwen4 runs (median about 16–24 on some tasks);
  it was quiet for Swift-Qwen4. The effect on the times was not measured, so part of Swift-Qwen4's lead over Qwen4 may come from that.
  Token counts do not depend on it.
- **SMOKE-4.** Per-task results are in [data/smoke4-local.csv](data/smoke4-local.csv). Mistral 5 Nano ran with subagents on, the others with them off.
  Mistral 5 Nano Compact on i7 (3 of 4) is not in that file or the chart.
- **Qwen4's L1b patch has 74,282 lines.** All but about 480 are one generated file of test data.

### December: Agent-Venus and Cascade 3 on the MI50

December 28–29, on a second home PC with one AMD Instinct MI50 32 GB. Both models ran on llama.cpp (9b63a3c5, HIP) as
[bartowski's](https://huggingface.co/bartowski) Q4_K_M files, with the agent settings of the other late December runs: Claude Code
2.1.288 at effort high, 262,144-token context, limits ×5, subagents off, one slot, one run per task.
Agent-Venus used its MTP draft head (2 tokens at a time). Cascade 3 ran without a drafter, because its DFlash-2 drafter made it slower.

| Task | Agent-Venus-35BA3B, llama.cpp | Cascade 3 30B-A3B, llama.cpp |
|---|---|---|
| SMOKE-4: apc-l1-method-002 | solved, 14 min | solved, 86 min |
| SMOKE-4: abapgit-l0-line-018 | failed, 13 min | failed, stopped at 75 min |
| SMOKE-4: core-l0-body-018 | solved, 5 min | solved, stopped at 75 min⁵ |
| SMOKE-4: abapgit-l0-block-015 | solved, 8 min | failed, stopped at 75 min |
| L1a | solved, 6 min | solved, 13 min |
| L1b | failed, 24 min | solved, 38 min |
| L2a | solved, 23 min | solved, 37 min |

⁵ The agent was still working at the limit, but its code already passed the tests.

- **Cascade 3 writes a lot.** It wrote 1.1 million tokens on SMOKE-4. Muse Glimmer 1.5 wrote 48 thousand on the same card and solved all four.
  A longer limit might change block-015, where the file still had a syntax error when the time ran out.
- **Agent-Venus is fast but was wrong twice.** It ended both failed tasks by itself with incorrect code. In three SMOKE-4 tasks it also tried
  to download the original source from the web; the sandbox refused.
- **Compared with Qwen4-35B-A3B,** which Agent-Venus is tuned from: Qwen4 solved all seven of these tasks, but on another PC and another engine
  (Strata). With one run per task, a gap of two tasks can be luck.
- **Caches.** These runs used a patched sandbox, unlike this repository's `bin/sandbox.sh` (see below). In SMOKE-4 both Go caches were
  hidden. In L1a, L1b and L2a the agent got a private build cache made from the task's starting code, and the abapGit archives in the
  module cache were replaced with empty files.

### L3b on the MI50

December 29, same PC, engine build, context and time limits as above. L3b is the hardest task; its limit was 3 hours. No run reached it.

| Model | Engine | Effort | L3b | Time | Output tokens |
|---|---|---|---|---|---|
| Qwen4-35B-A3B UD-Q4_K_XL | llama.cpp, MI50 | xhigh | failed | 58 min | 168k |
| Agent-Venus-35BA3B Q4_K_M | llama.cpp, MI50 | xhigh | failed | 29 min | 56k |
| Cascade 3 30B-A3B Q4_K_M | llama.cpp, MI50 | thinking on (it has no effort levels) | failed | 32 min | 91k |
| *For comparison, December 24:* Qwen4-35B-A3B UD-Q4_K_XL | Strata, i7 | high | failed | 41 min | 107k |

- **Qwen4 and Agent-Venus** ended by themselves and failed the same hidden check: an anonymous readonly field lost its metadata.
- **Qwen4 at high** failed that check and one more. The engine and the PC changed together with the effort, so this does not show that
  xhigh helped.
- **Cascade 3** ran out of context. Claude Code asked it three times to summarise the session and got no summary; the code it left does not compile.

### Correction: Workflow was still offered

"Subagents off" was meant to block two Claude Code tools, `Agent` and `Workflow`. `Agent` was blocked, but `Workflow` was still offered in the
December 23–24 runs of Muse Glimmer 1.5, Swift 1.5, Qwen4 and Swift-Qwen4 on i7, and in the L1a, L1b and L2a runs of Agent-Venus and Cascade 3.
We searched the recorded traffic of all these runs: no model called either tool, so no subagents ran and the results stand.
In the L3b runs above, `Workflow` was blocked too.

### Leaks through the Go caches

The sandbox shows the agent the host's Go module cache and Go build cache. We found on December 24 that both can hold answers.

- **Module cache, SMOKE-4: one answer was copied.** On `abapgit-l0-line-018`, Qwen4 unpacked an abapGit archive that ships inside an
  unrelated Go package and took the missing line from it. The grader's leak flags did not notice. The run is not counted. With both
  caches hidden, Qwen4 solved the task again with a different fix, and that run is the one shown.
- **Build cache, PR-6: no read found in the runs we checked.** It holds compiled code and a few test logs from earlier runs and grading, some of it related to the
  hidden tests. We checked the recorded traffic of 50 local PR-6 runs from November 13 on, including every run in the table from December 22–24, and found no read of it.
  The check sees commands and their output, not what a script reads silently. The October local runs and the cloud runs were not checked.
- **Not checked: the October native ABAP runs** (SMOKE, MEDIUM). They used a sandbox with the same caches.
- **Not fixed in this repository yet.** `bin/sandbox.sh` here still shows both caches. Swift-Qwen4's SMOKE-4, Glimmer's
  drafter-7 run on the MI50, Qwen4's rerun and all Agent-Venus and Cascade 3 runs used patched local copies. The other December SMOKE-4 runs in the chart did not.
  Three of them searched or read files in the module cache, but none opened the archive.

## The tasks

| Task | Upstream PR | What the agent must do | Limit |
|---|---|---|---|
| L1a | [open-steamgate #678](https://github.com/oisee/open-steamgate/pull/678) | `trimLiterals(sql)` must survive ~15M-char SQL literals without a stack overflow (JS) | 30 min |
| L1b | [open-steamgate #680](https://github.com/oisee/open-steamgate/pull/680) | ABAP `cl_http_utility=>decode_base64` in the ABAP→Go runtime, Node-exact UTF-8 decoding | 30 min |
| L2a | [open-steamgate #693](https://github.com/oisee/open-steamgate/pull/693) | ABAP `string → int8` conversion in the Go and JS code generators | 45 min |
| L2b | [abapiti #87](https://github.com/oisee/abapiti/pull/87) | Indent all generated ABAP the way abaplint expects; wrap at 255 bytes | 45 min |
| L3a | [minz #39](https://github.com/oisee/minz/pull/39) | Short-circuit `&&` / `\|\|` in Nanz (MinZ Z80 compiler) through parser, HIR, VM | 60 min |
| L3b | [abapiti #95](https://github.com/oisee/abapiti/pull/95) | Lower anonymous TypeScript object literals to HIR for the TS→ABAP/Go backends | 60 min |

The exact briefs are in [`tasks/*/brief.md`](tasks/), and the grading setup is in `tasks/*/task.env`. All three
source repositories are public, so the reference solutions are public too. Models trained after October 2026
may have seen them.

## Repository layout

```
tasks/<id>/         brief.md (what the agent got), brief-review.md (brief QA), task.env (BASE, MERGE, hidden tests, commands)
runs/<task>/<run>/  patch.diff, result.json, meta.json, grade/*.log per agent run (transcripts are not published)
reviews/jury/       L1 jury reviews (critics saw test results)
reviews/screen/     blind critic screening reviews (no test results)
data/               flat CSV/JSON exports: runs, reviews, findings, critic screening, adjudication
reports/            summary.html (self-contained report)
docs/img/           README charts, drawn by bin/readme-charts.py
bin/                sandbox, run, grade, review, export and report scripts
matrix.yaml         executors and critics; prices.json list prices
gateway/            LiteLLM bridge used to run Alibaba models through Codex
```

## Quick start: run your own model

No SAP system is needed: the tasks are Go and JavaScript changes in ABAP tooling repositories, checked by
the upstream PR's own tests. What you need is a Linux machine (WSL2 works) and an LLM endpoint.

### 1. Prerequisites

- **Go 1.26+**, **Node.js 20+**, git, Python 3
- **bubblewrap**: `sudo apt install bubblewrap` (on Ubuntu 24.04+ also
  `sudo sysctl kernel.apparmor_restrict_unprivileged_userns=0`)
- **one agent harness**: [Claude Code](https://claude.com/claude-code) (`claude`), Codex (`codex`) or Pi (`pi`).
  For your own model you only need the CLI installed, no account.

### 2. Set up (once, ~5 minutes, ~3 GB)

```bash
git clone https://github.com/oisee/bench-bench && cd bench-bench
bin/setup.sh --check     # checks the machine, clones the task repos, builds and verifies the 6 tasks
```

`bin/setup.sh` is safe to re-run. If something is missing it says what and how to fix it.

### 3. Point it at your model

```bash
cp .env.example .env     # set CUSTOM_BASE_URL (and CUSTOM_API_KEY if the endpoint needs one)
```

Then add a line to `matrix.yaml`; `provider: custom` means "the endpoint from `.env`":

```yaml
  - {id: my-model-claude, provider: custom, model: <model id from /v1/models>, harness: claude, effort: high}
```

Any OpenAI- or Anthropic-compatible server works: vLLM, SGLang, Ollama, LM Studio, OpenRouter, a cloud API.
Which harness to choose:

| harness | endpoint API it uses | notes |
|---|---|---|
| `claude` | Anthropic `/v1/messages` | GLM-5.3 did best in this harness; vLLM and SGLang serve this API |
| `pi` | OpenAI `/v1/chat/completions` | works with almost anything (`CUSTOM_PI_API` switches API) |
| `codex` | OpenAI `/v1/responses` | needs a Responses-API endpoint |

`effort` is passed to the model as its reasoning effort; use a level your server accepts
(vLLM rejects levels a model does not support, e.g. some accept only `low`, `medium`, `xhigh`).

### 4. Run

```bash
bin/doctor.sh --smoke my-model-claude   # 1-minute live check: the model runs a tool inside the sandbox
bin/bench.sh my-model-claude            # all 6 tasks, one after another (up to ~4.5 h); prints a table
bin/bench.sh my-model-claude L2b        # or just some tasks (ids or prefixes)
bin/bench.sh my-model-claude --status   # results so far
```

`bin/bench.sh` is safe to interrupt and re-run: tasks that already have a result are skipped (`--again` repeats them).
Each run is kept in `runs/<task>/<executor>-<time>/`: `patch.diff`, `result.json`, `grade/*.log`, and the agent
transcript in `agent.out`. With `BENCH_RECORD=1` (in `.env` or the environment) every request to and response
from your endpoint is also logged to `traffic.jsonl` in the run directory; `bin/traffic-summary.py` turns it into
requests, tokens, context growth, time to first byte, generation speed and tool calls (`--csv` for analysis).

**Endpoint key and other secrets.** A custom endpoint's key (`CUSTOM_API_KEY`) never enters the sandbox. The
agent gets a dummy key, and a local proxy outside the sandbox swaps in the real one on the way to your endpoint. The
proxy also removes the key from anything the endpoint sends back. After each run, `bin/secret-scan.py --mask` looks
for that key and for every provider key, token and OAuth login secret it can find (environment, `~/.bashrc`,
`~/.profile`, Claude/Codex logins). It checks each one as is, URL-encoded and base64-encoded, across the whole run
directory, git objects included:
- **Masking.** Matches in logs, traffic, transcripts, `patch.diff` and `result.json` become `E***** [ZAI_API_KEY]`.
  Matches in `work/` and the snapshots are only reported.
- **Flags.** Any match sets `secret_leak` in `result.json` and lists the files in `secret-audit.txt`, never the
  secret itself. `patch_masked` says the published patch differs from the graded tree.

The scan catches accidental leaks, not a deliberately obfuscated key. Z.ai, Alibaba and Azure use the same
host-side key proxy. Anthropic and OpenAI login credentials remain available inside their sandboxes.

**Grading never runs git inside the agent's repository.** Its `.git/config` could name hooks or filters that would
run outside the sandbox. `patch.diff` is built in a throwaway repository instead (`bin/snapshot.py diff`).

**Time to first green.** A run that passes often has the fix in place long before it ends, and spends the rest on
polish (README, extra tests, CI). With `BENCH_RECORD=1` the recording proxy snapshots the work tree into `snap.git`
in the run directory when the run starts, as each request arrives, and once more when the session ends. That
directory is outside the sandbox, so the agent never sees it. Afterwards,
`bin/first-green.py runs/<task>/<run> tasks/<task> [--jobs N]` grades every distinct snapshot with the hidden tests
and adds `first_green_s`, `first_green_request`, `polish_s` (= `duration_s − first_green_s`) and `stayed_green` to
`result.json`.
- **Bisection.** `--bisect` grades only about log2 of the snapshots, plus the ones after the boundary. It assumes
  the run never went green and then broke before that boundary, so it can miss an earlier green spell.
- **Ignored files.** Files the repo ignores (`node_modules/`, build output) are not snapshotted; every snapshot is
  graded with the ones the run ended with. If a `.gitignore` or a dependency file changed during the run,
  `first_green_caveat` says so.

Grading takes CPU, so run it when no timed run shares the machine.

To compare with the published results, put your `result.json` next to `data/runs.csv`. A full re-export
(`bin/export.py`) needs the jury reviews and agent transcripts, which are not in git, so on a fresh clone it would
rebuild `data/` without them; run it only where those exist.

### Hosted providers and the published matrix

The executors used for the published results (Opus, Sol, Luna, GLM, Qwen, Kimi, MiniMax) are in `matrix.yaml`.
Claude Code and Codex use your own login (`claude` /login, `codex login`) or `ANTHROPIC_API_KEY` /
`OPENAI_API_KEY`; Z.ai, Alibaba and Azure read their keys from `.env` (see `.env.example`).
Pi with a hosted provider also needs that provider in `~/.pi/agent/models.json`.
`gateway/` has the LiteLLM bridge used to run Alibaba models through Codex.

**To add a harness,** add its launch to `bin/sandbox.sh` and its transcript parsing to `bin/export.py`.
**To add a task,** pick a merged PR whose tests fail before it and pass after it, then write `task.env` and
`brief.md` and check it with `bin/setup.sh --check <task>`. The brief must describe behaviour without copying
test fixtures; see `brief-review.md` for the QA step.

## License

[MIT](LICENSE) for the benchmark code, data and report. Task content (briefs aside) comes from the linked public
repositories under their own licenses.

## Native ABAP tasks

A second, larger task set, the native ABAP tasks: holes cut into real ABAP code and graded by its own ABAP Unit
tests, with tiers smoke (12 tasks), medium (69) and full (337). The tasks come from a package that is not public ([why, and how to get it](#tasks-and-tools));
bench-bench has only the adapter ([tasks-abap/README.md](tasks-abap/README.md)). These results are kept apart from
the six-task tables.

## Cutting Qwen3.8-Flash-Next to fewer experts

`bin/expert-cut.py` cuts a Hugging Face safetensors checkpoint of Qwen3.8-Flash-Next (e.g. NVIDIA NVFP4) to the 224- or
192-expert sets (or 224 with implanted experts) in `data/expert-sets/`, streaming, standard-library Python only, with a content `--verify` and a
`--compare-router` check. How-to: [docs/expert-cut.md](docs/expert-cut.md).


## API keys and network isolation

Custom, Z.ai, Alibaba, Anthropic and Azure API keys stay in a proxy outside the agent sandbox.
The sandbox receives `bench-sandbox-dummy-key`; the proxy replaces it on upstream
requests and scrubs echoed keys from responses. This applies to direct sandbox
calls as well as benchmark runs. `BENCH_RECORD=1` enables traffic recording;
otherwise the proxy uses `BENCH_PROXY_RECORD=0` and writes no traffic or live log.
Alibaba Codex still requires its existing local Responses API bridge.
Anthropic API-key mode uses `ANTHROPIC_API_KEY` with a loopback
`ANTHROPIC_BASE_URL`; the proxy injects `x-api-key` for `api.anthropic.com`.
As before, an existing `~/.claude/.credentials.json` takes precedence over the
API key and is bound writable into the sandbox so OAuth refreshes persist.
Azure Codex uses `env_http_headers` for the dummy `api-key` header; the host proxy
injects the real `AZURE_OPENAI_API_KEY` and removes competing auth headers.

OpenAI (ChatGPT) and Anthropic subscription providers place a login in the sandbox:
Codex gets a private copy removed after the run; Claude binds its credential file
so token refreshes persist. These login providers do not provide API-key isolation.

ChatGPT login remains unchanged: a backend reverse proxy can replace a request's
bearer token, but cannot make Codex's dummy refresh token valid at the separate
OAuth token endpoint. The installed Codex CLI (0.163.0) exposes `chatgpt_base_url`
and contains `https://auth.openai.com/oauth/token` plus explicit expired, reused
and revoked refresh-token errors. These local binary observations support keeping
the current login path; they do not establish a supported refresh override.
A reliable implementation would need a host-side OAuth refresh broker, synthetic
credential responses, synchronized token rotation and account metadata, plus
coverage for startup refresh and 401 recovery. The current static-key HTTP proxy
does not implement that lifecycle. A dummy login that only works until refresh
is required is insufficient. No real login or remote endpoint was used to test it.

Native ABAP tasks default to documentation-only web access plus the model endpoint.
Set `BENCH_EGRESS_DOCS=0` for endpoint-only access (`net_policy=egress-endpoint-only`);
this also ignores `BENCH_EGRESS_EXTRA`. The egress filter must remain enabled.


## One-command native ABAP runs

Build from the repository root:

```bash
docker build -f docker/Dockerfile -t abap-bench .
```

The defaults pin Node 22.14.0, Claude Code 2.1.309, Codex 0.162.1 and pi 1.0.2.
Override harness pins with build arguments `CLAUDE_VERSION`, `CODEX_VERSION`,
`PI_VERSION`. The image records those pins in `/opt/agent-versions.txt`; every
invocation writes observed tool versions to `/out/versions.txt`. Managed builds
can pass `--secret id=proxy_ca,src="$CODEX_PROXY_CERT"` to preserve proxy CA trust.

Mount a complete private package root (including its bundled `repo/` descriptor
checkout) and an output directory writable by UID 1000:

```bash
export API_KEY  # set this in your shell or secret manager
mkdir -p output
docker run --rm --security-opt seccomp=unconfined \
  -v "$PACKAGE_ROOT:/pkg:ro" -v "$PWD/output:/out" -e API_KEY \
  abap-bench --agent claude --model demo-model --api-base https://example.org \
  --api-key-env API_KEY --tier smoke4 --env 3 --no-internet
```

Use `--agent codex` with a Responses API base (usually ending in `/v1`), or
`--agent pi` with an OpenAI-compatible chat completions base. Claude uses an
Anthropic-compatible base; a trailing `/v1` is removed before Claude appends
`/v1/messages`. The key is read by variable name and never written to the matrix.
Recording is enabled for these runs. Models/endpoints get distinct executor IDs,
so an existing result from another configuration does not suppress the run.

Tiers are `smoke4`, `smoke`, `medium`, `full`; `ember` aliases `smoke4`. A package's
committed tier wins; older packages fall back to the lists in `tasks-abap/tiers/`.
The fallback `smoke4` contains the first four tasks of this checkout's smoke tier.
The package SHA comes from its root name, or from bundled `repo/HEAD` when the
bind mount renames it to `/pkg`. Descriptors always come from that commit's git
objects. `--env` selects the environment for versioned task IDs. Only the selected
tier is materialized into temporary descriptors; `setup.sh --check` must succeed
before any agent session starts. Native ABAP uses packaged toolchains and does
not require Go.

`--no-internet` sets `BENCH_EGRESS_DOCS=0`: the sandbox can reach only the model
endpoint through the key proxy. Without it, approved documentation hosts are also
available. The container host must allow bubblewrap namespaces; the command above
relaxes Docker's default seccomp restrictions.

Without Docker, inspect the complete plan without credentials or filesystem changes:

```bash
bin/abap-bench --dry-run --agent codex --model demo-model \
  --api-base https://example.org/v1 --api-key-env API_KEY --tier ember --no-internet
```

A local execution needs an isolated checkout without an existing `runs/` directory;
`--pkg`, `--repo`, and `--out` override the container paths. No image build or model
run is performed by the unit tests.


### Live progress

Add `--port 8080` and Docker's `-p 8080:8080`, then open
`http://localhost:8080`. The offline, single-file stdlib dashboard polls `/api/state`
every two seconds, with executor/model, package/tier/env, solved and failed totals,
queued/running counts, total agent time, and a progress bar. Search task IDs,
filter statuses, or sort tasks; each row shows duration, traffic request count,
patch lines, network policy, and contamination. Click a task for a live log panel
with the latest 200 lines (auto-scrolling while running) and patch/result links.
Light/dark themes follow your device and the layout adapts to narrow screens.
Runs are grouped by protocol, ABAP set, package, tier, and environment version,
keeping older non-ABAP tasks separate. Group and executor selectors default to
the newest local run. The compact comparison table ranks all executors in that
group by solved tasks, highlights the selection, and shows failed counts and
median times; expand it past eight rows with “Show all”. All rows use the group's
same task set; missing attempts appear as “not run”. Task references show a solved
count with the executor list on hover or click. Durations use `m:ss`, long executor
names truncate with tooltips, and policy/contamination columns hide on smaller
screens. Supply reference outputs with `--compare saved-runs,other-runs`.
Comparisons use the latest valid verdict per executor/task and skip INVALID
attempts; the selected executor's summary shows its latest actual attempts.
Legacy queue files inherit their executor's newest group for pending tasks.
Partial JSON files are tolerated during writes.
The server stops when the launcher exits, including on setup failure. To view
saved output afterwards:

```bash
python3 bin/live-page.py --runs output --port 8080
```

The server exposes the dashboard, JSON state/log endpoints, transcript tails, and patch/result files only. It does not serve
package files or arbitrary paths under the output directory.
