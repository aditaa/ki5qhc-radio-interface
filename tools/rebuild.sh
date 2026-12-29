#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-or-later
set -eu
cd "$(dirname "$0")/.."
mkdir -p build
cp hardware/fp-lib-table build/
cp -r hardware/A5.pretty build/
(
 cd build
 g++ -O3 -std=c++17 ../tools/route.cpp -o router
 python3 ../tools/layout.py
 cmp pins.csv ../hardware/pins.csv
 cmp parts.csv ../hardware/parts.csv
 grep 'Found 0 DRC violations' report.txt
 grep 'Found 0 unconnected pads' report.txt
 grep 'Found 0 Footprint errors' report.txt
)
python3 tools/geometry.py
kicad-cli sch export netlist --format kicadxml -o build/test.xml hardware/Radio.kicad_sch
kicad-cli sch export pdf -o build/Circuit.pdf hardware/Radio.kicad_sch
kicad-cli pcb export pdf --black-and-white -o build/Top.pdf -l F.Silkscreen,F.Mask,Edge.Cuts hardware/Radio.kicad_pcb
pdftoppm -r 508 -W 1802 -H 1462 -png -singlefile build/Top.pdf build/Top
python3 tools/pack.py
env -u LD_LIBRARY_PATH python3 tools/check.py --xml --rebuild

