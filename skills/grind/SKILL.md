---
name: grind
description: Keep working on a task until every acceptance check passes and a reviewer signs off, looping through fix and verify instead of stopping at a first pass. Use when the user says "grind", "keep going until it's done", "don't stop", or "finish this".
argument-hint: "<task>"
---

# Grind

A relentless loop: work, verify, review, repeat until the evidence says done.

## 1. Write the checklist

Turn the task into acceptance checks, each one observable: a command that exits 0, a test name that
passes, a screen state you can screenshot. Show the list to the user in one block. Run every check
now and record which are already red; those are your work, and anything already red before you
started is noted as a baseline, not blamed on you.

## 2. Loop (at most 5 rounds)

Each round:

1. Pick the red checks. Fix them yourself, or with the crew for larger pieces (Clamp, Zapper,
   Prodder, Glaze), each on the engine `/mokus` describes.
2. Rerun **every** check, not just the ones you touched.
3. When all checks are green, send the diff to `mokus:pincer` (and `mokus:bulwark` for trust
   boundaries). Each blocker it finds becomes a new red check.

The loop ends when all checks are green and the reviewers report no blockers in the same round.

## 3. Report

A table of every check with its final result and the command that proves it, then the reviewer's
verdict. After round 5 with checks still red, stop and report each one with what you tried and what
you think blocks it.

The user stops a grind early by saying "stand down".
