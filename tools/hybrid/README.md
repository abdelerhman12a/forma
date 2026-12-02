# forma hybrid pipeline (local additions, not upstream)
forma builds geometry; three.js adds textures, lights and shadows.

1. `python3 examples/gen_kiosk.py` writes examples/kiosk.forma + kiosk.parts.json
2. `node tools/hybrid/export_parts.mjs examples/kiosk.forma examples/kiosk.parts.json tools/hybrid/kiosk` (one GLB per part, 0.2 s; union of many parts is very slow)
3. `cd tools/hybrid && npm i && python3 -m http.server`, open `viewer2.html?dir=kiosk&kiosk=1` (add tex/ from ambientCG: Concrete034, WoodFloor051, Fabric030, CC0)
Forma GLBs are Y-up. Headless render: `render.sh` or google-chrome --headless --screenshot.
