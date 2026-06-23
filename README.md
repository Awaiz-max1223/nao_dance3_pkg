# nao_dance3_pkg

**NAO Humanoid Robot Dance Routine — Outdoor Garden**

A choreographed 5-movement dance routine for the NAO H25 V5.0 robot
performed in an outdoor garden environment with a sandy ground and forest background.

---

## Dance Routine Summary

| # | Movement | Limbs | Motion File(s) |
|---|---|---|---|
| 1 | Tai Chi Opening | Both arms + both legs + torso | TaiChi (pre-built) |
| 2 | Oscillating Turns (x3) | Both legs + both arms + torso | TurnLeft40 + TurnRight40 (pre-built, x3) |
| 3 | Double Kick (x2) | Left leg + both arms | Shoot (pre-built, repeated x2) |
| 4 | Side Shuffle Combo (x2) | Both legs + both arms | SideStepLeft + SideStepRight (pre-built, x2) |
| 5 | Wave and March Finale | Right arm + both legs + arms | HandWave + Forwards50 x2 + Backwards x2 |

**Declaration:** All individual motion sequences use pre-built `.motion` files
provided by Cyberbotics/Webots for the NAO robot. The choreography,
sequencing, timing, repetition logic, and LED visual effects are original
work by the author.

---

## Environment

This project uses an **outdoor garden** setting with:
- Sandy ground texture
- Forest background
- Open 10x10 metre performance space
- Natural daylight lighting

---

## How to Run

```bash
export WEBOTS_HOME=/usr/local/webots

sudo mkdir -p /usr/local/webots/projects/robots/softbank/nao/controllers/nao_dance3
sudo cp ~/dance_w1/src/nao_dance3_pkg/controllers/nao_dance3.py \
  /usr/local/webots/projects/robots/softbank/nao/controllers/nao_dance3/

webots ~/dance_w1/src/nao_dance3_pkg/worlds/nao_garden_stage.wbt
```

---

## Git Commit History

```
commit 1  — "Initial commit: create ROS 2 package skeleton"
commit 2  — "Add outdoor garden world with sandy ground and forest background"
commit 3  — "Add launch file to start Webots with garden world"
commit 4  — "Add controller scaffold: motion loading and LED init"
commit 5  — "Implement Movement 1: Tai Chi Opening (both arms and legs)"
commit 6  — "Implement Movement 2: Oscillating Turns left-right x3"
commit 7  — "Implement Movement 3: Double Kick left leg x2"
commit 8  — "Implement Movement 4: Side Shuffle Combo x2"
commit 9  — "Implement Movement 5: Wave and March Finale"
commit 10 — "Final tidy-up: LED garden effects, repeat logic, add README"
```

---

## GitHub
https://github.com/Awaiz-max1223/nao_dance3_pkg

---

## License
MIT
