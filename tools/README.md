# Verify or rebuild A5 Gain

From the repository root, run these checks with Python 3.10 or later.

```sh
sha256sum -c SHA256SUMS
python3 tools/check.py
```

The checks cover board pins, part numbers, rotations, paste openings and the five-board hand order. Expect 24 BOM lines, 43 placements and 145 paste flashes.

## Full rebuild

Use Linux with KiCad 7.0.11, matching footprints and Python pcbnew, g++ (C++17) and Poppler. Adjust the footprint path as needed.

```sh
export KICAD7_FOOTPRINT_DIR=/usr/share/kicad/footprints
sh tools/rebuild.sh
```

The script writes to `build/`, checks DRC, geometry, the 4 mm isolation gap and schematic connectivity, then compares the generated BOM, CPL and fabrication layers with [order/](../order/). Only layer timestamps are ignored.

Open [Radio.kicad_pro](../hardware/Radio.kicad_pro) in KiCad to inspect the design. Keep board changes in sync with [layout.py](layout.py) and [route.cpp](route.cpp). [schematic.py](schematic.py) overwrites the schematic from the design tables. [footprints.py](footprints.py) replaces the project footprints and library table from the PCB. Run those two exporters only when intentionally updating the source files.
