# SPDX-License-Identifier: GPL-3.0-or-later
import pcbnew as p, csv, subprocess,math,os
b=p.BOARD();mm=p.FromMM;pt=lambda x,y:p.VECTOR2I(mm(x),mm(y))
nets={};parts=[];pins=[];pads=[];fplist=[]
def net(n):
 if n not in nets:
  a=p.NETINFO_ITEM(b,n);b.Add(a);nets[n]=a
 return nets[n]
def txt(s,x,y,h=.85):
 t=p.PCB_TEXT(b);t.SetText(s);t.SetPosition(pt(x,y+8));t.SetLayer(p.F_SilkS);t.SetTextSize(pt(h,h));t.SetTextThickness(mm(.14));b.Add(t)
def line(x,y,u,v,layer=p.F_SilkS):
 t=p.PCB_SHAPE(b);t.SetShape(p.SHAPE_T_SEGMENT);t.SetStart(pt(x,y));t.SetEnd(pt(u,v));t.SetLayer(layer);t.SetWidth(mm(.12 if layer==p.F_SilkS else .05));b.Add(t)
def rect(x,y,u,v,l=p.F_SilkS):
 line(x,y,u,y,l);line(u,y,u,v,l);line(u,v,x,v,l);line(x,v,x,y,l)
rect(0,0,90,73,p.Edge_Cuts)
def part(r,lib,mp,v,x,y,ns,rot=0,th=False,label=None):
 if lib in ('HR228434','DS1093-01-PN60','LTV817S'):
  f=p.FOOTPRINT(b);f.SetFPID(p.LIB_ID('A5',lib))
  def pad(num,dx,dy,w,h,hole=0):
   a=p.PAD(f);a.SetNumber(str(num));a.SetPosition(pt(dx,dy));a.SetPos0(pt(dx,dy))
   a.SetAttribute(p.PAD_ATTRIB_PTH if hole else p.PAD_ATTRIB_SMD)
   a.SetLayerSet(p.PAD.PTHMask() if hole else p.PAD.SMDMask())
   a.SetShape(p.PAD_SHAPE_CIRCLE if hole else p.PAD_SHAPE_RECT);a.SetSize(pt(w,h))
   if hole:a.SetDrillSize(pt(hole,hole))
   f.Add(a)
  if lib=='HR228434':
   # Manufacturer's top view, rotated CCW 90 on both placements. Dimensions in mm.
   for i,dx,dy in [(1,2.54,-5.9055),(3,-2.54,-5.9055),(4,-2.54,5.9055),(6,2.54,5.9055)]:
    pad(i,dx,dy,1.27,1.651)
   rect(x-4.7,y+3.55,x+4.7,y+12.45);txt('1',x-7.8,y-2.54)
  elif lib=='LTV817S':
   for i,dx,dy in [(1,-4.5,-1.27),(2,-4.5,1.27),(3,4.5,1.27),(4,4.5,-1.27)]:
    pad(i,dx,dy,1.30,1.50)
   rect(x-3.35,y+5.5,x+3.35,y+10.5);txt('1',x-4.5,y-3.25)
  else:
   # Jack face along top board edge. Center of front face is footprint origin.
   for i,dx,dy in [(1,-1.3,8.74),(2,1.3,8.74),(3,-3.4,8.74),(4,3.4,8.74),(5,-3.4,11.24),(6,3.4,11.24)]:
    pad(i,dx,dy,1.75,1.75,1.1)
   for i,dx,dy in [(7,0,4.78),(8,6.85,5.5),(9,-6.85,5.5)]:
    pad(i,dx,dy,3.35,3.35,2.3)
   for dx in (-7.15,7.15):
    line(x+dx,.6,x+dx,2.2); line(x+dx,6.8,x+dx,12.6)
   line(x-7.15,12.6,x+7.15,12.6)
 else:
  lib,name=lib.split(':');f=p.FootprintLoad(os.environ.get('KICAD7_FOOTPRINT_DIR','/usr/share/kicad/footprints')+'/'+lib+'.pretty',name);assert f,name
  f.SetFPID(p.LIB_ID(lib,name))
 f.SetReference(r);f.SetValue(v);f.SetPosition(pt(x,y+8));f.SetOrientationDegrees(rot)
 if r=='R19':
  # Preserve the quoted copper. Never populate this bypass with U2 fitted.
  f.SetFPID(p.LIB_ID('A5','R19_DNP'))
  v=mp='DNP'; f.SetValue(v)
  f.SetAttributes(f.GetAttributes() | p.FP_EXCLUDE_FROM_BOM | p.FP_EXCLUDE_FROM_POS_FILES)
  for pad in f.Pads():
   layers=pad.GetLayerSet();layers.RemoveLayer(p.F_Paste);pad.SetLayerSet(layers)
 if r=='J1':
  f.SetFPID(p.LIB_ID('A5','USB_B_BF90'))
  for g in f.GraphicalItems():
   if g.GetLayer()==p.F_SilkS and g.GetBoundingBox().GetTop()<mm(.5):g.SetLayer(p.F_Fab)
 f.Reference().SetVisible(False);f.Value().SetVisible(False);b.Add(f);fplist.append(f)
 if label:txt(r,*label)
 if isinstance(ns,str):ns=dict(enumerate(ns.split(),1))
 for a in f.Pads():
  num=a.GetNumber()
  n=ns.get(int(num) if num.isdigit() else num,'-')
  if n!='-':a.SetNet(net(n))
  pos=a.GetPosition();sz=a.GetSize()
  w,h=sz.x/1e6,sz.y/1e6
  if r.startswith('H'):w=h=6.5
  if round(a.GetOrientationDegrees())%180:w,h=h,w
  pads.append((n,pos.x/1e6,pos.y/1e6,w,h,0 if a.GetAttribute()==p.PAD_ATTRIB_SMD else 2))
  pins.append([r,num,n])
 parts.append([r,v,mp,str(f.GetFPID().GetLibItemName()),x,65-y,rot,'Top',th])
for i,(x,y) in enumerate([(4,-4),(86,-4),(4,61),(86,61)]):part('H'+str(i+1),'MountingHole:MountingHole_3.2mm_M3','M3','Mount',x,y,'-',th=True)
def rc(r,x,y,v,ns,rot=0):
 cap=r[0]=='C'
 pkg='0805_2012Metric' if cap and (v=='4u7' or (v=='10u' and r!='C3')) else '0603_1608Metric'
 mp={'100n':'CC0603KRX7R9BB104','1u':'CL10A105KB8NNNC','4u7':'CL21A475KAQNNNE','10u':'CL10A106KP8NNNC' if r=='C3' else 'CL21A106KAYNNNE'}.get(v,'RC0805FR-07'+v.upper()+('R' if v.isdigit() else '')+'L')
 if not cap:mp={'0':'0603WAF0000T5E','47':'0603WAF470JT5E','100':'0603WAF1000T5E','470':'0603WAF4700T5E','1k':'0603WAF1001T5E','2k2':'0603WAF2201T5E','4k7':'0603WAF4701T5E','10k':'0603WAF1002T5E','47k':'0603WAF4702T5E','100k':'0603WAF1003T5E'}[v]
 part(r,('Capacitor_SMD:C_' if cap else 'Resistor_SMD:R_')+pkg,mp,v,x,y,ns,rot,label=(x-3.25,y) if r=='C10' else (x,y-1.52) if rot==0 else (x+2.1,y))
def hdr(r,x,y,ns,v,rot=0):
 count=len(ns.split());part(r,'Connector_PinHeader_2.54mm:PinHeader_1x%02d_P2.54mm_Vertical'%count,'2.54mm 1x%d'%count,v,x,y,ns,rot,True)
for i,(x,y) in enumerate([(4,10),(86,11),(11,61)]):part('FID'+str(i+1),'Fiducial:Fiducial_1mm_Mask3mm','Fiducial','Fid',x,y,'-',th=True)
part('J1','Connector_USB:USB_B_OST_USB-B1HSxx_Horizontal','BF 90','USB-B',18.75,5.5,'5V DM DP G G',90,True)
txt('J1 USB-B',30,-5)
txt('OPEN HARDWARE   /   CERN-OHL-S-2.0',49,-3,.84)
txt('github.com/aditaa/ki5qhc-radio-interface',48,0,.8)
part('U1','Package_QFP:LQFP-48_7x7mm_P0.5mm','CM108B','CM108B',20,21,{8:'1V8',9:'3V3',10:'G',13:'KEY',14:'G',22:'G',23:'G',24:'G',26:'REF',27:'MIC',29:'AV',30:'LEFT',33:'G',34:'AV',35:'5V',36:'G',37:'AREG',38:'G',41:'DPI',42:'DMI'},label=(20,21))

for i,x,n in [(1,17,'DM'),(2,23,'DP')]:
 part('D'+str(i),'Diode_SMD:D_SOD-323','H5VSD3B','ESD',x,10.05,n+' G',180 if i==1 else 0,label=(x,8.5))
for i,x,y,v,n in [(1,11,21,'1u','G 1V8'),(2,11,24.5,'100n','G 3V3'),(3,26.1,14,'10u','AREG G'),(4,14.6,14,'100n','G 5V'),(5,27.7,19,'100n','AV G'),(6,27.7,24,'4u7','REF G'),(7,10,5,'1u','G 5V'),(8,29,27.5,'1u','MIC RXW')]:
 rc('C'+str(i),x,y,v,n)
# 47 || 220 ohms per data line. Keep both paths short and symmetric.
for i,x,n in [(15,19.25,'DM'),(16,21.5,'DP')]:
 for j,offset,mp,value in [(0,0,'0603WAF470JT5E','47R'),(2,-1.97 if i==15 else 1.97,'0603WAF2200T5E','220R')]:
  part('R'+str(i+j),'Resistor_SMD:R_0603_1608Metric',mp,value,x+offset,13.18,n+' '+n+'I',-90)
part('FB1','Inductor_SMD:L_0805_2012Metric','GZ2012D601TF','600R@100MHz',31,10,'5V AV',label=(31,8.4))
rc('C15',33,5,'1u','AV G')
rc('C16',12,17,'100n','G AV')
txt('17 15',18,15.35,.8)
txt('16 18',22,15.35,.8)
# RX
part('T1','HR228434','HR228434','HR228434',53,14,{1:'RXHI',3:'G',4:'RXRET',6:'RXAC'},90,label=(53,7.95))
part('T2','HR228434','HR228434','HR228434',53,39,{1:'TXAC',3:'G',4:'RG',6:'TXHI'},90,label=(53,32.95))
# T1 primary radio on right, secondary USB on left

def pot(r,x,y,ns,v):
 part(r,'Potentiometer_THT:Potentiometer_Bourns_3296W_Vertical','3296W-1-103','10k',x,y,ns,th=True);txt(r+' '+v,x-2.5,y-4.2)
pot('RV1',40,16,'G RXW RXHI','RX');pot('RV2',73,36,'RG TXW TXHI','TX')
rc('C9',67,10,'4u7','RXAC RXIN')
part('J2','DS1093-01-PN60','DS1093-01-PN60','Mini-DIN6',74,-9,'TXOUT RG PTT - RXIN - - - -',th=True)
txt('J2   MINI-DIN 6',74,6.5)
hdr('J5',83,24,'TXOUT RG PTT - RXIN -','DIN6')
for i,t in enumerate(['TX','RG','PTT','NC','RX','NC']):txt(str(i+1)+' '+t,77.5,24+2.54*i)
hdr('JP1',68,17,'RG RXRET','RX return');txt('JP1',68,14.5)
hdr('J3',77,13,'RXIN RXRET','BTL RX');txt('BTL RX',77,10.5);txt('+',79.5,13);txt('-',79.5,15.54)
# noninverting amplifier
part('U2','Package_SO:SOIC-8_3.9x4.9mm_P1.27mm','MCP6002T-I/SN','MCP6002',31,36,'OUT FB INP G INP PARK PARK AV',label=(31,32.3))
for row in [('C10',24,31,'1u','LEFT INP'),('R3',24,35,'100k','AV INP'),('R4',24,39,'100k','G INP'),('R5',31,41,'10k','OUT FB'),('R6',37,40,'10k','FB AC'),('C11',37,44,'4u7','AC G'),('C12',36.75,34,'100n','AV G'),('C13',31,45,'10u','OUT BUF'),('R7',41,37,'47','BUF TXAC'),('C14',67,41,'4u7','TXW BLOCK'),('R8',68,46,'10k','BLOCK ATT'),('R9',68,50,'100','RG ATT')]:rc(*row)
rc('R19',24,28.6,'0','LEFT OUT')
hdr('JP2',25,44,'OUT FB','Unity');txt('JP2 1x',20,45)
hdr('JP3',77,42,'BLOCK TXOUT ATT','TX level')
for i,t in enumerate(['DATA','TX','MIC']):txt(t,81,42+i*2.54)
# key
part('U3','LTV817S','LTV-817S-TA1-C','LTV817S',53,56,'AN K RG OC',label=(53,52.4))
part('Q1','Package_TO_SOT_SMD:SOT-23','MMBT3904(RANGE:100-300)','NPN',34,55,'BASE G K',label=(34,52.4))
for row in [('R10',21,53,'4k7','KEY BASE'),('R11',27,57,'47k','BASE G'),('R12',44,54,'470','5V AN'),('R13',40,59,'1k','RED 5V'),('R14',13,38,'2k2','GREEN 5V')]:rc(*row)
for i,x,y,mp,n in [(3,34,60,'NCD0805R1','K RED'),(4,13,42,'KT-0805G','G GREEN')]:
 part('D'+str(i),'LED_SMD:LED_0805_2012Metric',mp,'TX' if i==3 else 'POWER',x,y,n,label=(x,y+1.65))
hdr('JP4',63,55,'OC PTT','PTT enable');txt('PTT EN',63,52.5)
hdr('J4',71,55,'PTT RG -','External key');txt('KEY',75,55);txt('RG',75,57.54)
txt('KI5QHC    RADIO I/O    A5',15,9+39.8,.92)
txt('USB',6,15);txt('PWR',13,45.5);txt('TX',39,62)
txt('J5 RADIO',81,20);txt('1200 AFSK',51,23,1);txt('T1 RX',53,20);txt('T2 TX',53,45);txt('R19 OR U2',35,27.7,.8)
priority=['DP','DM','DPI','DMI','PARK','AREG','1V8','3V3','REF','AV','MIC','LEFT','5V','G','KEY']
order=priority+[n for n in nets if n not in priority]
with open('pads','w') as o:
 for n,*args in pads:print(order.index(n)+1 if n!='-' else -1,*args,file=o)
with open('pads','a') as o: print(-1,53,36.5,3.0,74,2,file=o)
out=subprocess.check_output(['./router'],stdin=open('pads')).decode()
for l in out.splitlines():
 i,k,*a=l.split();a=list(map(float,a));n=nets[order[int(i)-1]]
 if k=='V':
  t=p.PCB_VIA(b);t.SetPosition(pt(*a));t.SetWidth(mm(.65));t.SetDrill(mm(.3));t.SetViaType(p.VIATYPE_THROUGH)
 else:
  t=p.PCB_TRACK(b);t.SetStart(pt(*a[:2]));t.SetEnd(pt(*a[2:]));t.SetWidth(mm(.18));t.SetLayer(p.F_Cu if k=='0' else p.B_Cu)
 t.SetNet(n);b.Add(t)
for n,x,u in [('G',.5,51),('RG',55,89.5)]:
 z=p.ZONE(b);z.SetLayer(p.B_Cu);z.SetNet(nets[n]);z.SetLocalClearance(mm(.25));z.SetMinThickness(mm(.2));z.SetPadConnection(p.ZONE_CONNECTION_FULL)
 z.Outline().NewOutline()
 for X,Y in [(x,.5),(u,.5),(u,72.5),(x,72.5)]:z.Outline().Append(mm(X),mm(Y))
 b.Add(z)
p.SaveBoard(os.path.abspath("Radio.kicad_pcb"),b);b=p.LoadBoard(os.path.abspath("Radio.kicad_pcb"));b.BuildConnectivity()
p.ZONE_FILLER(b).Fill(b.Zones())
p.SaveBoard(os.path.abspath('Radio.kicad_pcb'),b)
b=p.LoadBoard(os.path.abspath("Radio.kicad_pcb"))
print(p.WriteDRCReport(b,os.path.abspath('report.txt'),p.EDA_UNITS_MILLIMETRES,True))
for file,data in [('parts',parts),('pins',pins)]:
 with open(file+'.csv','w') as o:csv.writer(o).writerows(data)

