# ISH Free Colab Benchmarks (Ollama + Qwen 14B)

Self-contained Google Colab notebooks demonstrating **ISH (`ish-harness`)** running locally on a **free Colab T4 GPU (16 GB VRAM)** with **Ollama** and **Qwen 14B** (`qwen2.5:14b` by default, or `qwen3:14b` / `qwen2.5:7b` via the notebook dropdown).

These notebooks compare ISH against **LangChain ReAct**, **DeepAgents**, **Google ADK**, and **LangGraph** on the same workloads from `ish-benchmarks`, measuring:
- **Prompt, completion, and total tokens**
- **End-to-end wall time (ms)** (which drops when fewer tokens are sent to a local 14B GPU model)
- **Framework residual time (ms)** (wall time minus model wait time)
- **Task correctness**

## Notebooks

| Notebook | Open in Colab | Workload | Frameworks Compared |
|---|---|---|---|
| [`01_tool_selection_ollama_qwen14b.ipynb`](01_tool_selection_ollama_qwen14b.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ish-harness/ish-benchmarks/blob/main/colab/01_tool_selection_ollama_qwen14b.ipynb) | Tool selection with distractors, typed arguments, and 3-turn inventory confirmation | ISH, LangChain ReAct, DeepAgents, Google ADK |
| [`02_progressive_skills_ollama_qwen14b.ipynb`](02_progressive_skills_ollama_qwen14b.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ish-harness/ish-benchmarks/blob/main/colab/02_progressive_skills_ollama_qwen14b.ipynb) | Progressive skill discovery (`agentskills.io` `SKILL.md`) vs. full-context prompt stuffing | ISH (`SkillRegistry`), LangChain ReAct, DeepAgents, Google ADK |
| [`03_workflow_engines_ollama_qwen14b.ipynb`](03_workflow_engines_ollama_qwen14b.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ish-harness/ish-benchmarks/blob/main/colab/03_workflow_engines_ollama_qwen14b.ipynb) | 3-stage order, shipment, and resolution policy investigation | ISH, LangGraph, Google ADK |

> **Note:** The "Open in Colab" links point to `ish-harness/ish-benchmarks` (`main`) and will work once these files are committed and pushed to GitHub. To run before pushing, open [Google Colab](https://colab.research.google.com/) and use **File -> Upload notebook**.

## Free Colab (T4 16 GB) Tips

1. Select **Runtime -> Change runtime type -> T4 GPU** before running.
2. `qwen2.5:14b` (`Q4_K_M`, ~9.0 GB) fits in 16 GB VRAM alongside a `4096`–`8192` token context window. Each notebook defaults `OLLAMA_CONTEXT_LENGTH=4096` (and `OLLAMA_FLASH_ATTENTION=1`) so KV cache stays in GPU memory without spilling to CPU.
3. If you want faster iteration or want to test even larger contexts on T4, switch the `MODEL_NAME` dropdown in Cell 1 to `qwen2.5:7b` or `qwen3:14b`.
