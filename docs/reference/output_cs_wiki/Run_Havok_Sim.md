---
id: run-havok-sim
title: Run Havok Sim
source_url: https://ck.uesp.net/wiki/Run_Havok_Sim
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: update-lighting-and-effects
  text: Update Lighting and Effects
---

Toggles Havok physics, lighting, and vfx simulation in the Render window.

Some notes and tips:

- If you want the lighting and vfx simulations, but not the physics simulation (because you don't want objects to accidentally settle, etc.), use [[update-lighting-and-effects|Update Lighting and Effects]] instead.
- The physics simulation will only run on the objects that are currently selected; everything else will be frozen.
- Objects marked 'Don't Havok Settle' on their reference will not be simulated.
- Actors marked 'Starts Dead' will be simulated (ragdoll).
  - If you Alt-Drag on a joint (such as a corpse's wrist), you can move that joint to fine-tune the position of the corpse. Note that the corpse will still re-settle in game, so you may not be able to achieve a very specific pose.

