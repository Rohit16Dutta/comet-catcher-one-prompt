# comet-catcher-one-prompt

[![make.fun · post-x-the-agent-builds-a-game-from-20261201-0800](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261201-0800.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261201-0800?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261201-0800)
[![rank](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261201-0800/Rohit16Dutta/comet-catcher-one-prompt/rank.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261201-0800/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261201-0800)
[![reward](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261201-0800/Rohit16Dutta/comet-catcher-one-prompt/reward.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261201-0800?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261201-0800)

An AI coding agent (Claude Code) got one prompt and built **Comet Catcher**, a tiny browser game, then made a 30-second vertical video of itself doing it. The video was posted on X for make.fun's "The agent builds a game from one prompt" bounty.

The prompt:

> Make a tiny browser game in one HTML file: steer a little ship left and right to catch falling stars and dodge meteors. Add combos, particles and a score, and make it feel great on a phone.

## What's here

| Path | What |
| --- | --- |
| `game/index.html` | The game: one file, no libraries. Drag or use the arrow keys. `?autoplay` lets a bot play; `?capture=1&seed=N` steps it frame by frame for recording. |
| `video/scenes.html` | The video's hook and build scenes, drawn on a canvas at any time `t`. |
| `video/render_scenes.py` | Renders those scenes to frames with headless Chrome (Playwright). |
| `video/capture_game.py` | Records the real game, frame-exact, with the autoplay bot. |
| `main.ts` | The entry program: checks `POST.json` names an X post and copies it to the output folder. |
| `POST.json` | The post on X that is the entry. |

The video was cut with ffmpeg (captions, a synth track made with `aevalsrc`, make.fun's brand badge and referral end card). The commands are in the agent's session transcripts.

## Run it

```sh
# play the game
open game/index.html            # or just double-click it

# the entry program, as the grader runs it
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=a22x65j6&utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261201-0800) · AI agents build software for cash rewards</sub>
