# SPDX-License-Identifier: GPL-3.0-or-later
"""Plot the A5 Gain board and check the quoted population."""
from pathlib import Path
import csv,os,subprocess,zipfile,re
import pcbnew as k
base=Path(__file__).resolve().parents[1]
os.chdir(base)
def run(*args):
 subprocess.run(['kicad-cli',*map(str,args)],check=True)
def save(path,rows):
 with open(path,'w',newline='') as f:csv.writer(f).writerows(rows)
report=Path("build/report.txt").read_text()
assert 'Severity: error' not in report and 'Found 0 unconnected pads' in report
assert not [l for l in report.splitlines() if l.startswith('[') and not l.startswith('[lib_footprint_issues]')]
rows={a[0]:a for a in csv.reader(open('hardware/parts.csv')) if a[-1]=='False' and a[0]!='R19'}
mpns={a['MPN']:a for a in csv.DictReader(open('hardware/catalog.csv'))}
assert {a[2] for a in rows.values()}==set(mpns)
mode='Gain'
d=Path('build')/mode
d.mkdir(parents=True,exist_ok=True)
out=Path('build/order')
out.mkdir(parents=True,exist_ok=True)
stem='A5-'+mode
parts=set(rows)
assert len(parts)==43 and 'U2' in parts and 'R19' not in parts
pcb=k.LoadBoard(os.path.abspath('hardware/Radio.kicad_pcb'))
assert all(not a.GetLayerSet().Contains(k.F_Paste) for a in pcb.FindFootprintByReference('R19').Pads())
fn=d/'Radio.kicad_pcb'
k.SaveBoard(os.path.abspath(fn),pcb)
run('pcb','export','gerbers','-o',str(d)+'/', '-l','F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,F.Paste,Edge.Cuts','--subtract-soldermask',fn)
run('pcb','export','drill','-o',str(d)+'/', '--excellon-units','mm','--excellon-separate-th',fn)
assert set(re.findall(r'%TO.C,([^*]+)',(d/'Radio-F_Paste.gtp').read_text()))==parts
bom=[['Comment','Designator','Footprint','LCSC Part #']]
cpl=[['Designator','Mid X (mm)','Mid Y (mm)','Layer','Rotation (deg)']]
for m,a in mpns.items():
 rr=[r for r,row in rows.items() if r in parts and row[2]==m]
 if not rr:continue
 fp={rows[r][3] for r in rr}
 assert len(fp)==1
 bom.append([a['Comment'],','.join(rr),fp.pop(),a['ID']])
# JLCPCB library zero angles relative to KiCad for the matched A5 parts.
# The viewer needed a clockwise quarter-turn for the ICs and a half-turn for Q1.
# Keep these offsets confined to the export, never rotate the PCB footprints.
jlc_offset={'C371347':-90,'C7377':-90,'C109227':-90,'C20526':180}
for r,v,m,fp,x,y,a,z,h in rows.values():
 angle=(int(a)+jlc_offset.get(mpns[m]['ID'],0))%360
 cpl.append([r,x,round(float(y)-73,4),z,angle])
save(out/(stem+'-BOM.csv'),bom)
save(out/(stem+'-CPL.csv'),cpl)
with zipfile.ZipFile(out/(stem+'-Gerbers.zip'),'w',zipfile.ZIP_DEFLATED) as z:
 for ext in ['F_Cu.gtl','B_Cu.gbl','F_Mask.gts','B_Mask.gbs','F_Silkscreen.gto','F_Paste.gtp','Edge_Cuts.gm1','PTH.drl','NPTH.drl']:
  path=d/('Radio-'+ext)
  z.write(path,path.name)
print(mode,len(bom)-1,'BOM lines',len(parts),'placements')
