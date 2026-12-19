# Acceptance cases

| Case | Expected result |
|---|---|
| First launch | Wanderer only, 100 HP, two flasks, no paid prompts |
| Intent | Enemy at 24 damage, Brace once, no other modifiers → 14 HP lost |
| Interrupt | Bash cancels a slam, unavailable next turn, ready the following turn |
| Targeting | Rear enemy locked until front dies. Dead foes take no turn |
| Recovery | At 78/100 one flask reaches 100. At full health no charge or AP consumed |
| Seed | 42 and 43 mirror paths. Same seed and choices replay identical offers |
| Detour | Direct arrival Storm 3, kiln route 4. First boss strike 16 vs 19 before guard |
| Death | After sentry only, bank 5 ash and 1 scrap, one death and one rebirth. Show first death once |
| Extraction | Same haul banks 20 ash and 2 scraps, no death or rebirth |
| Victory without rite | Direct win banks 60 ash and 6 scraps. No rebirth, finale locked |
| Victory with rite | Same payout exactly once. Rebirth increments, death count unchanged. Finale still requires region objectives |
| Gate | All objectives with zero rebirths fails. All objectives and one rebirth succeeds |
| Upgrade | Buy Heart once with 5 ash, next run starts 105/105. Never allow negative ash |
| Suspension | Force close after loot, midway through combat and after banking. Reload exact state. No reroll, duplicated reward or lost purchase |
| Fault injection | Interrupt between temporary save and promotion. Recover one valid snapshot with matching profile and expedition |
| Boundaries | No negative HP, duplicate commands, unintended extra turns or resource gain from an empty death |

Run the reference fixture script from the kit root with python3 tools/check_rules.py. Build equivalent headless tests inside game/ and record their exact executable and invocation in BACKLOG.md. Test phone safe areas at compact and tall sizes. Check text enlargement, interrupted taps, double taps, reduced motion, mute and resume offline. Report real device testing separately.
