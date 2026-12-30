# Hand-drawn Animation Studio 1.1 | 手绘动画技能

A free, reusable Agent Skill for black-and-white ink illustration, gesture sketching, and continuous 2D animation. V1.1 focuses on credible ordinary-cat anatomy, contact, ink linework and soft, flowing motion. A skill is instructions and an optional runnable example, not an animation generation model.

## Download / 下载

Download [the complete V1.1 standalone package](hand-drawn-animation-skills-v1.1.zip), then extract it; the archive contains the integrated skill, reference files, runnable example, tests and modules. Alternatively, use GitHub **Code → Download ZIP** for the public repository, which carries a flat copy of the integrated skill and example. To install in Codex-compatible applications, copy the folder under the supported skills directory (usually `$CODEX_HOME/skills/hand-drawn-animation-skills` or `~/.codex/skills/hand-drawn-animation-skills`) or use the application's supported skill-import workflow. The three smaller modular skills are also available in `animation-studio-modules.zip`.

## Original runnable demo / 原创示例

No reference photos, model calls, paid credits, audio, or copyrighted assets are needed. Python 3.10+ works on Windows, macOS and Linux.

```sh
python -m pip install -r requirements.txt
python organic_crawl.py --out crawl-output
python organic_crawl.py --check-only
```

(When using the complete standalone archive rather than the flat repository, use `python scripts/organic_crawl.py` instead.)

The demo creates a four-paw, low-energy crawling cat using original procedural ink paths and a continuously warped mesh. Outputs: `crawl.gif`, `contact.png`, `key.png` and `quality.json`. Inspect the contact sheet and watch the GIF; numeric checks do not certify art quality. This example is interpolated digital ink, not individually drawn cels.

Example brief: “On white paper, draw a normal-looking sleepy cat in expressive black ink. Give each paw an independent stance and reach. Move the shoulder first; let the spine and hips follow softly while the belly stays low. Make a silent continuous-motion test, then inspect the silhouettes and paw contacts.”

## Modules
- **ink-line-drawing** — deliberate lines, silhouette, recognizable character design
- **gesture-sketching** — anatomy, low-energy body language, believable contact
- **traditional-2d-animation** — timed action, deformation, redraw/interpolation, review and export

See [CHANGELOG.md](CHANGELOG.md) and [LICENSE](LICENSE). External learning links remain subject to their own terms. Code and original written guidance are MIT-licensed, with no endorsement or warranty. The workflow cannot guarantee artistic results or commercial success.

## Support the project / 自愿支持

The V1.1 skill and its source remain free and MIT-licensed. If you find the project useful, you can voluntarily support future independent animation research and development via [小豆动画实验室 · 爱发电 / Afdian](https://afdian.com/a/xiaodouanimation). Sponsorship is optional; no payment is required to use or download the free skill.
