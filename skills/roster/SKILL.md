---
name: roster
description: Show the Mokus crab crew - each crab's specialty, gear, and the model engine it runs on.
disable-model-invocation: true
---

Show the user the crew, in two parts.

1. Who they are (print as is):

| Crab | Shade | Role | Specialty | Gear |
|---|---|---|---|---|
| Mokus | emerald | Leader | sizes the job, calls the crew, holds the line on done | crown, third eye, scepter |
| Periscope | mint | Scout | finds where code lives, returns a file:line map | periscope |
| Plotter | jade | Planner | slices with file owners and done-checks | battle map |
| Clamp | lime | Builder | builds one slice and runs its check | hard hat, wrench |
| Zapper | chartreuse | Debugger | reproduce, root cause, red-then-green proof | bug blaster |
| Prodder | teal | Tester | failing test first, then the edges | trident |
| Pincer | olive | Reviewer | severity-ranked bugs in a diff | twin blades |
| Bulwark | forest | Security | injection, auth, secrets, unsafe deletes | tower shield |
| Glaze | spring | Designer | UI in the project's design system, every state | beret, brush |
| Snip | acid | Simplifier | cuts dead code, tests stay green | shears |
| Quill | sage | Scribe | README, changelog, PR text | quill |

2. What each runs on now: run `python3 "<this skill's base directory>/../mokus/crew.py" table` and show
   its table.

End with: "Send the crew with `/mokus <task>`; loop until done with `/grind <task>`. Change engines in
`~/.claude/mokus.json` or `.claude/mokus.json` (presets: claude, mixed, gemini, budget)."
