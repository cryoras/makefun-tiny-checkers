import os,json,http.client,urllib.parse
T=[[],[],[]];P=[[],[],[]];Z=[];z=73421
for i in range(128):
 z=(z*6364136223846793005+1442695040888963407)&((1<<64)-1);Z.append(z)
for d in range(3):
 for i in range(32):
  r=i//4;f=i%4*2+r%2;a=[]
  for y,x in ((1,-1),(1,1),(-1,-1),(-1,1)):
   if d<2 and y!=(1-2*d):continue
   R=r+y;F=f+x;v=R*4+F//2;R+=y;F+=x;w=R*4+F//2
   if 0<=r+y<8 and 0<=f+x<8:a.append((1<<v,1<<w if 0<=R<8 and 0<=F<8 else 0,w,v))
  T[d].append(a)
  P[d].append((100+[5,0,3,6,10,15,22,0][r if d==0 else 7-r]+(4 if 1<f<6 and 1<r<6 else 0)) if d<2 else 145+2*(min(f,7-f)+min(r,7-r)))
def G(u,v,k,s):
 out=[];occ=u|v
 def j(t,c,path):
  more=False
  for b,l,w,_ in T[d][t]:
   if b&v&~c and l and not l&(occ&~c&~(1<<f)):
    more=True;n=c|b;p=path+(w,);crown=not king and w//4==(0 if s else 7)
    if crown:out.append((f,w,n,1,p))
    else:j(w,n,p)
  if c and not more:out.append((f,t,c,0,path))
 a=u
 while a:
  b=a&-a;a-=b;f=b.bit_length()-1;king=bool(k&b);d=2 if king else s;j(f,0,(f,))
 if out:return out
 a=u
 while a:
  b=a&-a;a-=b;f=b.bit_length()-1;d=2 if k&b else s
  for l,_,_,t in T[d][f]:
   if not l&occ:out.append((f,t,0,int(d<2 and t//4==(0 if s else 7)),(f,t)))
 return out
def E(u,v,k,s):
 a=0
 for b,t in ((u,s),(v,s^1)):
  a=-a
  while b:
   l=b&-b;b-=l;a-=P[2 if k&l else t][l.bit_length()-1]
 m=100*(u.bit_count()-v.bit_count())+45*((u&k).bit_count()-(v&k).bit_count())
 return a+int(m*(24-(u|v).bit_count())/96)
def H(u,v,k,s):
 h=0
 for b,t in ((u,s),(v,s^1)):
  while b:
   l=b&-b;b-=l;i=l.bit_length()-1;h^=Z[t*64+bool(k&l)*32+i]
 return h
def C(u,v,k,s,h,m):
 f,t,c,p,_=m;b=1<<f;l=1<<t;king=bool(k&b)
 h^=Z[s*64+king*32+f]^Z[s*64+(king or p)*32+t];a=c
 while a:
  x=a&-a;a-=x;i=x.bit_length()-1;h^=Z[(s^1)*64+bool(k&x)*32+i]
 return v&~c,(u^b)|l,(k&~(c|b))|(l if king or p else 0),s^1,h
class Stop(Exception):pass
def A(u,v,k,s,h,q,left,d,a,b,p):
 global N
 N+=1
 if N>L:raise Stop
 if q>=40:return 0
 moves=G(u,v,k,s)
 if not moves:return p-100000
 if left<=0:return 0
 key=h,s,q,left;e=TT.get(key);old=a;best=-100001;bm=None
 if e and e[0]>=d:
  _,flag,x,_=e;x=x-p if x>99000 else x+p if x< -99000 else x
  if flag==0 or flag==1 and x>=b or flag==2 and x<=a:return x
 if d<=0 and not moves[0][2]:return E(u,v,k,s)
 killers=K[p]
 moves.sort(key=lambda m:(m==e[3] if e else False,100*m[2].bit_count()+40*(m[2]&k).bit_count()+45*m[3],m in killers),reverse=True)
 for m in moves:
  x=-A(*C(u,v,k,s,h,m),0 if m[2] else q+1,left-1,d-1,-b,-a,p+1)
  if x>best:best=x;bm=m
  if x>a:a=x
  if a>=b:
   if not m[2] and m not in killers:K[p]=[m]+killers[:1]
   break
 x=best+p if best>99000 else best-p if best< -99000 else best
 TT[key]=(max(d,0),1 if best>=b else 2 if best<=old else 0,x,bm)
 return best
def choose(pos,legal,plies=0):
 global N,L,TT,K,D
 D=N=0
 if len(legal)==1:return legal[0]
 board,s,q=pos.split();s=int(s=='w');u=v=k=0
 for i,c in enumerate(board):
  if c!='.':
   b=1<<i
   if (c.lower()=='w')==s:u|=b
   else:v|=b
   if c.isupper():k|=b
 h=H(u,v,k,s);q=int(q);left=400-plies;TT={};K=[[] for _ in range(420)];L=12000 if (u|v).bit_count()>10 else 16000;bm=G(u,v,k,s)[0]
 for d in range(1,65):
  try:x=A(u,v,k,s,h,q,left,d,-100001,100001,0)
  except Stop:break
  bm=TT[h,s,q,left][3];D=d
  if abs(x)>99000:break
 move=''.join('abcdefgh'[i%4*2+i//4%2]+str(i//4+1) for i in bm[4])
 return move if move in legal else legal[0]
def run():
 url=urllib.parse.urlsplit(os.environ['MAKEFUN_ENV_URL']);c=http.client.HTTPConnection(url.hostname,url.port,timeout=8)
 def post(path,data):
  c.request('POST',url.path.rstrip('/')+path,json.dumps(data),{'Content-Type':'application/json'});r=c.getresponse();b=r.read()
  return json.loads(b) if r.status<400 else None
 while True:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   legal=g['legal_moves'];m=choose(g['position'],legal,g['plies']);a=post('/move',{'game':g['game'],'move':m})
   i=legal.index(m)+1
   while a is None:
    a=post('/move',{'game':g['game'],'move':legal[i%len(legal)]});i+=1
   g=a
 c.close()
if __name__=='__main__':run()
