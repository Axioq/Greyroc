"""Independent acceptance examples, not the game's runtime."""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Profile:
    ash: int = 0
    scraps: int = 0
    deaths: int = 0
    lives_completed: int = 0
    settled: int = 0
    pending: int = 0

def settle(p, run, outcome, ash, scraps):
    if run <= p.settled:
        return p
    assert outcome in ("death", "extract", "win") and not p.pending
    dead = int(outcome == "death")
    return Profile(p.ash + (ash // 4 if dead else ash),
                   p.scraps + (scraps // 2 if dead else scraps),
                   p.deaths + dead, p.lives_completed + dead, run,
                   run if outcome == "win" else 0)

def rite(p, run):
    if not run or p.pending != run:
        return p
    return replace(p, pending=0, lives_completed=p.lives_completed+1)

def finale(p, objectives):
    return objectives and p.lives_completed > 0

if __name__ == "__main__":
    blank = Profile()
    death = settle(blank, 1, "death", 20, 2)
    assert death == Profile(5,1,1,1,1)
    assert settle(death,1,"death",20,2) == death
    assert settle(death,2,"death",3,1) == Profile(5,1,2,2,2)
    assert settle(blank,1,"extract",20,2) == Profile(20,2,0,0,1)
    win = settle(blank,1,"win",60,6)
    assert not finale(win,True)
    reborn = rite(win,1)
    assert reborn == Profile(60,6,0,1,1)
    assert rite(reborn,1) == reborn
    assert settle(reborn,1,"win",60,6) == reborn
    assert finale(death,True) and finale(reborn,True) and not finale(reborn,False)
    print("PASS: payout, rounding, replay, extraction, rite and campaign gate")

