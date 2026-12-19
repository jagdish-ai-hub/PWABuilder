# Ridge Rally

A free, solo, endless hill-climbing driving game. One self-contained `index.html` (~110 KB, no
dependencies, no build needed to run) — just open it or host it anywhere.

- **Controls:** `→`/`D` gas · `←`/`A` brake & reverse · both also tilt the car in the air · `Esc` pause. Touch pedals appear on phones.
- **Gameplay:** endless procedural terrain that gets rougher with distance, fuel that drains, fuel cans & coins to grab,
  flip/air-time bonuses, and a Garage (engine, tires, tank, coin magnet) funded by your coins. Progress saves in `localStorage`.
- **Sound:** all synthesised in the browser (no audio files): a generative marimba loop that gets drums and bass once you start driving
  (and muffles when you crash or pause), a revving engine, wind, coin chimes that climb the scale on combos, landings, flips, low-fuel
  beeps and more. Audio starts after your first click/tap/key (browser rule). `M` or the speaker button cycles *sound + music → effects only → off*.
  `preview/sound-preview.mp3` is an offline-rendered 29 s demo of every sound.
- **Tech:** plain Canvas 2D + a tiny custom spring-suspension physics solver (fixed 120 Hz step), WebAudio-synthesised sound, no assets.

## Editing
`src/game.template.html` is the source; `python3 build.py` inlines the font (`src/fredoka.woff2`, OFL) to produce `index.html`.
Add `?debug` to the URL for test hooks (`window.__rr`).
