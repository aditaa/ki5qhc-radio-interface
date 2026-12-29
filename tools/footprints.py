# SPDX-License-Identifier: GPL-3.0-or-later
"""Export the project pad patterns in KiCad 7 format."""
from pathlib import Path
import pcbnew as k
root=Path(__file__).resolve().parents[1]
d=root/'hardware'
lib=d/'A5.pretty'
lib.mkdir(exist_ok=True)
board=k.LoadBoard(str(d/'Radio.kicad_pcb'))
libraries=set()
for f in board.GetFootprints():
 name=str(f.GetFPID().GetLibNickname())
 libraries.add(name)
 if name=='A5' and f.GetReference()!='T2':
  f.SetPosition(k.VECTOR2I(0,0)); f.SetOrientationDegrees(0)
  f.SetReference("REF**");f.SetValue(str(f.GetFPID().GetLibItemName()))
  for a in f.Pads():a.SetNetCode(0)
  k.FootprintSave(str(lib),f)
table='(fp_lib_table\n'
for name in sorted(libraries):
 uri=('${KIPRJMOD}' if name=='A5' else '${KICAD7_FOOTPRINT_DIR}')+'/'+name+'.pretty'
 table+=f'  (lib (name "{name}")(type "KiCad")(uri "{uri}")(options "")(descr ""))\n'
(d/'fp-lib-table').write_text(table+')\n')
