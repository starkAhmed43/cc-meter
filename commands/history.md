---
description: cc-meter — usage report, or "turns"/"customize"/"update"
allowed-tools: Bash(python3:*), AskUserQuestion
---

Dispatch on `$ARGUMENTS`:

- **empty** or **`turns`** — run and show the stdout **verbatim** in a code block
  (no summary, no commentary):

      python3 "${CLAUDE_PLUGIN_ROOT}/scripts/report.py" $ARGUMENTS

- **`customize`** — let the user pick which status-line segments show:
  1. Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/config.py" --show` and parse its JSON
     (`available` = `{key,label,sample}` per segment, `current` = enabled keys).
  2. **AskUserQuestion** takes at most 4 options per question and cannot pre-select,
     so put the `current` keys in the question text ("Now on: model, cost").
     Ask one question with 4 options: **default**, **full**, **minimal**, **custom**.
  3. On **custom**, ask two `multiSelect` questions in one call, each option labeled
     with the segment `key` and described as `label — sample`: the first 4 entries
     of `available`, then the rest. Combine the keys from both answers.
  4. Persist the choice:
     - a preset → `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/config.py" --preset NAME`
     - custom → `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/config.py" --set k1,k2,...`
       (keys in canonical order: `model,tokens,ctx,cost,5h,time,7d`).
  5. Show a one-line preview of the result and note the status line refreshes next turn.

- **`update`** — run and show its output (it auto-detects git checkout vs plugin):

      python3 "${CLAUDE_PLUGIN_ROOT}/scripts/update.py"
