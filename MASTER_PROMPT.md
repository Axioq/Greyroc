# Greyroc | First implementation assignment

Act as the lead engineer and gameplay designer for Greyroc, an original, commercial, iPhone-first, single-player roguelite. Build a playable miniature expedition on this Mac. Own implementation, debugging, tests and documentation. The owner directs the creative feel. Follow AGENTS.md throughout. Read docs/DECISIONS.md first. Then read the design, engineering, testing and milestone documents relevant to the work. Treat numerical examples as tunable.

## What the player should feel

I can read the enemy's next move. I can afford one more fight, probably. If I die I know what I risked, and my next life opens a different path. The fallen Greyroc returns a soul to a chosen form through ash. The place I return to remembers me. Make those statements observable during the first playtest.

## Do the work in this order

1. Inspect the project directory, existing changes, available Godot 4 standard editor/CLI and Apple toolchain. Record actual versions or absence. Use the installed standard library and original placeholders. Consult me before adding tools, packages, plugins, purchased or external assets. If Godot is unavailable, ask once, continue preparing the GDScript source, scenes, data and tests, and label unrun checks. Avoid a second game implementation.
2. Build a small Godot 4 GDScript project in game/. Make a runnable path from a tappable sanctuary to a seeded hex map and a single deterministic encounter. Use one Wanderer, one enemy and four abilities first. The player must be able to predict damage before committing. Separate rules from presentation.
3. Finish the complete loop in docs/ROADMAP.md M1. Add one meaningful route fork, Storm thresholds, a loot choice, a feather interaction, healing pressure, retreat, death and a boss. Implement safe save/resume and one persistent purchase with visible effect. No developer console should be required to play.
4. Exercise the four endings in docs/TESTING.md, with both ordinary play and fixed fixtures where appropriate. Run tests after each working increment. Use a real engine run when available. Check short and tall iPhone layouts, including text and touch targets. Keep the alternate orientation as a layout study until reviewed.
5. Iterate within scope until acceptance checks pass or there is a concrete blocker. Keep docs/BACKLOG.md current. Record choices that could affect future design in docs/DECISIONS.md. Stop at the playable milestone for a feel review before producing high-cost art, new regions or live commerce.

## Handoff

Give the exact project path and launch steps, checks run and outcomes, untested platforms and known issues. Include a seed and a short playtest route. Explain one balancing tradeoff you made. Ask at most two high-impact questions about what the player experienced. If blocked, explain what remains and the smallest approval needed. Do not claim iPhone validation based on a desktop window.

Success means the owner can play, lose, reinvest, choose a different route and finish the miniature expedition. A full campaign clear remains gated behind rebirth in the later campaign.
