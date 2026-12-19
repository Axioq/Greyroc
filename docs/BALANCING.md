# Balancing notebook

Treat all numbers as hypotheses. Start by verifying choices, then tune difficulty. Never tie accuracy or damage to an unseen roll.

1. Play seeds 42 and 43 with basic attacks, then with interrupt timing. Keep a record of HP lost, wasted guard, actions, route, healing and how the last hit occurred.
2. Compare the two routes with the same equipment and seed. Is the ring worth the extra Storm and attrition? If one choice always dominates, change one value and replay.
3. Compare runs before and after the Heart node. Improvement should be visible. The player should still benefit from reading the bell windup.
4. If winning requires grinding, test a skilled unupgraded player on the regional boss. The boss should be winnable. The later campaign gate is narrative.
5. Once the engine loop works, run a headless Godot simulation over 100 seeds with aggressive, guarded and extraction-focused policies. Export local CSV for Python analysis. Keep actual battle logic in GDScript. Use deterministic tie breaking. Verify any anomalous run with replay.

Suggested columns: seed, build_revision, policy, max_hp, route, encounter, turns, hp_lost, charges_used, storm, banked_ash, outcome. Never collect real player data in the prototype.

tools/check_rules.py checks the agreed examples only. Running it does not establish gameplay balance. Compare actual engine results against the same fixtures.
