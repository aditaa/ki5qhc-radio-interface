# SPDX-License-Identifier: GPL-3.0-or-later
"""Package a verified A3 rebuild in build/order without overwriting released files."""
from pathlib import Path
import zipfile,csv,re,shutil
root=Path(__file__).resolve().parents[1]
build=root/'build'
out=build/'order'
out.mkdir(exist_ok=True)
report=(build/'report.txt').read_text()
assert 'Severity: error' not in report and 'Found 0 unconnected' in report
rows=[a for a in csv.reader((build/'parts.csv').open()) if a[-1]=='False']
refs={a[0] for a in rows}
bom=root/'order/A3-BOM.csv'
items=[x for row in csv.DictReader(bom.open()) for x in row['Designator'].split(',')]
assert len(refs)==len(items)==38 and refs==set(items)
assert set(re.findall(r'%TO.C,([^*]+)',(build/'fab/Radio-F_Paste.gtp').read_text()))==refs
shutil.copyfile(bom,out/bom.name)
with (out/'A3-CPL.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['Designator','Mid X (mm)','Mid Y (mm)','Layer','Rotation (deg)'])
 for r,v,m,fp,x,y,a,z,h in rows:w.writerow([r,x,round(float(y)-73,4),z,int(a)%360])
with zipfile.ZipFile(out/'A3-Gerbers.zip','w',zipfile.ZIP_DEFLATED) as z:
 for file in ['F_Cu.gtl','B_Cu.gbl','F_Mask.gts','B_Mask.gbs','F_Silkscreen.gto','F_Paste.gtp','Edge_Cuts.gm1','PTH.drl','NPTH.drl']:
  path=build/'fab'/('Radio-'+file)
  z.write(path,path.name)
print('Prepared',out)
