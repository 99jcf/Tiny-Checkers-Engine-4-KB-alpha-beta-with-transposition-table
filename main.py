import json,os,urllib.request
E=os.environ["MAKEFUN_ENV_URL"]
FL="abcdefgh"
SQ=[FL[2*(i%4)+(i//4&1)]+str(i//4+1) for i in range(32)]
NB=[];JP=[]
for i in range(32):
 r,f=i//4,2*(i%4)+(i//4&1);ns=[];js=[]
 for df,dr in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=f+df,r+dr
  if 0<=a<8 and 0<=b<8:
   j=b*4+(a-(b&1))//2;ns+=[j];c,e=f+2*df,r+2*dr
   js+=[(j,e*4+(c-(e&1))//2)if 0<=c<8 and 0<=e<8 else None]
  else:ns+=[None];js+=[None]
 NB+=[ns];JP+=[js]
def caps(bd,i,sd):
 p=bd[i];res=[]
 ds=(0,1,2,3)if p.isupper()else((0,2)if sd=='b'else(1,3))
 for d in ds:
  j=JP[i][d]
  if j:
   m,l=j;q=bd[m]
   if q!='.'and q.lower()!=sd and bd[l]=='.':
    bd[i]=bd[m]='.';bd[l]=p
    if(p=='b'and l>=28)or(p=='w'and l<4):res+=[[i,l]]
    else:
     s=caps(bd,l,sd);res+=[[i]+x for x in s]if s else[[i,l]]
    bd[i]=p;bd[m]=q;bd[l]='.'
 return res
def capm(bd,sd):
 own=('b','B')if sd=='b'else('w','W');res=[]
 for i in range(32):
  if bd[i]in own:res+=caps(bd,i,sd)
 return res
def gen(bd,sd):
 cs=capm(bd,sd)
 if cs:return cs
 own=('b','B')if sd=='b'else('w','W');ms=[]
 for i in range(32):
  p=bd[i]
  if p in own:
   ds=(0,1,2,3)if p.isupper()else((0,2)if sd=='b'else(1,3))
   for d in ds:
    j=NB[i][d]
    if j is not None and bd[j]=='.':ms+=[[i,j]]
 return ms
def apply(bd,mv):
 bd=list(bd);p=bd[mv[0]];bd[mv[0]]='.';cap=0
 for a,b in zip(mv,mv[1:]):
  if abs(a//4-b//4)==2:
   for d in range(4):
    j=JP[a][d]
    if j and j[1]==b:bd[j[0]]='.';cap=1
 l=mv[-1]
 if p=='b'and l>=28:p='B'
 if p=='w'and l<4:p='W'
 bd[l]=p
 return bd,cap
def ev(bd):
 s=0;n=0
 for i,p in enumerate(bd):
  if p=='.':continue
  n+=1;r=i//4;f=2*(i%4)+(r&1);c=6 if f in(3,4)and 2<=r<=5 else 0
  if p=='B':s+=300+2*c
  elif p=='W':s-=300+2*c
  elif p=='b':s+=100+r*7+c+(8 if r==0 else 0)
  else:s-=100+(7-r)*7+c+(8 if r==7 else 0)
 if n<12:s+=s//4
 return s
def evs(bd,sd):
 v=ev(bd);return v if sd=='b'else-v
TT={};N=[0];CAP=[24000];PL=[0]
class TO(Exception):pass
def Q(bd,sd,nc,al,be,ply):
 if nc>=40 or PL[0]+ply>=400:return 0
 N[0]+=1
 if N[0]>CAP[0]:raise TO
 cm=capm(bd,sd)
 if not cm:return evs(bd,sd)
 op='w'if sd=='b'else'b';bst=-10**9
 for m in cm:
  b2,_=apply(bd,m);v=-Q(b2,op,0,-be,-al,ply+1)
  if v>bst:bst=v
  if v>al:al=v
  if al>=be:break
 return bst
def S(bd,sd,nc,dep,al,be,ply):
 if nc>=40 or PL[0]+ply>=400:return 0
 if dep<=0:return Q(bd,sd,nc,al,be,ply)
 N[0]+=1
 if N[0]>CAP[0]:raise TO
 key=(''.join(bd),sd);tt=TT.get(key);bm=None
 if tt:
  if tt[0]>=dep:
   if tt[2]==0:return tt[1]
   if tt[2]==1:al=max(al,tt[1])
   else:be=min(be,tt[1])
   if al>=be:return tt[1]
  bm=tt[3]
 mv=gen(bd,sd)
 if not mv:return-99999+ply
 mv.sort(key=lambda m:(m!=bm,-len(m)))
 op='w'if sd=='b'else'b';bst=-10**9;a0=al
 for m in mv:
  b2,cp=apply(bd,m);v=-S(b2,op,0 if cp else nc+1,dep-1,-be,-al,ply+1)
  if v>bst:bst,bm=v,m
  if v>al:al=v
  if al>=be:break
 TT[key]=(dep,bst,2 if bst<=a0 else 1 if bst>=be else 0,bm)
 return bst
def choose(g):
 ps=g["position"].split();bd=list(ps[0]);sd=ps[1];nc=int(ps[2])
 PL[0]=g["plies"];mv=gen(bd,sd);legal=g["legal_moves"]
 if len(mv)==1:cand=mv[0]
 else:
  n=sum(1 for p in bd if p!='.')
  CAP[0]=25000 if n>14 else 19000 if n>8 else 13000
  if PL[0]>200:CAP[0]=min(CAP[0],12000)
  if len(TT)>150000:TT.clear()
  N[0]=0;cand=mv[0];op='w'if sd=='b'else'b';dep=2
  while dep<=48:
   try:
    al=-10**9;bst=-10**9;bm=cand
    for m in sorted(mv,key=lambda m:(m!=cand,-len(m))):
     b2,cp=apply(bd,m);v=-S(b2,op,0 if cp else nc+1,dep-1,-10**9,-al,1)
     if v>bst:bst,bm=v,m
     if v>al:al=v
    cand=bm
   except TO:break
   dep+=1
   if N[0]>CAP[0]*0.85:break
 s=''.join(SQ[x]for x in cand)
 if s not in legal:
  s=max(legal,key=lambda lg:evs(apply(bd,[SQ.index(lg[k:k+2])for k in range(0,len(lg),2)])[0],sd))
 return s
def post(path,body):
 req=urllib.request.Request(E+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(req)as res:return json.load(res)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g)})
