# SPDX-License-Identifier: GPL-3.0-or-later
"""Estimate parts by quantity using the supplied distributor snapshot."""
from pathlib import Path
import csv,math,json,re
base=Path(__file__).resolve().parents[1]
def rows(path):
 with (base/path).open(encoding='utf8') as f:return list(csv.DictReader(f))
catalog={a['ID']:a for a in rows('hardware/catalog.csv')}
hand=rows('docs/hand.csv')
quote=round(sum(float(a['USD']) for a in rows('docs/quote-5.csv')),2)
assert quote==57.93
def unit(r,q):
 return float([b for a,b in (x.split('@') for x in r['TierUSD'].split()) if int(a)<=q][-1])
def component_cost(a,qty):
 need=max(int(a['MinQty']),qty+int(a['Extra']))
 price=unit(a,need)
 return need,price,round(price*need,5)
def c3_delta(n):
 # The older order used six 1 uF caps per board. Only C3 changed.
 def cost(code,qty):return component_cost(catalog[code],qty)[2]
 return cost('C19702',n)+cost('C15849',5*n)-cost('C15849',6*n)
def pcb(n):
 bom=rows('order/A5-Gain-BOM.csv')
 lines=[]; joints=0
 for b in bom:
  a=catalog[b['LCSC Part #']]
  qty=n*len(b['Designator'].split(','))
  joints+=qty*int(a['Joints'])
  lines.append([a['ID'],b['Designator'],qty,*component_cost(a,qty)])
 assert joints==n*145
 return sum(l[-1] for l in lines),joints,lines
def loose(n):
 # Four whole sets per 40-pin strip, four shunts per kit.
 qty=[n,n,2*n,math.ceil(n/4),n*4]
 lines=[]
 for r,q in zip(hand,qty):
  m=int(r['Multiple']);buy=math.ceil(q/m)*m
  price=unit(r,buy)
  lines.append([r['ID'],r['Location'],q,buy,price,round(price*buy,5)])
 return sum(a[-1] for a in lines),lines
def estimate(n):
 smt,joints,parts=pcb(n)
 cash,items=loose(n)
 # Adjust the original five-board quote only for the catalog difference at C3.
 factory=quote+c3_delta(n) if n==5 else 8.18+1.53+2*3.07+.80*n+smt+joints*.0016
 return ['Gain',n,round(smt,5),joints,round(factory,5),round(cash,5),round(factory+cash,5),round((factory+cash)/n,5)],parts+items
if __name__=='__main__':
 data=[]
 with (base/'docs/estimates.csv').open('w',newline='') as f:
  w=csv.writer(f)
  w.writerow(['Build','Boards','Catalog SMT estimate','Factory joints','Factory USD','LCSC estimate','Total before extras','Per kit','Factory basis'])
  for n in [5,10,15,25,30,50]:
   summary,detail=estimate(n)
   data.append(summary)
   w.writerow(summary+['Prior quote + estimated C3 change' if n==5 else 'Estimate'])
   print(*summary)
   if n==5:
    with (base/'docs/cost-Gain.csv').open('w',newline='') as df:
     c=csv.writer(df)
     c.writerow(['Part ID','Locations','Used or strips needed','Priced quantity','Catalog unit USD','Catalog line USD'])
     c.writerows(detail)
 path=base/'docs/cost.html'
 html=path.read_text(encoding='utf8')
 html=re.sub(r'const rows=.*?,\$=id',lambda _: 'const rows='+json.dumps(data)+',$=id',html)
 path.write_text(html,encoding='utf8',newline='\n')
