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
 if lib=='TY400P':
  f=p.FOOTPRINT(b);f.SetFPID(p.LIB_ID('Local','TY400P'))
  for i,(dx,dy) in enumerate([(-5.334,-4.7625),(-5.334,4.7625),(5.334,4.7625),(5.334,-4.7625)]):
   a=p.PAD(f);a.SetNumber(str(i+1));a.SetPosition(pt(dx,dy));a.SetPos0(pt(dx,dy));a.SetAttribute(p.PAD_ATTRIB_PTH);a.SetLayerSet(p.PAD.PTHMask());a.SetShape(p.PAD_SHAPE_RECT if i==0 else p.PAD_SHAPE_CIRCLE);a.SetSize(pt(2.5,2.5));a.SetDrillSize(pt(1.55,1.55));f.Add(a)
  rect(x-9.2,y-2.5,x+9.2,y+18.5);txt('1',x-7.6,y-4.75)
 else:
  lib,name=lib.split(':');f=p.FootprintLoad(os.environ.get('KICAD7_FOOTPRINT_DIR','/usr/share/kicad/footprints')+'/'+lib+'.pretty',name);assert f,name
  f.SetFPID(p.LIB_ID(lib,name))
 f.SetReference(r);f.SetValue(v);f.SetPosition(pt(x,y+8));f.SetOrientationDegrees(rot)
 if r=='J1':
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
 cap=r[0]=='C';pkg='0805_2012Metric'
 mp={'100n':'CL21B104KACNNNC','1u':'CL21B105KAFNNNE','4u7':'CL21A475KAQNNNE','10u':'CL21A106KAYNNNE'}.get(v,'RC0805FR-07'+v.upper()+('R' if v.isdigit() else '')+'L')
 part(r,('Capacitor_SMD:C_' if cap else 'Resistor_SMD:R_')+pkg,mp,v,x,y,ns,rot,label=(x,y-1.52) if rot==0 else (x+2.1,y))
def hdr(r,x,y,ns,v,rot=0):
 count=len(ns.split());part(r,'Connector_PinHeader_2.54mm:PinHeader_1x%02d_P2.54mm_Vertical'%count,'2.54mm 1x%d'%count,v,x,y,ns,rot,True)
for i,(x,y) in enumerate([(4,10),(86,11),(11,61)]):part('FID'+str(i+1),'Fiducial:Fiducial_1mm_Mask3mm','Fiducial','Fid',x,y,'-',th=True)
part('J1','Connector_USB:USB_B_OST_USB-B1HSxx_Horizontal','USB-B1HSB6','USB-B',18.75,5.5,'5V DM DP G G',90,True)
txt('J1 USB-B',32,-3)
txt('OPEN HARDWARE   /   CERN-OHL-S-2.0',56,-3,1)
txt('github.com/aditaa/ki5qhc-radio-interface',56,0,.88)
part('U1','Package_QFP:LQFP-48_7x7mm_P0.5mm','CM108B','CM108B',20,21,{8:'1V8',9:'3V3',10:'G',13:'KEY',14:'G',22:'G',23:'G',24:'G',26:'REF',27:'MIC',29:'AV',30:'LEFT',33:'G',34:'AV',35:'5V',36:'G',37:'AREG',38:'G',41:'DPI',42:'DMI'},label=(20,21))

for i,x,n in [(1,17,'DM'),(2,23,'DP')]:
 part('D'+str(i),'Diode_SMD:D_SOD-323','PESD5V0S1BA,115','ESD',x,10.5,n+' G',180 if i==1 else 0,label=(x,9.05))
for i,x,y,v,n in [(1,11,21,'1u','G 1V8'),(2,11,24.5,'100n','G 3V3'),(3,25.3,14,'1u','AREG G'),(4,15.2,14,'100n','G 5V'),(5,27.7,19,'100n','AV G'),(6,27.7,24,'4u7','REF G'),(7,10,5,'1u','G 5V'),(8,29,27.5,'1u','MIC RXW')]:
 rc('C'+str(i),x,y,v,n)
for i,x,n in [(15,19.25,'DM'),(16,21.5,'DP')]:
 part('R'+str(i),'Resistor_SMD:R_0603_1608Metric','RC0603FR-0739RL','39R',x,13,n+' '+n+'I',-90)
part('FB1','Inductor_SMD:L_0805_2012Metric','BLM21PG221SN1D','220R@100MHz',31,10,'5V AV',label=(31,8.4))
rc('C15',33,5,'1u','AV G')
rc('C16',12,17,'100n','G AV')
txt('15',18,14.45,.8)
txt('16',22.85,14.45,.8)
# RX
part('T1','TY400P','TY-400P','RX',53,14,'RXHI G RXRET RXAC',th=True,label=(53,14))
part('T2','TY400P','TY-400P','TX',53,39,'TXAC G RG TXHI',th=True,label=(53,39))
# T1 primary radio on right, secondary USB on left

def pot(r,x,y,ns,v):
 part(r,'Potentiometer_THT:Potentiometer_Bourns_3296W_Vertical','3296W-1-103LF',v,x,y,ns,th=True);txt(r+' '+v,x-2.5,y-4.2)
pot('RV1',40,16,'G RXW RXHI','RX');pot('RV2',73,36,'RG TXW TXHI','TX')
rc('C9',67,10,'4u7','RXAC RXIN')
hdr('J2',83,24,'TXOUT RG PTT - RXIN -','DIN6')
for i,t in enumerate(['TX','RG','PTT','NC','RX','NC']):txt(str(i+1)+' '+t,77.5,24+2.54*i)
hdr('JP1',68,17,'RG RXRET','RX return');txt('JP1',68,14.5)
hdr('J3',77,13,'RXIN RXRET','BTL RX');txt('BTL RX',77,10.5);txt('+',79.5,13);txt('-',79.5,15.54)
# noninverting amplifier
part('U2','Package_TO_SOT_SMD:SOT-23-5','MCP6001T-I/OT','MCP6001',31,36,'OUT G INP FB AV',label=(31,33.5))
for row in [('C10',24,31,'1u','LEFT INP'),('R3',24,35,'100k','AV INP'),('R4',24,39,'100k','G INP'),('R5',31,41,'10k','OUT FB'),('R6',37,40,'10k','FB AC'),('C11',37,44,'4u7','AC G'),('C12',37,34,'100n','AV G'),('C13',31,45,'10u','OUT BUF'),('R7',41,37,'47','BUF TXAC'),('C14',67,41,'4u7','TXW BLOCK'),('R8',68,46,'10k','BLOCK ATT'),('R9',68,50,'100','RG ATT')]:rc(*row)
hdr('JP2',25,44,'OUT FB','Unity');txt('JP2 1x',20,45)
hdr('JP3',77,42,'BLOCK TXOUT ATT','TX level')
for i,t in enumerate(['DATA','TX','MIC']):txt(t,81,42+i*2.54)
# key
part('U3','Package_DIP:DIP-4_W7.62mm','PC817A','Opto',49.19,54.73,'AN K RG OC',th=True,label=(53,56))
part('Q1','Package_TO_SOT_SMD:SOT-23','MMBT3904LT1G','NPN',34,55,'BASE G K',label=(34,52.4))
for row in [('R10',21,53,'4k7','KEY BASE'),('R11',27,57,'47k','BASE G'),('R12',44,54,'470','5V AN'),('R13',40,59,'1k','RED 5V'),('R14',13,38,'2k2','GREEN 5V')]:rc(*row)
for i,x,y,mp,n in [(3,34,60,'NCD0805R1','K RED'),(4,13,42,'KT-0805G','G GREEN')]:
 part('D'+str(i),'LED_SMD:LED_0805_2012Metric',mp,'TX' if i==3 else 'POWER',x,y,n,label=(x,y+1.65))
hdr('JP4',63,55,'OC PTT','PTT enable');txt('PTT EN',63,52.5)
hdr('J4',71,55,'PTT RG -','External key');txt('KEY',75,55);txt('RG',75,57.54)
txt('KI5QHC    RADIO I/O    A3',15,9+39.8,.92)
txt('USB',6,15);txt('PWR',13,45.5);txt('TX',39,62)
txt('RADIO',82,20);txt('1200 AFSK',78,6,1)
priority=['DP','DM','DPI','DMI','AREG','1V8','3V3','REF','AV','MIC','LEFT','5V','G','KEY']
order=priority+[n for n in nets if n not in priority]
with open('pads','w') as o:
 for n,*args in pads:print(order.index(n)+1 if n!='-' else -1,*args,file=o)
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

