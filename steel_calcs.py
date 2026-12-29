"""Thickness comparison: steel X carriage and Z slide at full Z plunge.
Units N, mm, MPa. Generates steel-calcs.json.
E = 200000 MPa, G = 77000 MPa.
"""
import json, math
from pathlib import Path
import numpy as np

E = 200000.0
G = 77000.0
RHO = 7.85e-6
ROUTER_W = 1.8 * 9.81

class Frame:
 def __init__(self):
  self.n={}; self.e=[]; self.fixed={}
 def node(self,p):
  k=tuple(round(float(v),2) for v in p)
  for i,q in self.n.items():
   if q==k:return i
  i=len(self.n);self.n[i]=k;return i
 def beam(self,a,b,I_y,I_other,A,J):
  # I_y: bending associated with out-of-plane Y displacement
  # I_other: in-plane bending
  self.e.append(('b',a,b,(I_y,I_other,A,J)))
 def rigid(self,a,b):
  self.e.append(('r',a,b,None))
 def solve(self,loads):
  N=len(self.n); K=np.zeros((6*N,6*N)); f=np.zeros(6*N)
  for typ,a,b,pr in self.e:
   if typ=='r':
    continue
   if a==b:continue
   pa=np.array(self.n[a],float);pb=np.array(self.n[b],float)
   d=pb-pa;L=np.linalg.norm(d);ex=d/L
   ey=np.array([0.,1.,0.])
   if abs(ex@ey)>.99:
    ey=np.array([0.,0.,1.])
   ey=ey-ex*(ex@ey);ey/=np.linalg.norm(ey)
   ez=np.cross(ex,ey)
   R=np.zeros((12,12));r=np.vstack([ex,ey,ez])
   for j in range(4):R[3*j:3*j+3,3*j:3*j+3]=r
   if typ=='r':
    Iy=Iz=1e7;A=1e7;J=1e7
   else:Iy,Iz,A,J=pr
   k=np.zeros((12,12))
   def add(ids,m):
    for i,ii in enumerate(ids):
     for j,jj in enumerate(ids):k[ii,jj]+=m[i,j]
   EA=E*A/L;GJ=G*J/L
   add([0,6],np.array([[EA,-EA],[-EA,EA]]))
   add([3,9],np.array([[GJ,-GJ],[-GJ,GJ]]))
   def bend(I):
    c=E*I
    return c*np.array([
     [12/L**3,6/L**2,-12/L**3,6/L**2],
     [6/L**2,4/L,-6/L**2,2/L],
     [-12/L**3,-6/L**2,12/L**3,-6/L**2],
     [6/L**2,2/L,-6/L**2,4/L]])
   add([1,5,7,11],bend(Iy)) # v, rotation z: theta_z = dv/dx
   m=bend(Iz)
   S=np.diag([1,-1,1,-1]) # theta_y = -dw/dx
   add([2,4,8,10],S@m@S)
   kg=R.T@k@R
   ids=list(range(6*a,6*a+6))+list(range(6*b,6*b+6))
   K[np.ix_(ids,ids)]+=kg
  for (nd,dof),v in loads:f[6*nd+dof]+=v
  slaves={}
  for typ,a,b,pr in self.e:
   if typ=='r':
    if b in slaves: raise ValueError(('multiple masters',b))
    slaves[b]=a
  masters=[i for i in range(N) if i not in slaves]
  idx={m:j for j,m in enumerate(masters)}
  T=np.zeros((6*N,6*len(masters)))
  for i in range(N):
   m=i
   while m in slaves:m=slaves[m]
   j=idx[m]
   d=np.array(self.n[i],float)-np.array(self.n[m],float)
   T[6*i:6*i+3,6*j:6*j+3]=np.eye(3)
   T[6*i+3:6*i+6,6*j+3:6*j+6]=np.eye(3)
   T[6*i:6*i+3,6*j+3:6*j+6]=np.array([[0,d[2],-d[1]],[-d[2],0,d[0]],[d[1],-d[0],0]])
  Kr=T.T@K@T
  ff=T.T@f
  fixed=sorted({6*idx[n]+d for n,ds in self.fixed.items() for d in ds})
  free=[i for i in range(len(ff)) if i not in fixed]
  Kff=Kr[np.ix_(free,free)]
  scale=1/np.sqrt(np.diag(Kff))
  q=np.zeros(len(ff))
  q[free]=scale*np.linalg.solve(Kff*scale[:,None]*scale[None,:],ff[free]*scale)
  return T@q

def rect(b,t):
 I_y=b*t**3/12
 I_z=t*b**3/12
 a=max(b,t);c=min(b,t);r=c/a
 J=a*c**3*(1/3-0.21*r*(1-r**4/12))
 return (I_y,I_z,b*t,J)

def combine(*ps):
 return tuple(sum(x[i] for x in ps) for i in range(4))

def build(fr, lines, yc):
 # lines: list of (orientation, constant, lo, hi, properties)
 pts=set()
 for o,c,lo,hi,p in lines:
  pts.add((lo,c) if o=='h' else (c,lo))
  pts.add((hi,c) if o=='h' else (c,hi))
 for o,c,lo,hi,p in lines:
  if o!='h':continue
  for o2,c2,lo2,hi2,p2 in lines:
   if o2=='v' and lo-1e-8<=c2<=hi+1e-8 and lo2-1e-8<=c<=hi2+1e-8:
    pts.add((c2,c))
 return pts

def frame_from(lines,extra,yc):
 fr=Frame()
 pts=build(fr,lines,yc)|set(extra)
 for o,c,lo,hi,p in lines:
  on=[]
  for x,z in pts:
   if o=='h' and abs(z-c)<1e-7 and lo-1e-7<=x<=hi+1e-7:on.append((x,z))
   if o=='v' and abs(x-c)<1e-7 and lo-1e-7<=z<=hi+1e-7:on.append((x,z))
  on=sorted(on,key=lambda q:q[0] if o=='h' else q[1])
  for a,b in zip(on,on[1:]):
   fr.beam(fr.node((a[0],yc,a[1])),fr.node((b[0],yc,b[1])),*p)
 return fr

def xmodel(t, tv=None):
 tv=t if tv is None else tv
 # lower horizontal 125, upper 220 representative centrelines set below
 return

if __name__=='__main__':
 pass
def stack(parts):
 # parts: list of (width, thickness) stacked through Y, fully bonded
 total=sum(t for b,t in parts)
 y=0; A=0; first=0
 for b,t in parts:
  a=b*t; A+=a; first+=a*(y+t/2);y+=t
 c=first/A
 y=0;I=0;Iv=0;J=0
 for b,t in parts:
  I += b*t**3/12+b*t*(y+t/2-c)**2
  Iv += t*b**3/12
  J += rect(b,t)[3]
  y+=t
 return (I,Iv,A,J)

def run(t,tz=None,tv=None,F=200.,d=1,composite=False,stiff=0,mode='split'):
 tz=t if tz is None else tz
 tv=t if tv is None else tv
 # unified model, X carriage and Z slide
 yc=546.5-t/2
 zl,zu=112.,204.
 # At full plunge the Z slide is 100 mm lower.
 zlo,zh=58.,198.
 xl=[
 ('h',zl,395.,625.,rect(80,t)),
 ('h',zu,395.,625.,rect(100,t)),
 ('v',455.,72.,254.,rect(40,tv)),
 ('v',565.,72.,254.,rect(40,tv)),
 ('v',510.,72.,460.,rect(70,tv)),
 ]
 extra=[(455.,138.),(565.,138.),(455.,216.),(565.,216.),(510.,106.),(436.,112.),(584.,112.),(436.,204.),(584.,204.)]
 fx=frame_from(xl,extra,yc)

 # Grillage representation of the Z slide. Coordinates at full plunge.
 zy=486.5
 zlns=[]
 if mode=='split':
   ranges=[(8.,108.),(148.,248.)]
 else:
   ranges=[(4.5,254.5)]
 # horizontal strips 20 mm wide (last strip sized to fit)
 for lo,hi in ranges:
   n=max(2,int(round((hi-lo)/20)))
   w=(hi-lo)/n
   for j in range(n):
     z=lo+(j+.5)*w
     zlns.append(('h',z,435.,585.,rect(w,tz)[:3]+(rect(w,tz)[3]*0.5,)))
 xs=[440.,455.,475.,492.,510.,528.,545.,565.,580.]
 # vertical plate strips only within each panel
 for lo,hi in ranges:
   for j,x in enumerate(xs):
     left=435. if j==0 else (xs[j-1]+x)/2
     right=585. if j==len(xs)-1 else (xs[j+1]+x)/2
     w=right-left
     p=rect(w,tz)
     zlns.append(('v',x,lo+(hi-lo)/max(1,round((hi-lo)/20))/2,
                  hi-(hi-lo)/max(1,round((hi-lo)/20))/2,
                  p[:3]+(p[3]*.5,)))
 for x in (455.,565.):
   bp=rect(25,25)
   zlns.append(('v',x,4.5,254.5,bp))
 if stiff:
   p=rect(25,25) if stiff==25 else rect(50,stiff)
   # attach stiffener where panels exist
   for lo,hi in ranges:
     zlns.append(('v',510.,lo,hi,p))
   if mode=='split':
     zlns.append(('v',510.,108.,148.,p))

 fz=frame_from(zlns,[(455.,138.),(565.,138.),(455.,216.),(565.,216.)],zy)

 by=443.5-((t+tv)-10.0)-4.0-(tz-10.0)
 fr=Frame()
 for src in (fx,fz):
  mp={}
  for i,p0 in src.n.items():mp[i]=fr.node(p0)
  for typ,a,b,p in src.e:fr.e.append((typ,mp[a],mp[b],p))

 # Ensure backing bars connect across the gap: front-side connection is made
 # because vertical backing elements and plate elements are separate segments.
 for x in (436.,584.):
   for z in (zl,zu):
     fr.fixed[fr.node((x,yc,z))]=range(6)
 for x in (455.,565.):
   for z in (138.,216.):
     fr.rigid(fr.node((x,yc,z)),fr.node((x,zy,z)))

 # Router clamp bolts: distribute attachment over the clamp footprint.
 clamp_nodes=[]
 hzs=sorted(set(c for o,c,lo,hi,p in zlns if o=='h'))
 near=sorted(hzs,key=lambda z:abs(z-45.))[:2]
 for x in (492.,528.):
   for z in near:
     clamp_nodes.append(fr.node((x,zy,z)))
 master=clamp_nodes[0]
 for n in clamp_nodes[1:]:
   fr.rigid(master,n)
 bit=fr.node((510.,by, -75.))
 fr.rigid(master,bit)
 u=fr.solve([((bit,d),F)])
 return float(u[6*bit+d]),u,fr




def components(t, tz=None, tv=None, F=200.0):
    tz = t if tz is None else tz
    tv = t if tv is None else tv
    out = {}
    for d, axis in enumerate("XYZ"):
        val, u, fr = run(t, tz=tz, tv=tv, F=F, d=d)
        by = 443.5 - ((t + tv) - 10.0) - 4.0 - (tz - 10.0)
        bit = np.array([510.0, by, -75.0])
        # Average the four Z-block connection points on the X carriage,
        # projected rigidly to the bit, to separate X-carriage motion.
        proj = []
        for x in (455.0, 565.0):
            for z in (138.0, 216.0):
                p = (x, 546.5-t/2, z)
                n = fr.node(p)
                uu = u[6*n:6*n+6]
                proj.append((uu[:3] + np.cross(uu[3:], bit-np.array(p))) [d])
        xp = float(np.mean(proj))
        out[axis] = dict(total=abs(val), xcarriage=abs(xp), zslide=abs(val-xp))
    return out

def weight_effect(t,tz=None,tv=None):
    tz=t if tz is None else tz
    tv=t if tv is None else tv
    val,u,fr=run(t,tz=tz,tv=tv,F=-ROUTER_W,d=2)
    by=443.5-((t+tv)-10.0)-4.0-(tz-10.0)
    n=fr.node((510.,by,-75.))
    return dict(Y=float(u[6*n+1]),Z=float(u[6*n+2]))

def thread(d,p,As,length):
    # Internal thread shear area approximation: pi*d*Le*0.5.
    le=max(0.,length)
    area=math.pi*d*le*.5
    return dict(le=le,turns=le/p,area=area,strip=area*.6*235.,
                bolt=As*580.)

def gross_mass(t,tz=None,tv=None):
    tz=t if tz is None else tz
    tv=t if tv is None else tv
    x=(80*230+100*230)*t*RHO + (2*40*182+70*387)*tv*RHO
    z=2*100*145*tz*RHO
    return dict(x=x,z=z,total=x+z)

if __name__=="__main__":
    f=Frame(); a=f.node((0,0,0)); b=f.node((100,0,0))
    f.beam(a,b,*rect(100,10));f.fixed[a]=range(6)
    test=float(f.solve([((b,1),100)])[7])
    assert abs(test-.02)<1e-8,test

    data={"verification_mm":test,"thickness":{},"mixed":{}}
    for t in (4,5,6,8,10):
        r=components(t)
        w=weight_effect(t)
        I=100*t**3/12
        Iv=t*100**3/12
        J=rect(100,t)[3]
        th={}
        for name,d,p,As in (("M4",4,.7,8.78),("M5",5,.8,14.2),("M6",6,1.,20.1)):
            th[name]=thread(d,p,As,t)
        data["thickness"][str(t)]=dict(
            I=I,Iv=Iv,J=J,
            hand_y=200*148**3/(192*E*I),
            hand_torsion=200*100*(148/4)/(G*J),
            result=r,weight=w,mass=gross_mass(t),threads=th)
    for name,t,tz,tv in [
        ("X6_V6_Z8",6,8,6),("X6_V6_Z10",6,10,6),
        ("X8_V8_Z8",8,8,8),("X8_V8_Z10",8,10,8),
        ("X6_V8_Z10",6,10,8)]:
        data["mixed"][name]=dict(result=components(t,tz,tv),
             weight=weight_effect(t,tz,tv),mass=gross_mass(t,tz,tv))
    data["solid_z10"]=[run(8,tz=10,tv=8,F=200,d=d,mode="solid")[0] for d in range(3)]
    Path(__file__).with_name("steel-calcs.json").write_text(json.dumps(data,indent=2))
    for t,v in data["thickness"].items():
        print(t,{a:{k:round(q,4) for k,q in b.items()} for a,b in v["result"].items()},
              "W", {k:round(q,5) for k,q in v["weight"].items()},
              "mass",{k:round(q,3) for k,q in v["mass"].items()})
    for t,v in data["mixed"].items():
        print(t,{a:round(b["total"],4) for a,b in v["result"].items()},
              {k:round(q,3) for k,q in v["mass"].items()})
