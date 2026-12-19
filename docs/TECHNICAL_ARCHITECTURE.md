# Local implementation

Use a Godot 4 standard GDScript project under game/. No dependencies required by design. Keep planning files outside engine imports. Add local ignore rules for generated caches and private signing files. Keep generated iOS exports separate. Test on the Mac first. Preserve clean separation for later distribution without building platform abstractions prematurely.

## Suggested boundaries

- domain/ holds Profile, Expedition, Battle, Commands and Settlement. Plain data and pure rules, no scene references. UI dispatches an intent. A transition returns candidate state and events. Preview uses a copy. Resolve commits the same candidate exactly once.
- content/ holds stable IDs and validated enemy, gear and skill data. Reject dangling references before starting. Never key saves by display labels.
- ui/ holds Roost, Map, Battle, Loot and Summary. Views observe state. Animations consume events and can be skipped. Prevent taps behind dialogs and duplicate input during commit.
- storage/ serializes one versioned envelope containing profile, active expedition, generation counter and last outcome. Retain a known-good backup. Write and validate a temporary file before promotion. Recover the latest valid generation. Keep incompatible saves intact and report the problem.
- tests/ runs deterministic domain fixtures with a lightweight built-in runner. No new testing plugin needed.

## Recovery protocol

Allocate a persistent monotonic expedition ID on departure. Persist the selected offer, action revision, map, HP, cooldowns, feather counters, current intentions, seed and random state. One settlement transition banks rewards, updates flags, records the settled ID and replaces the active expedition with a summary. Reject commands addressed to an old run or revision. A rite consumes a pending victory choice once. The resulting persisted state precedes any animation. A failed write keeps the last good state and offers retry. Persist on committed actions and lifecycle suspension. Do not depend on a quit signal.

Never store a purchase unlock as an ordinary editable gameplay flag. Keep M1 offline with no commerce code.
