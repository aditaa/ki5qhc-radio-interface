# SPDX-License-Identifier: GPL-3.0-or-later
"""Run from any directory. Use --xml after a KiCad netlist export."""
import csv,sys,re,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def rows(name):return list(csv.reader((root/name).open(encoding="utf8")))
pins={(r,i):n for r,i,n in rows('hardware/pins.csv') if i}
parts={a[0]:a for a in rows('hardware/parts.csv') if a[-1]=='False'}
bom=[ref for a in rows('order/A3-BOM.csv')[1:] for ref in a[1].split(',')]
cpl=rows('order/A3-CPL.csv')[1:]
assert len(bom)==len(cpl)==len(parts)==38 and set(bom)==set(parts)=={a[0] for a in cpl}
for r,x,y,z,a in cpl:
 row=parts[r]
 assert (float(x),float(y),z,int(a))==(float(row[4]),float(row[5])-73,'Top',int(row[6])%360)
with zipfile.ZipFile(root/'order/A3-Gerbers.zip') as z:
 assert z.testzip()==None and len(z.namelist())==9
 assert set(re.findall(r'%TO.C,([^*]+)',z.read('Radio-F_Paste.gtp').decode()))==set(parts)
pcb=(root/'hardware/Radio.kicad_pcb').read_text()
actual={}
for f in pcb.split('\n  (footprint "')[1:]:
 ref=re.search('fp_text reference "([^"]+)',f)[1]
 for pad in f.split('\n    (pad "')[1:]:
  i=pad.split('"')[0]
  if not i: continue
  net=re.search(r'\(net \d+ "([^"]+)"',pad.split('\n  )')[0])
  actual[ref,i]=net[1] if net else '-'
assert pins==actual,set(actual.items())^set(pins.items())
if '--xml' in sys.argv:
 tree=ET.parse(root/'build/test.xml')
 sch={(node.get('ref'),node.get('pin')):net.get('name').lstrip('/') for net in tree.findall('./nets/net') if not net.get('name').startswith('unconnected-') for node in net.findall('node')}
 expected={k:n for k,n in pins.items() if n!='-'}
 assert expected==sch,set(sch.items())^set(expected.items())
 print('KiCad schematic and PCB agree on',len(sch),'connected pins')
print('Verified',len(actual),'pads and',len(bom),'SMT placements')

