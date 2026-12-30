---
name: hand-drawn-animation-skills
description: Create original expressive ink drawings, gesture studies, and continuous 2D animated scenes with credible anatomy, contact, organic deformation and stroke reveals. Use for 墨线简笔画、动态速写、逐帧手绘动画、流体猫 and silent pencil tests. Not for photo slideshows or rigid clip-art movement.
---

# Hand-drawn Animation Studio 1.1 | 手绘动画工作室

Choose traditional redraw, an original code-native shape renderer, or a hybrid drawing workflow based on the intended style and available tools. This skill is guidance and a tested digital-motion example, not a model that guarantees professional art.

## 1. Lock the drawing before animating

- Establish one visual premise and one action. For a normal cat, start from observable feline proportions: skull/neck, scapula/chest, spine, pelvis, four limb chains and tail. A liquid pose can exaggerate length or compression while retaining these structures. A bean-shaped mascot is appropriate only if actually requested.
- For a grounded, comic ordinary cat, pursue purposeful line economy, tapered ends, unequal line widths, asymmetry and believable weight. Avoid children's sticker geometry, noisy random hatching, decorative backgrounds, anthropomorphic paws and gratuitously cute proportions.
- Sketch three contrasting silhouettes with the same head, ear, limb and body proportions. Select a key drawing at final viewing size before animation. If four paws must be visible, choose an oblique staging angle and identify each near/far fore/hind paw separately. Overlap is normal in drawing, but do not silently delete a required limb.
- For stroke reveals, draw ordered paths by cumulative arc length with persistent ink. A fade, wipe or moving pre-rendered sticker is not a pen drawing.

For practical line studies read [ink-and-gesture.md](ink-and-gesture.md).

## 2. Plan movement through contact and intent

- Storyboard the causal beat. Isolate the movement in a silent pencil test with a stationary stage. Make the joke readable in staging, acting and physical timing before adding text/audio.
- Identify support, swing and weight transfer. During stance a planted paw is fixed in world space; during swing it may reach/lift, settle and compress as weight transfers. Track all four paws when legibility is required.
- For a low-energy crawl, not a conventional walk: lower the head/chest, keep belly near the floor, extend a forepaw with minimal lift, pull shoulders ahead, lag spine/abdomen then hips, finally drag the hindquarters and tail. Squash the upper contour locally without lifting the whole belly. Delay successive peaks; recover after the rear catches up. Preserve face position and character identity.
- Use matched paths with coherent topology, redraw breakdowns, or anchored mesh deformation as appropriate. Never substitute a rigid moving picture, alternating stills or global wobble for organic motion.

For motion planning, checks and failure recovery read [motion-and-qc.md](motion-and-qc.md). For a self-contained, original ink key with four independent contacts and a tested inverse mesh, run [organic_crawl.py](organic_crawl.py). The demo teaches mechanics, not artist-level drawing.

## 3. Review before releasing

1. Inspect clean key art, silhouette, anatomy and limb visibility; get approval if style is unresolved.
2. Inspect the silent motion test at real frame rate and sequential contact sheets. Reject teleporting, flickering, rigid translation, floating stance, doubled contours, deformed faces or vanishing limbs. For deformation-based methods, inspect the visible silhouette and sample mesh Jacobians and stance drift; passing numerical checks does not establish anatomical or artistic quality.
3. Keep captions/audio and background restrained and subordinate to the action. Use only original or authorized music when the user requests sound. Respect costs.
4. Decode the exported video or GIF, check dimensions, duration, safe margins and visible continuity. Report limitations honestly: interpolated digital ink and separately drawn animation cels are different techniques; export FPS does not count individual original drawings.
