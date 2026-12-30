# SPDX-License-Identifier: GPL-3.0-or-later
"""Compare physical tracks, vias, footprint placement, pads and outline after regeneration."""
import pcbnew as p
from pathlib import Path
base=Path(__file__).resolve().parents[1]
def xy(v):return v.x,v.y
def geometry(folder):
 b=p.LoadBoard(str(base/folder/'Radio.kicad_pcb'))
 shapes=[]
 for t in b.GetTracks():
  if isinstance(t,p.PCB_VIA):shapes.append(('via',xy(t.GetPosition()),t.GetWidth(),t.GetDrill(),t.GetNetname()))
  else:shapes.append(('trace',xy(t.GetStart()),xy(t.GetEnd()),t.GetWidth(),t.GetLayer(),t.GetNetname()))
 for f in b.GetFootprints():
  shapes.append(('part',f.GetReference(),xy(f.GetPosition()),f.GetOrientationDegrees()))
  for a in f.Pads():
   shapes.append(('pad',f.GetReference(),a.GetNumber(),xy(a.GetPosition()),xy(a.GetSize()),xy(a.GetDrillSize()),a.GetNetname(),a.GetShape(),a.GetOrientationDegrees()))
 for s in b.GetDrawings():
  if s.GetLayer()==p.Edge_Cuts:shapes.append(('outline',xy(s.GetStart()),xy(s.GetEnd()),s.GetWidth()))
 return sorted(shapes)
a,b=geometry('hardware'),geometry('build')
assert a==b,list(set(a)^set(b))[:4]
print('Matched',len(a),'geometry records')

def check_isolation(board):
 # Functional separation only. The antenna, cables and enclosure need a bench check.
 zones={z.GetNetname():z.GetBoundingBox() for z in board.Zones()}
 assert len(board.Zones())==2 and set(zones)=={'G','RG'}
 left,right=zones['G'].GetRight(),zones['RG'].GetLeft()
 assert left==p.FromMM(51) and right==p.FromMM(55)
 sides=[{'G'},{'RG'}]
 def check(item):
  box=item.GetBoundingBox()
  assert box.GetRight()<=left or box.GetLeft()>=right,item.GetNetname()
  if item.GetNetname():
   sides[int(box.GetLeft()>=right)].add(item.GetNetname())
 for f in board.GetFootprints():
  for a in f.Pads():check(a)
 for t in board.GetTracks():check(t)
 assert sides[0].isdisjoint(sides[1]),sides[0]&sides[1]
 print('USB and radio nets separate with a 4 mm copper gap')
check_isolation(p.LoadBoard(str(base/'hardware/Radio.kicad_pcb')))
