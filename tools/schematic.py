# SPDX-License-Identifier: GPL-3.0-or-later
"""Regenerate the pin-level KiCad schematic from the frozen A5 wiring tables."""
import csv,re,uuid,collections
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'hardware'
uid=lambda x:str(uuid.uuid5(uuid.NAMESPACE_URL,'ki5qhc-a5/'+x))
root=uid('sheet')
fp={}
board=(p/'Radio.kicad_pcb').read_text()
for block in board.split('\n  (footprint "')[1:]:
 fp[re.search('fp_text reference "([^"]+)',block)[1]]=block.split('"')[0]
pins=collections.defaultdict(dict)
for r,i,n in csv.reader((p/'pins.csv').open()):
 if i:pins[r][int(i)]=n
values={r:v for r,v,*_ in csv.reader((p/'parts.csv').open())}
names={'U1':'SPDIFO DR DW SK CS MUTER PWRSEL DREG18 DREG33 MODE NC LEDO GPIO3 DVSS GPIO4 SDIN ADSCLK MUTEP ADLRCK ADMCLK LEDR ADSEL TEST AVSS VBIAS VREF MICIN NC AVDD LOL LOBS LOR AVSS AVDD DVDD DVSS AREG36 MSEL VOLUP PDSW USBDP USBDM GPIO1 SDOUT DAMCLK DALRCK DASCLK VOLDN','U2':'OUTA INA- INA+ VSS INB+ INB- OUTB VDD','U3':'A K E C','Q1':'B E C','J1':'VBUS D- D+ GND SHIELD','J5':'TX RG PTT NC RX NC','J2':'TX RG PTT NC RX NC SH SH SH','D3':'K A','D4':'K A'}
lib=[];sheet=[]
fx='(effects (font (size 1.1 1.1)))'
def text(t,x,y,h=1.6):
 sheet.append(f'(text "{t}" (at {x} {y} 0) (effects (font (size {h} {h})) (justify left)) (uuid {uid(t)}))')
text('KI5QHC   /   A5 GAIN     USB-B packet interface     /     PIN CONNECTIONS     /     PROTOTYPE',15,17,2.6)
text('Matching labels connect. G = USB common. RG = radio common. Do not bond them. Cross marks indicate unused pins.',15,25)
text('01    USB + CODEC',16,37);text('02    RECEIVE',119,37);text('03    TRANSMIT',218,37);text('04    KEY + RADIO',314,37)
def draw(r,x,y):
 active='no' if r=='R19' else 'yes'
 ps=pins[r];cnt=len(ps);div=(cnt+1)//2
 height=max(3.81,div*1.27+1.27);w=15.24 if cnt>6 else 8.89
 props=''
 for j,(key,val) in enumerate([('Reference',r),('Value',values[r]),('Footprint',fp[r]),('Datasheet','')]):
  hide=' hide' if j>1 else ''
  props+=f'(property "{key}" "{val}" (at {x} {y-height-4.1+j*2.1} 0) (effects (font (size 1.25 1.25)){hide}))'
 core=f'(rectangle (start {-w} {height}) (end {w} {-height}) (stroke (width 0.22) (type default)) (fill (type background)))'
 links=''
 for pos,(i,n) in enumerate(sorted(ps.items())):
  side=-1 if pos<div else 1
  px=side*(w+3.81);py=((div-1)/2-(pos%div))*2.54
  angle=0 if side==-1 else 180
  name=names[r].split()[i-1] if r in names else '~'
  core+=f'(pin passive line (at {px} {py} {angle}) (length 3.81) (name "{name}" {fx}) (number "{i}" {fx}))'
  loc=f'{x+px:.3f} {y-py:.3f}';key=uid(r+'/'+str(i))
  links+=f'(pin "{i}" (uuid {uid("pin"+key)}))'
  align='right' if side==-1 else 'left'
  if n=='-':sheet.append(f'(no_connect (at {loc}) (uuid {key}))')
  else:sheet.append(f'(label "{n}" (at {loc} {180-angle}) (effects (font (size 1.15 1.15)) (justify {align} bottom)) (uuid {key}))')
 lib.append(f'(symbol "A5:{r}" (pin_names (offset 0.8)) (in_bom {active}) (on_board yes) (property "Reference" "{r}" (at 0 0 0) {fx}) (property "Value" "{r}" (at 0 0 0) {fx}) (symbol "{r}_1_1" {core}))')
 sheet.append(f'(symbol (lib_id "A5:{r}") (at {x} {y} 0) (unit 1) (in_bom {active}) (on_board yes) (uuid {uid(r)}) {props} {links} (instances (project "Radio" (path "/{root}" (reference "{r}") (unit 1)))))')
draw('U1',60.96,81.28)
for col,group in enumerate(['J1 D1 D2 R15 R16 R17 R18 FB1 C7 C1 C2 C3 C4 C5 C6 C15 C16','J3 JP1 C9 T1 RV1 C8','U2 C10 R3 R4 R5 JP2 R6 C11 C12 C13 R7 T2 RV2 C14 R8 R9 JP3','R10 R11 Q1 R12 U3 JP4 R13 D3 R14 D4 J2 J4 J5 R19']):
 for j,r in enumerate(group.split()):draw(r,38.1+col*99.06+(j%2)*45.72,(134.62 if col==0 else 55.88)+(21.59 if col==3 else 17.78)*(j//2))
text('T1 / T2      Each winding is a vertical pair on the board.',117,125,1.3)
text('1 and 3 USB side   |   6 and 4 radio side. Dots on 1 and 6.',117,132,1.3)
text('RV1 / RV2      Terminal 2 is the wiper.',117,139,1.3)
text('JP1 closed only for common-return RX.',117,146,1.3)
text('JP2 closed = unity. JP3 1-2 data, 2-3 mic.',117,153,1.3)
text('JP4 open inhibits USB keying. J4 bypasses JP4.',117,160,1.3)
text('Leave R19 open. Fitting it ties two audio outputs together.',117,168,1.3)
text('Fit U2, C10-12, R3-6 and JP2. Start with JP2 closed.',117,175,1.3)
text('J2 shell tabs float. J5 duplicates J2 contacts 1 to 6.',117,182,1.3)
assert len(lib)==len(pins)
(p/'Radio.kicad_sch').write_text(f'(kicad_sch (version 20230121) (generator eeschema) (uuid {root}) (paper "A3") (lib_symbols '+ '\n'.join(lib)+')\n'+'\n'.join(sheet)+f'(sheet_instances (path "/" (page "1"))))',encoding='utf8')

