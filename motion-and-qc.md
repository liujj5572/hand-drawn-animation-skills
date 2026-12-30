# Organic motion and quality gates

## Plan before rendering
Use a small action chart with times and explicit events: reach forepaw → plant → pull head and shoulder → delay body elongation → hips drag → rear settles → tail lags. Assign individual stance and swing intervals to near fore, far fore, near hind and far hind. For planted landmarks, keep position relative to the stage until release. Avoid a regular jaunty alternating gait when the intention is exhausted, soft crawling. Keep support geometry plausible and upper contour compression independent of ground-edge movement.

For ink deformation, model anatomically meaningful local landmarks. Interpolate their displacements continuously, with easing; do not use global translation as the sole motion. Preserve face identity, local proportions and the four paw chains. Use a correspondence-preserving inverse warp (e.g. thin-plate spline) to sample ink from the original drawing. Too many nearly coincident controls with conflicting motion produce folds: merge controls, diminish stretch or insert breakdown poses. Never call a positive coarse-grid Jacobian proof of invertibility between all samples; inspect finer sampling and imagery around high-curvature outlines.

## Quality gate table
| Gate | Check | Corrective action |
| --- | --- | --- |
| Art | At final display size, recognizable cat with believable weight and intentional ink strokes | Redraw silhouette/key art before motion |
| Anatomy | Count four distinguishable paw chains when required, face/body consistent across poses | Re-stage camera, redraw occlusions, hold identity |
| Stance | Coordinates of each planted control fixed; image visually stays on ground | Correct phase timing or contact controls |
| Flow | Shoulder precedes spine and hips; local silhouette changes across frames | Add delayed deformation/breakdowns; remove rigid slides |
| Warp | Sample Jacobian determinant; reject non-positive regions; eye and limb outlines stable | Reduce displacement, adjust/merge controls, subdivide |
| Silhouette | Width/height and area change plausibly; sequential images reveal no flashes, jumps, folding or clipped limbs | Add intermediate drawings or reblock shot |
| Playback | Decode exported media, check actual duration/FPS/safe crop and real-speed motion | Fix render/export before delivery |
| Narrative | Silent preview reads cause→response; background not distracting | Simplify stage and clarify action |

## Runnable teaching example
The included original procedural contour, entirely drawn in code, has four explicitly separated paw groups. It uses independent stance/reach curves and a delayed shoulder/spine/hip/tail wave. Run the example's checks: verify sampled Jacobians, stance-control drift, centroid travel plus non-rigid width change, ink-coverage ratio and GIF decode. The numerical thresholds are specific to this short example, not universal quality standards. Check visible feet and linework visually too. This is **digitally interpolated ink**, not individually hand-drawn cels and not a finished professional animation.

## Further study
- [Krita animation workflow](https://docs.krita.org/en/user_manual/animation.html)
- [Blender Grease Pencil animation](https://docs.blender.org/manual/en/5.0/grease_pencil/animation/introduction.html)
- [Animation Mentor quadruped walk](https://www.animationmentor.com/blog/tutorial-how-to-animate-a-quadruped-walk-cycle/)
- [Animation Mentor squash and stretch](https://www.animationmentor.com/blog/squash-and-stretch-the-12-basic-principles-of-animation/)
