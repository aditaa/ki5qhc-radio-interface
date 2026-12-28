#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-or-later
set -eu
cd "$(dirname "$0")/.."
mkdir -p build
cd build
g++ -O3 -std=c++17 ../tools/route.cpp -o router
python3 ../tools/layout.py
cmp pins.csv ../hardware/pins.csv
cmp parts.csv ../hardware/parts.csv
if grep -q 'Severity: error' report.txt; then exit 1; fi
grep 'Found 0 unconnected' report.txt

mkdir -p fab
kicad-cli pcb export gerbers -o fab/ -l F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,F.Paste,Edge.Cuts --subtract-soldermask Radio.kicad_pcb
kicad-cli pcb export drill -o fab/ --excellon-units mm --excellon-separate-th Radio.kicad_pcb
kicad-cli pcb export svg -o top.svg -l F.Silkscreen,Edge.Cuts,F.Mask --exclude-drawing-sheet --page-size-mode 2 Radio.kicad_pcb

