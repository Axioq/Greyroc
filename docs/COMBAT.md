# Combat contract | provisional prototype values

Begin each player turn with 3 AP and zero guard. Select a skill and target to preview a change. Commit explicitly. Taking no action is legal via End Turn. Enemy order is shown and stable, ties by spawn index. Resolve living foes in displayed order. Death immediately ends participation. No retaliatory attack after a lethal blow. Display next-round intentions before input.

| Action | AP | Resolution |
|---|---:|---|
| Cut | 1 | 8 damage to a reachable target |
| Break | 2 | 18 damage, ignores armor |
| Bash | 1 | 4 damage and cancel one current interruptible windup |
| Brace | 1 | 10 guard until next player turn, once per turn |
| Flask | 1 | Spend one charge and restore 30 HP up to 100, once per turn |

Bash used on turn 1 is unavailable on turn 2 and ready on turn 3. Block Bash when there is no interruptible target. Cut, Break and Bash are melee. A living front enemy screens its rear ally. Killing the screen makes the rear target reachable immediately. Display intent even when screened. Damage after armor has a minimum of zero. Guard absorbs remaining damage first. Show projected HP with guard and overkill capped. A flask at full health costs nothing and does nothing.

## Enemy fixtures

- Sentry, 48 HP. Alternate a 12 hit and an interruptible 24 slam.
- Kiln, front guard 30 HP and rear chanter 20 HP. Guard hits for 9. Chanter cycles an interruptible 14 blast and a 10 heal to the most wounded living foe. Show the intended recipient. If dead, the heal fizzles.
- Bellkeeper, 112 HP. Cycle 16 strike, interruptible 32 bell and twin hits of 10. Below half HP, add 4 to the first hit of future damaging intents. Lock revealed numbers for this round. Clearly label any Storm adjustment.

## A test of skill

At 12 HP facing a 24 slam with Bash ready, two Cuts and a Bash deal 20 and avert the hit. Break plus Cut deals 26 but kills the player unless it ends the encounter. A visible HP bar should make that distinction obvious. No hidden rolls. Later forms may command summons, trigger companions automatically or fight alone.
