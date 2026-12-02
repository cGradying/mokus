<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Mokus and the mutant crab crew: eleven green pixel crabs on glowing ooze, with Mokus crowned in the middle." />
</p>

<p align="center">
  <b>A crew of green mutant crabs that plan, build, test, review and document your code in Claude Code.</b><br/>
  One leader. Ten specialists. Each crab owns one job and does it in its own context.
</p>

<p align="center">
  <a href="#install"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude%20Code-plugin-10b981?style=flat-square"></a>
  <a href="#meet-the-crew"><img alt="11 crabs" src="https://img.shields.io/badge/crew-11%20crabs-84cc16?style=flat-square"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-14b8a6?style=flat-square"></a>
</p>

---

## Why a crew?

One long Claude session that scouts, plans, builds, tests and reviews fills its own context and starts
grading its own homework. Mokus splits the work the way a good team does:

- **Specialists.** Every crab has one focus, its own instructions and a model sized to the job.
- **Any model.** Each crab runs on the engine you pick: Opus, Sonnet, Haiku, or another model family
  through [agy](#engines-run-any-crab-on-any-model), Codex or the Gemini CLI.
- **Fresh eyes.** Reviewers never wrote the code they review, and can come from a different model
  family than the builders.
- **Done means proven.** Every slice ends on a check that can fail, and the leader reports the proof.

## Install

In Claude Code:

```text
/plugin marketplace add cGradying/mokus
/plugin install mokus@mokus
```

Or from a terminal:

```bash
claude plugin marketplace add cGradying/mokus
```

```bash
claude plugin install mokus@mokus
```

Then `/reload-plugins` (or start a new session). Run `/roster` to meet the crew.

## Quick start

```text
/mokus add CSV export to the orders page
```

Mokus sizes the job, sends Periscope to map the code, has Plotter cut it into slices, sends the
builders out in parallel, puts the diff in front of Pincer (and Bulwark when it crosses a trust
boundary), then reports what each crab did and how it was proven.

```text
/grind make the whole test suite pass on Windows
```

Grind turns the task into acceptance checks and loops (fix, rerun everything, review) until every
check is green and the reviewer has no blockers. Say `stand down` to stop it.

You can also call one crab directly: *"have zapper find why login 500s"*, *"ask pincer to review my
diff"*.

## Meet the crew

Same body, same claws. Each crab differs only in its focus: a shade of green, one piece of niche gear,
and the place it works. They idle on the page: a bob, a blink, sparks on the glowing gear (still for
anyone who asks their system for reduced motion). The model under each card is its default engine.

<table>
<tr>
<td width="50%" valign="top"><img src="assets/crabs/mokus.svg" width="240" alt="Mokus, emerald, crowned, in the throne room"/><br/><b>Mokus</b> · Leader · <i>emerald</i><br/>Sizes the job, calls the crew, holds the line on done.<br/><sub>Crown, third eye, scepter · the throne room · your session's model</sub></td>
<td width="50%" valign="top"><img src="assets/crabs/periscope.svg" width="240" alt="Periscope, mint, with a periscope, in a tide pool"/><br/><b>Periscope</b> · Scout · <i>mint</i><br/>Finds where the code lives and returns a <code>file:line</code> map. Read-only.<br/><sub>Periscope · a tide pool · haiku</sub></td>
</tr>
<tr>
<td valign="top"><img src="assets/crabs/plotter.svg" width="240" alt="Plotter, jade, holding a battle map, at the war table"/><br/><b>Plotter</b> · Planner · <i>jade</i><br/>Cuts work into slices with file owners and done-checks. Read-only.<br/><sub>Battle map · the war table · opus</sub></td>
<td valign="top"><img src="assets/crabs/clamp.svg" width="240" alt="Clamp, lime, in a hard hat with a wrench, in the workshop"/><br/><b>Clamp</b> · Builder · <i>lime</i><br/>Bolts one slice in place, in only the files it owns, and runs its check.<br/><sub>Hard hat, wrench · the workshop · sonnet</sub></td>
</tr>
<tr>
<td valign="top"><img src="assets/crabs/zapper.svg" width="240" alt="Zapper, chartreuse with glowing eyes and a blaster, on a circuit board"/><br/><b>Zapper</b> · Debugger · <i>chartreuse</i><br/>Reproduces the bug, zaps the root cause, proves it red-then-green.<br/><sub>Bug blaster · the circuit board · sonnet</sub></td>
<td valign="top"><img src="assets/crabs/prodder.svg" width="240" alt="Prodder, teal, with a trident, on the test range"/><br/><b>Prodder</b> · Tester · <i>teal</i><br/>Writes the failing test first, then prods the edges until behavior is pinned.<br/><sub>Trident · the test range · sonnet</sub></td>
</tr>
<tr>
<td valign="top"><img src="assets/crabs/pincer.svg" width="240" alt="Pincer, olive, with twin blades, in the diff pit"/><br/><b>Pincer</b> · Reviewer · <i>olive</i><br/>Reads every hunk and returns severity-ranked bugs with failure scenarios. Read-only.<br/><sub>Twin blades · the diff pit · sonnet</sub></td>
<td valign="top"><img src="assets/crabs/bulwark.svg" width="240" alt="Bulwark, forest green, behind a tower shield, at the castle wall"/><br/><b>Bulwark</b> · Security · <i>forest</i><br/>Guards every trust boundary: injection, auth, secrets, unsafe deletes. Read-only.<br/><sub>Tower shield · the castle wall · sonnet</sub></td>
</tr>
<tr>
<td valign="top"><img src="assets/crabs/glaze.svg" width="240" alt="Glaze, spring green, in a beret with a brush, in the paint studio"/><br/><b>Glaze</b> · Designer · <i>spring</i><br/>Paints UI in your project's own design system, every state, checked rendered.<br/><sub>Beret, brush · the paint studio · sonnet</sub></td>
<td valign="top"><img src="assets/crabs/snip.svg" width="240" alt="Snip, acid green, with shears, on the cutting floor"/><br/><b>Snip</b> · Simplifier · <i>acid</i><br/>Cuts dead code and needless abstraction while the tests stay green.<br/><sub>Shears · the cutting floor · sonnet</sub></td>
</tr>
<tr>
<td valign="top"><img src="assets/crabs/quill.svg" width="240" alt="Quill, sage, with a quill, in the scriptorium"/><br/><b>Quill</b> · Scribe · <i>sage</i><br/>Writes the README, changelog and PR words from what the code actually does.<br/><sub>Quill · the scriptorium · haiku</sub></td>
<td valign="top"><br/><b>Mutations</b><br/>Spines (Zapper, Pincer, Bulwark, Snip), glowing drool (Periscope, Clamp, Prodder), glowing eyes (Zapper) and a third eye (Mokus). Every shell has its own glow spots.</td>
</tr>
</table>

## Engines: run any crab on any model

Every crab runs on an **engine**, written `<harness>:<model>`:

| Harness | Example | How it runs |
|---|---|---|
| `claude` | `claude:opus`, `claude:sonnet`, `claude:haiku` | a Claude Code subagent on that model |
| `agy` | `agy:gemini-4-hydrogen-xhigh`, `agy:claude-sonnet-5-5-high` | the Antigravity CLI (Gemini and more) |
| `codex` | `codex:<model>` | `codex exec` (not tried yet) |
| `gemini` | `gemini:<model>` | the Gemini CLI (not tried yet) |

Pick a preset, then override any crab, in `~/.claude/mokus.json` (every project) or
`.claude/mokus.json` (this project, which wins):

```json
{
  "preset": "mixed",
  "engines": {
    "zapper": "agy:gemini-4-neon-xhigh",
    "glaze": "claude:opus"
  }
}
```

| Preset | Lineup |
|---|---|
| `claude` (default) | each crab's own model: Opus plans, Sonnet builds, Haiku scouts and writes |
| `mixed` | Opus plans, Sonnet builds, Gemini (via agy) scouts and reviews: two model families check each other |
| `gemini` | every crab on Gemini through agy; Mokus stays on your session |
| `budget` | Haiku crew with a Sonnet planner and reviewer |

`/roster` shows the lineup in effect. Crabs on an outside CLI work in a **throwaway clone** of your
repo with your uncommitted changes laid on top and no remote: they can read, run tests and edit
there, and the harness hands back their answer plus a diff that Mokus reads and applies. Your real
tree only changes through Mokus. (Set `"unattended": true` to let outside crabs work in the repo
directly.)

## How Mokus runs a job

```mermaid
flowchart TD
    T([your task]) --> S{size it}
    S -- one file --> D[do it / one crab]
    S -- unknown code --> P1[Periscope maps]
    P1 --> P2[Plotter slices]
    S -- several files --> P2
    P2 --> B[Clamp · Glaze · Zapper · Prodder<br/>in parallel, one owner per file]
    B --> R[Pincer reviews<br/>+ Bulwark on trust boundaries]
    R -- blockers --> B
    R -- clean --> F[Snip trims · Quill documents]
    F --> V([tests run · proof reported])
```

## What's inside

| Kind | Name | What it does |
|---|---|---|
| Skill | `/mokus <task>` | The leader: sizes the job, dispatches crabs, gates on review, reports proof |
| Skill | `/grind <task>` | Acceptance checks, then fix / rerun everything / review, up to 5 rounds |
| Skill | `/roster` | Prints the crew and the engine each crab runs on |
| Script | `skills/mokus/crew.py` | Resolves engines (`table`, `engine <crab>`) and runs a crab on agy, codex or gemini (`run <crab>`) |
| Subagents | `mokus:periscope` … `mokus:quill` | The ten crabs above, callable on their own |

```text
mokus/
├── .claude-plugin/      plugin.json, marketplace.json
├── skills/              mokus/ (+ crew.py engine harness), grind/, roster/
├── agents/              ten crabs, one .md each
├── assets/              banner.svg, crabs/*.svg
└── art/make_crabs.py    redraws every sprite
```

## Make it yours

- **Models:** pick engines in `mokus.json` (above), or change a crab's default `model:` in its
  frontmatter.
- **A new crab:** add `agents/<name>.md` with `name`, `description`, `tools`, `model`, then a row in
  `skills/mokus/SKILL.md` so Mokus knows when to call it.
- **The art:** every sprite is generated, low-res and lit from the top left. Edit `CREW` in
  `art/make_crabs.py` (hue, gear, mutations, backdrop) and run:

```bash
python3 art/make_crabs.py
```

## House rules the crew follows

- Builders edit only the files their slice owns; two crabs never share a file.
- Reviewers are read-only and report a failure scenario for every finding, or drop it.
- Crabs on outside CLIs work in a throwaway clone; Mokus reviews and applies their diffs.
- Nobody commits, pushes or merges unless you ask. The work stays in your working tree.

## Credits

Mokus is an unofficial, fan-made plugin. It is not affiliated with or endorsed by Anthropic. The crabs
are original pixel art drawn by `art/make_crabs.py`, a green, mutant homage to the little crab that
lives in Claude Code.

Made by [cGradying](https://github.com/cGradying). MIT licensed.
