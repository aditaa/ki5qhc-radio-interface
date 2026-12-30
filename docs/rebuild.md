# Verify A5 Gain

Run these commands from the repository root. The checksum manifest covers the distributed files except the manifest itself.

```sh
sha256sum -c SHA256SUMS
python3 tools/check.py
```

The Python check compares the PCB pin table, component numbers, BOM, placements and paste openings. It also checks the five-board LCSC order against the hand BOM. The expected totals are 24 factory part lines, 43 placements and 145 solder joints per board. R19 is excluded.

## Rebuild the manufacturing files

Use Linux with KiCad 7.0.11, its matching standard footprints and Python pcbnew module, Python 3.10 or later, g++ with C++17 support and Poppler. Set KICAD7_FOOTPRINT_DIR to your actual footprint installation.

```sh
export KICAD7_FOOTPRINT_DIR=/usr/share/kicad/footprints
sh tools/rebuild.sh
```

The script regenerates the layout under the ignored build directory, checks design rules and compares geometry with the stored PCB. It checks that pads and tracks stay out of the 4 mm gap between ground zones and that no net crosses between sides. It exports a schematic netlist, checks SMT values and 151 connected pins and compares the new manufacturing layers with [the supplied order files](../order/), ignoring timestamp lines. The original verification matched 614 geometry records with zero DRC violations, footprint errors or unconnected pads. Hardware testing is [pending](test.md).

## Edit the design

Open [Radio.kicad_pro](../hardware/Radio.kicad_pro) in KiCad. The project library is under [hardware/A5.pretty](../hardware/A5.pretty/). The PCB generator in [layout.py](../tools/layout.py) and [router](../tools/route.cpp) determine the generated geometry. A manual board edit must be reflected in the generator to pass the rebuild check.

The [schematic generator](../tools/schematic.py) rewrites the pin-level schematic from the design tables. The [footprint exporter](../tools/footprints.py) rewrites the project footprints and library table from the stored PCB. Run these only when intentionally refreshing those sources. The schematic and board share source data, so matching nets alone cannot establish the circuit's correctness.

Run `python3 tools/cost.py` to update the estimate tables and calculator from the supplied quote and parts snapshots. Review the resulting diff before updating checksums.
