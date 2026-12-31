# SPDX-License-Identifier: GPL-3.0-or-later
"""Check frozen design, Gain BOM, picks, paste, drill and routing layers."""
import csv,sys,re,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[1]
def rows(name):
 with (root/name).open(encoding="utf8") as f:return list(csv.reader(f))
pins={(r,i):n for r,i,n in rows('hardware/pins.csv') if i}
parts={a[0]:a for a in rows('hardware/parts.csv') if a[-1]=='False' and a[0]!='R19'}
catalog={a[0]:a for a in rows('hardware/catalog.csv')[1:]}
pcb=(root/'hardware/Radio.kicad_pcb').read_text()
actual={}
values={}
for f in pcb.split('\n  (footprint "')[1:]:
 ref=re.search('fp_text reference "([^"]+)',f)[1]
 if ref in parts:
  values[ref]=re.search('fp_text value "([^"]+)',f)[1]
  assert values[ref]==parts[ref][1] and f.split('"')[0].split(':')[-1]==parts[ref][3],ref
 for pad in f.split('\n    (pad "')[1:]:
  i=pad.split('"')[0]
  if not i:continue
  net=re.search(r'\(net \d+ "([^"]+)"',pad.split('\n  )')[0])
  n=net[1] if net else '-'
  assert actual.get((ref,i),n)==n
  actual[ref,i]=n
assert pins==actual,set(actual.items())^set(pins.items())
for r,keys,names in [
 ('T1','1346','RXHI G RXRET RXAC'),('T2','1346','TXAC G RG TXHI'),
 ('U3','1234','AN K RG OC'),('J1','12345','5V DM DP G G'),
 ('J2','123456789','TXOUT RG PTT - RXIN - - - -'),('J5','123456','TXOUT RG PTT - RXIN -'),
 ('R19','12','LEFT OUT'),('C13','12','OUT BUF'),('R7','12','BUF TXAC'),('JP4','12','OC PTT')]:
 assert [pins[r,i] for i in keys]==names.split(),r
assert pins['U1','13']=='KEY' and pins['U1','30']=='LEFT'
expected={k:n for k,n in pins.items() if n!='-'}
print('PCB agrees with',len(actual),'numbered pin records')
if '--xml' in sys.argv:
 tree=ET.parse(root/'build/test.xml')
 components={c.get('ref'):c.findtext('value') for c in tree.findall('./components/comp')}
 for ref,val in values.items():assert components.get(ref)==val,ref
 sch={(node.get('ref'),node.get('pin')):net.get('name').lstrip('/') for net in tree.findall('./nets/net') if not net.get('name').startswith('unconnected-') for node in net.findall('node')}
 assert expected==sch,set(sch.items())^set(expected.items())
 print('Schematic matches',len(sch),'connected pins')
def normalized(b):
 return [l for l in b.splitlines() if not any(x in l for x in (b'CreationDate',b'G04 Created by',b'; DRILL file'))]
mode,count,lines,joints='Gain',43,24,145
d=Path('order')
stem='A5-'+mode
refs=set(parts)
assert 'R19' not in refs and set('U2 R3 R4 R5 R6 C10 C11 C12'.split()) <= refs
bom=rows(d/(stem+'-BOM.csv'))[1:]
cpl=rows(d/(stem+'-CPL.csv'))[1:]
# U1 AREG36 bypass and TX coupling are both 10 uF but use different packages.
assert pins['U1','37']==pins['C3','1']=='AREG' and pins['C3','2']=='G'
for ref,code,footprint in [('C3','C19702','C_0603_1608Metric'),('C13','C15850','C_0805_2012Metric')]:
 assert parts[ref][1]=='10u' and ['10uF',ref,footprint,code] in bom,ref
allrefs=[ref for a in bom for ref in a[1].split(',')]
assert len(bom)==len(set(a[3] for a in bom))==lines
assert len(allrefs)==len(cpl)==len(refs)==count and set(allrefs)==refs=={a[0] for a in cpl}
for label,group,fp,code in bom:
 for ref in group.split(','):
  assert parts[ref][2:4]==[catalog[code][1],fp] and label==catalog[code][2],ref
# Independent target angles for the part numbers checked in the A5 top view.
jlc_targets={'U1':('C371347',270),'U2':('C7377',270),'U3':('C109227',270),'Q1':('C20526',180)}
for r,x,y,z,a in cpl:
 row=parts[r]
 assert (float(x),float(y),z)==(float(row[4]),round(float(row[5])-73,4),'Top'),r
 angle=int(row[6])%360
 if r in jlc_targets:
  code,target=jlc_targets[r]
  assert angle==0 and row[2]==catalog[code][1],f'Recheck JLCPCB orientation for {r}'
  angle=target
 assert int(a)==angle,f'{r} JLCPCB rotation {a}, expected {angle}'
with zipfile.ZipFile(root/d/(stem+'-Gerbers.zip')) as f:
 assert f.testzip() is None and len(f.namelist())==9
 paste=f.read('Radio-F_Paste.gtp').decode()
 hits=Counter()
 for group in paste.split('%TO.C,')[1:]:
  hits[group.split('*')[0]]+=group.split('%TD*%')[0].count('D03*')
 assert hits==Counter(r for r,i in pins if r in refs) and sum(hits.values())==joints,(hits,joints)
 assert all(f'X47094500Y-{y}D03*' in paste for y in (19460000,24540000,44460000,49540000))
# Compare the guide's five-board quantities and supplier links with the import.
guide=(root/'docs/sourcing.md').read_text(encoding='utf8')
loose=[]
for line in guide.splitlines():
 if not line.startswith('|') or 'lcsc.com/product-detail/' not in line:continue
 _,_,qty,link,_=[cell.strip() for cell in line.strip('|').split('|')]
 code=re.fullmatch(r'\[(C\d+)\]\(https://www\.lcsc\.com/product-detail/\1\.html\)',link)
 assert code and qty.isdigit() and int(qty)>0,line
 loose.append([code[1],qty])
header,*order=rows(d/'A5-LCSC-5.csv')
assert header==['LCSC Part Number','Quantity'] and len(loose)==5 and sorted(order)==sorted(loose)
print('LCSC order matches',len(loose),'hand part lines for five boards')
if '--rebuild' in sys.argv:
 for suffix in ('-BOM.csv','-CPL.csv','-Gerbers.zip'):
  name=root/d/(stem+suffix)
  build=root/'build'/d/name.name
  if name.suffix=='.zip':
   with zipfile.ZipFile(build) as f,zipfile.ZipFile(name) as g:
    assert sorted(f.namelist())==sorted(g.namelist())
    for n in f.namelist():
     # Compare every quoted layer, ignoring timestamp lines.
     assert normalized(f.read(n))==normalized(g.read(n)),n
  else:assert rows(name)==rows(build)
print(mode,len(bom),'part lines,',len(refs),'placements,',joints,'paste flashes')
