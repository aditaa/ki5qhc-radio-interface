# Reproduce the A3 release

Use Linux and KiCad 7.0.11 with matching footprint libraries and Python pcbnew bindings, Python 3.10+ and g++ with C++17. Set KICAD7_FOOTPRINT_DIR if the libraries are outside /usr/share/kicad/footprints. No external service is required to validate an extracted release.

From the repository root run

    sha256sum -c SHA256SUMS
    python3 tools/check.py
    sh tools/rebuild.sh
    python3 tools/geometry.py
    kicad-cli sch export netlist --format kicadxml -o build/test.xml hardware/Radio.kicad_sch
    python3 tools/check.py --xml
    python3 tools/pack.py

The generator writes the PCB and Gerbers in build/. The packer writes build/order/. It never overwrites the checked-in vendor files. KiCad may reorder drawing commands, identifiers and timestamps. Use the frozen order directory for repeat orders. The geometry check compares tracks, vias, drawing outline, pad geometry and part locations. It does not compare every filled zone or legend stroke. KiCad may warn that the library table lacks footprint libraries on a clean machine. The footprints are embedded. The local transformer footprint comes from tools/layout.py.

The schematic is a compact pin-level diagram with passive pin symbols, generated from the same connection tables. Equivalent net names connect. G and RG are separate. The XML check verifies connected pins, not electrical performance. The board and schematic were generated separately. If switching to a schematic-driven workflow, work on a copy and re-link by reference, retaining mounting holes and fiducials.

For changes, edit tools/layout.py and the router if needed. The comparison with the frozen parts and pin tables will stop a modified build. Review changes before adopting new tables and regenerating the matching schematic with python3 tools/schematic.py. That command overwrites hardware/Radio.kicad_sch. Export the circuit PDF with kicad-cli sch export pdf -o docs/Circuit.pdf hardware/Radio.kicad_sch. Update component counts and the order BOM for any design changes. Review DRC, assembly orientations, reference numbers, plot files and supplier substitutions. Publish changes with new revision identifiers and corresponding source. Keep original releases intact.

A3 changes the prototype USB lead to a right-angle Type-B shell with two mounting tabs, moves the top edge and regenerates the placements. It specifies an off-board Mini-DIN socket for detachable radio wiring. The four conductors are soldered to J2. Port fit, case design, EMC, radio operation and cable compatibility still need physical validation.
