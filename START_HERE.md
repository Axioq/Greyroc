# Greyroc | Local development kit

Open this entire extracted folder in Codex on the M4 Mac mini. Work from the folder containing AGENTS.md. Keep personal credentials and unrelated repositories outside it. No purchase or developer account is needed for this design handoff.

## First session

Paste the following instruction into a local Codex chat.

> Read AGENTS.md and MASTER_PROMPT.md in this folder. Execute the first milestone now. Start with the local tool check, then build and test as far as possible. Follow the approval boundaries and show me how to play the result.

The full prompt is in MASTER_PROMPT.md. Leave the files together. If the engine is missing, Codex should present a specific tool request and keep working on independent tasks. VS Code is optional. Xcode comes into play for the iPhone build. Keep any already installed versions unless there is a concrete incompatibility.

## Before writing final art

Open concepts/Review.html locally in a browser. These are six layout studies with no external dependencies. Compare the same encounter in both orientations. They are separate from the game. Tell Codex what you could comfortably read and reach.

## How to judge the first build

Play once with no instructions. Can you tell who will hit you, for how much, and what interrupting them costs? At the shrine, do you hesitate? After a death, can you name something you kept and a different strategy you want to try? Write down the expedition seed and the moment you got confused.

## Later sessions

> Read AGENTS.md, docs/DECISIONS.md and docs/BACKLOG.md. Inspect the existing work, resume the first unfinished accepted task, verify it and update the handoff. Keep the current milestone boundaries.

All design references live under docs/. The dependency-free Python script in tools/ checks a few proposed rules. It is only a reference for the future engine tests. The starter kit contains no playable Godot build.
