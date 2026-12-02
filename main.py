import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
S=[[]for _ in range(64)];J=[[]for _ in range(64)]
for s in range(64):
 f=s&7
 for d,a,b in((7,0,1),(9,7,6),(-7,7,6),(-9,0,1)):
  t=s+d
  if 0<=t<64 and((d in(7,-9)and f>a)or(d in(9,-7)and f<a)):S[s].append(t)
  l=s+2*d
  if 0<=l<64 and((d in(7,-9)and f>b)or(d in(9,-7)and f<b)):J[s].append((s+d,l))
I=10**6;W=99999;C=30000;N=[0];T={};A=[]
class X(Exception):pass
def D(b,s,p,pa,ta,o):
 f=False
 for m,l in J[s]:
  d=l-s
  if p==1 and d not in(14,18):continue
  if p==3 and d not in(-14,-18):continue
  if b[m]and(b[m]<=2)!=(p<=2)and b[l]==0:
   f=True;v=b[m];b[m]=0;b[s]=0;b[l]=p;pa.append(l);ta.append((m,v))
   if(p==1 and l>=56)or(p==3 and l<8):o.append((pa[:],ta[:]))
   else:D(b,l,p,pa,ta,o)
   pa.pop();ta.pop();b[m]=v;b[s]=p;b[l]=0
 if not f and ta:o.append((pa[:],ta[:]))
def G(b,side,c=False):
 o=[]
 for s in A:
  p=b[s]
  if(side==0 and p>2)or(side==1 and p<3):continue
  D(b,s,p,[s],[],o)
 if o or c:return o
 m=[]
 for s in A:
  p=b[s]
  if(side==0 and p>2)or(side==1 and p<3):continue
  d=(7,9)if p==1 else((-7,-9)if p==3 else(7,9,-7,-9))
  for t in S[s]:
   if t-s in d and b[t]==0:m.append(([s,t],[]))
 return m
def Y(b,mo):
 pa,ta=mo;p=b[pa[0]];b[pa[0]]=0;A.remove(pa[0])
 for c,v in ta:b[c]=0;A.remove(c)
 e=pa[-1];b[e]=2 if p==1 and e>=56 else(4 if p==3 and e<8 else p);A.append(e)
 return p
def U(b,mo,p):
 pa,ta=mo;b[pa[-1]]=0;A.remove(pa[-1])
 for c,v in ta:b[c]=v;A.append(c)
 A.append(pa[0]);b[pa[0]]=p
def V(b):
 m=0;p=0;n=0;K=[0,0,2,4,7,11,16,0]
 for i in A:
  x=b[i];n+=1;r=i>>3;f=i&7;c=1 if x<3 else-1
  if x&1:
   a=r if c>0 else 7-r;m+=c*100
   p+=c*(K[a]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7)))
  else:
   m+=c*130;p+=c*(3*(min(f,7-f)+min(r,7-r))-6)
 return m+p+m*(24-n)//96
def O(ms,b,side,tt=None):
 def k(m):
  pa,ta=m;s=0
  for c,v in ta:s+=100 if v&1 else 130
  e=pa[-1];p=b[pa[0]]
  if(p==1 and e>=56)or(p==3 and e<8):s+=50
  return-s
 ms.sort(key=k)
 if tt and tt in ms:ms.remove(tt);ms.insert(0,tt)
 return ms
def Q(b,side,al,be):
 N[0]+=1
 if N[0]>C:raise X
 st=V(b)if side==0 else-V(b)
 if st>=be:return be
 if st>al:al=st
 for m in O(G(b,side,True),b,side):
  p=Y(b,m);s=-Q(b,1-side,-be,-al);U(b,m,p)
  if s>al:al=s
  if al>=be:break
 return al
def R(b,side,de,al,be,pl):
 N[0]+=1
 if N[0]>C:raise X
 a0=al;k=(bytes(b),side,de);e=T.get(k);tt=None
 if e:
  s,fl,tt=e
  if fl==0:return s
  if fl==1 and s>=be:return s
  if fl==2 and s<=al:return s
 if de==0:return Q(b,side,al,be)
 ms=G(b,side)
 if not ms:return-W+pl
 O(ms,b,side,tt);best=-I;bm=None
 for m in ms:
  p=Y(b,m);s=-R(b,1-side,de-1,-be,-al,pl+1);U(b,m,p)
  if s>best:best=s;bm=m
  if best>al:al=best
  if al>=be:break
 T[k]=(best,2 if best<=a0 else(1 if best>=be else 0),bm)
 return best
def B(b,side):
 ms=G(b,side)
 if len(ms)==1:return ms[0]
 O(ms,b,side);best=ms[0];N[0]=0
 for d in(2,4,6,8,10,12):
  try:
   sc=[];al=-I
   for m in ms:
    p=Y(b,m);s=-R(b,1-side,d-1,-I,-al,1);U(b,m,p);sc.append((s,m))
    if s>al:al=s
   sc.sort(key=lambda x:-x[0]);best=sc[0][1];ms=[m for _,m in sc]
  except X:break
 return best
def P(s):
 b=[0]*64;mp={".":0,"b":1,"B":2,"w":3,"W":4};A[:]=[]
 for i,ch in enumerate(s.split()[0]):
  r=i//4;f=(i%4)*2+r%2;q=r*8+f;v=mp[ch];b[q]=v
  if v:A.append(q)
 return b
def Z(s):return F[s&7]+str((s>>3)+1)
def H(path,body):
 q=u.Request(E+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q,timeout=9)as r:return json.load(r)
 except Exception as e:return{"_err":str(e)}
def main():
 while True:
  g=H("/game",{})
  if g.get("status")=="done":break
  if "_err" in g:continue
  while g.get("status")=="your_move":
   b=P(g["position"]);side=0 if g["colour"]=="black" else 1
   m=B(b,side);mv="".join(Z(s)for s in m[0])
   r=H("/move",{"game":g["game"],"move":mv})
   if "_err" in r:
    r=H("/move",{"game":g["game"],"move":g["legal_moves"][0]})
    if "_err" in r:break
   g=r
if __name__=="__main__":main()
