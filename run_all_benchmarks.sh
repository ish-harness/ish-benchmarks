#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON="${SCRIPT_DIR}/large_codebase_agent/.venv/bin/python"

echo "=========================================================="
echo " Starting LongBench-v2 50-Task Campaign"
echo " Frameworks: ish, ish_blackboard, deepagents, google_adk, langchain_react"
echo " Model: ${AZURE_AI_MODEL:-${OPENAI_MODEL_NAME:-configured in .env}}"
echo "=========================================================="

echo ""
echo ">>> Running LongBench-v2 (50 Tasks)..."
"${PYTHON}" "${SCRIPT_DIR}/longbench/run.py" --tasks 50

echo ""
echo "=========================================================="
echo " LongBench-v2 Campaign Completed Successfully!"
echo " Reports generated in:"
echo "   - longbench/results/README.md"
echo "=========================================================="
