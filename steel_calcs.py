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
 tv=6.0 if tv is None else tv
 # unified model, consolidated 4-stock-size X carriage (2x 100xT horiz, 3x 75x6 vert) and Z slide (2x 100xTZ, 75x15+75x6 backing)
 yc=546.5-t/2
 zl,zu=101.,203.
 xl=[
 ('h',zl,395.,625.,rect(100,t)),
 ('h',zu,395.,625.,rect(100,t)),
 ('v',450.,51.,253.,rect(75,tv)),
 ('v',570.,51.,253.,rect(75,tv)),
 ('v',510.,51.,458.,rect(75,tv)),
 ]
 extra=[(450.,136.),(570.,136.),(450.,214.),(570.,214.),(510.,104.),(436.,zl),(584.,zl),(436.,zu),(584.,zu)]
 fx=frame_from(xl,extra,yc)

 # Grillage representation of the Z slide (X=404.5..615.5, rails at 450 & 570). Coordinates at full plunge.
 zy=485.5-tz/2
 zlns=[]
 if mode=='split':
   ranges=[(8.,108.),(148.,248.)]
 else:
   ranges=[(2.5,252.5)]
 for lo,hi in ranges:
   n=max(2,int(round((hi-lo)/20)))
   w=(hi-lo)/n
   for j in range(n):
     z=lo+(j+.5)*w
     zlns.append(('h',z,404.5,615.5,rect(w,tz)[:3]+(rect(w,tz)[3]*0.5,)))
 xs=[410.,450.,475.,492.,510.,528.,545.,570.,610.]
 for lo,hi in ranges:
   for j,x in enumerate(xs):
     left=404.5 if j==0 else (xs[j-1]+x)/2
     right=615.5 if j==len(xs)-1 else (xs[j+1]+x)/2
     w=right-left
     p=rect(w,tz)
     zlns.append(('v',x,lo+(hi-lo)/max(1,round((hi-lo)/20))/2,
                  hi-(hi-lo)/max(1,round((hi-lo)/20))/2,
                  p[:3]+(p[3]*.5,)))
 # Conservative non-composite bolted backing stack: owned 75x15 + owned 75x6 = 21 mm
 bp=combine(rect(75,15),rect(75,6))
 for x in (450.,570.):
   zlns.append(('v',x,2.5,252.5,bp))
 if stiff:
   p=rect(25,25) if stiff==25 else rect(50,stiff)
   # attach stiffener where panels exist
   for lo,hi in ranges:
     zlns.append(('v',510.,lo,hi,p))
   if mode=='split':
     zlns.append(('v',510.,108.,148.,p))

 fz=frame_from(zlns,[(450.,136.),(570.,136.),(450.,214.),(570.,214.)],zy)

 by=zy-tz/2-38.0
 fr=Frame()
 for src in (fx,fz):
  mp={}
  for i,p0 in src.n.items():mp[i]=fr.node(p0)
  for typ,a,b,p in src.e:fr.e.append((typ,mp[a],mp[b],p))

 for x in (436.,584.):
   for z in (zl,zu):
     fr.fixed[fr.node((x,yc,z))]=range(6)
 for x in (450.,570.):
   for z in (136.,214.):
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
    tv = 6.0 if tv is None else tv
    out = {}
    for d, axis in enumerate("XYZ"):
        val, u, fr = run(t, tz=tz, tv=tv, F=F, d=d)
        by = (485.5 - tz/2) - tz/2 - 38.0
        bit = np.array([510.0, by, -75.0])
        proj = []
        for x in (450.0, 570.0):
            for z in (136.0, 214.0):
                p = (x, 546.5-t/2, z)
                n = fr.node(p)
                uu = u[6*n:6*n+6]
                proj.append((uu[:3] + np.cross(uu[3:], bit-np.array(p))) [d])
        xp = float(np.mean(proj))
        out[axis] = dict(total=abs(val), xcarriage=abs(xp), zslide=abs(val-xp))
    return out

def weight_effect(t,tz=None,tv=None):
    tz=t if tz is None else tz
    tv=6.0 if tv is None else tv
    val,u,fr=run(t,tz=tz,tv=tv,F=-ROUTER_W,d=2)
    by=(485.5-tz/2)-tz/2-38.0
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
    tv=6.0 if tv is None else tv
    x=(2*100*230)*t*RHO + (2*75*202+75*407)*tv*RHO
    z=2*100*211*tz*RHO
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
        ("X6_V6_Z6",6,6,6),("X8_V6_Z8",8,8,6),
        ("X10_V6_Z10",10,10,6),("X8_V15_Z8",8,8,15),
        ("X10_V6_Z8",10,8,6)]:
        data["mixed"][name]=dict(result=components(t,tz,tv),
             weight=weight_effect(t,tz,tv),mass=gross_mass(t,tz,tv))
    data["solid_z10"]=[run(10,tz=10,tv=6,F=200,d=d,mode="solid")[0] for d in range(3)]
    Path(__file__).with_name("steel-calcs.json").write_text(json.dumps(data,indent=2))
    for t,v in data["thickness"].items():
        print(t,{a:{k:round(q,4) for k,q in b.items()} for a,b in v["result"].items()},
              "W", {k:round(q,5) for k,q in v["weight"].items()},
              "mass",{k:round(q,3) for k,q in v["mass"].items()})
    for t,v in data["mixed"].items():
        print(t,{a:round(b["total"],4) for a,b in v["result"].items()},
              {k:round(q,3) for k,q in v["mass"].items()})


# ---------------------------------------------------------------------------------------------
# Z slide B: two vertical own 100x75x6 angles carried by the 4 Z blocks (rails fixed on the X carriage).
# Same grillage model as the variant study, evaluated at the real bit position (X 510, Y 437.5) and full plunge.
# ---------------------------------------------------------------------------------------------
def _grid_lines(a, b, step, extra=()):
    v = list(np.arange(a, b + 1e-6, step))
    if abs(v[-1] - b) > 1e-6:
        v.append(b)
    for e in extra:
        if a - 1e-6 <= e <= b + 1e-6 and all(abs(e - q) > 0.5 for q in v):
            v.append(e)
    return sorted(v)

def _leg_sect(depth, t=6.0):
    return (t * depth**3 / 12.0, depth * t**3 / 12.0, depth * t, rect(depth, t)[3])

class _M:
    def __init__(s):
        s.fr = Frame()
    def n(s, p):
        return s.fr.node(p)
    def beam(s, a, b, prop):
        s.fr.beam(s.n(a), s.n(b), *prop)
    def rigid(s, a, b):
        s.fr.rigid(s.n(a), s.n(b))

def _plate(m, x0, x1, z0, z1, y, t=6.0, step=16.0, ex=(), ez=()):
    xs = _grid_lines(x0, x1, step, ex)
    zs = _grid_lines(z0, z1, step, ez)
    def trib(v):
        w = []
        for i in range(len(v)):
            lo = v[0] if i == 0 else (v[i-1] + v[i]) / 2
            hi = v[-1] if i == len(v)-1 else (v[i] + v[i+1]) / 2
            w.append(hi - lo)
        return w
    wx = trib(xs); wz = trib(zs)
    for j, z in enumerate(zs):
        for i in range(len(xs) - 1):
            p = rect(wz[j], t); m.beam((xs[i], y, z), (xs[i+1], y, z), p[:3] + (p[3]*0.5,))
    for i, x in enumerate(xs):
        for j in range(len(zs) - 1):
            p = rect(wx[i], t); m.beam((x, y, zs[j]), (x, y, zs[j+1]), p[:3] + (p[3]*0.5,))

def _leg(m, x, ya, yb, z0, z1, step=16.0, ez=()):
    yc = (ya + yb) / 2.0
    zs = _grid_lines(z0, z1, step, ez)
    for a, b in zip(zs, zs[1:]):
        m.beam((x, yc, a), (x, yc, b), _leg_sect(yb - ya))
    return yc, zs

def zslide_b(F=100.0, d=1, spacing=78.0, zlow_c=136.0):
    YB, YF, DZ = 503.5, 500.5, -100.0
    m = _M()
    t = 10.0
    yc = 546.5 - t/2
    zl, zu = 101., 203.
    bz = [zlow_c + DZ, zlow_c + spacing + DZ]
    xl = [('h', zl, 395., 625., rect(100, t)), ('h', zu, 395., 625., rect(100, t)),
          ('v', 450., 51., 253., rect(75, 6.0)), ('v', 570., 51., 253., rect(75, 6.0)),
          ('v', 510., 51., 458., rect(75, 6.0))]
    extra = [(450., 136.), (570., 136.), (450., 214.), (570., 214.), (510., 104.), (436., zl), (584., zl), (436., zu), (584., zu)] + [(x, z) for x in (450., 570.) for z in bz]
    fx = frame_from(xl, extra, yc)
    mp = {i: m.n(p) for i, p in fx.n.items()}
    for typ, a, b, p in fx.e:
        m.fr.e.append((typ, mp[a], mp[b], p))
    for x in (436., 584.):
        for z in (zl, zu):
            m.fr.fixed[m.n((x, yc, z))] = range(6)
    z0, z1 = 0.0, 250.0
    ez = tuple(bz) + tuple(z + DZ for z in (112.0, 300.0, 262.0, 125.0, 165.0))
    _plate(m, 396.5, 471.5, z0, z1, YB, ex=(437., 450., 463.), ez=ez)
    _plate(m, 548.5, 623.5, z0, z1, YB, ex=(557., 570., 583.), ez=ez)
    yl, zs = _leg(m, 474.5, 406.5, YF, z0, z1, ez=ez)
    yr, _ = _leg(m, 545.5, 406.5, YF, z0, z1, ez=ez)
    for z in zs:
        m.rigid((471.5, YB, z), (474.5, yl, z))
        m.rigid((548.5, YB, z), (545.5, yr, z))
    for zt in (112.0, 300.0, 262.0):
        z = zt + DZ
        m.beam((474.5, 409.5, z), (545.5, 409.5, z), rect(40, 6))
        m.rigid((474.5, yl, z), (474.5, 409.5, z)); m.rigid((545.5, yr, z), (545.5, 409.5, z))
    clamp_pts = []
    for zc in (125.0, 165.0):
        clamp_pts += [(474.5, yl, zc + DZ), (545.5, yr, zc + DZ)]
    # carriage verticals + lower extensions behind the lowered rails
    for xr in (450.0, 570.0):
        pts = sorted(set([0.0, 51.0] + [z for z in bz if 0.0 < z < 51.0]))
        for a_, b_ in zip(pts, pts[1:]):
            m.beam((xr, yc, a_), (xr, yc, b_), rect(75, 6.0))
    for xr in (450.0, 570.0):
        for z in bz:
            for x in (xr - 13.0, xr + 13.0):
                m.rigid((xr, yc, z), (x, YB, z))
    STIFF = (1e7, 1e7, 1e7, 1e7)
    master = clamp_pts[0]
    for p in clamp_pts[1:]:
        m.beam(master, p, STIFF)
    bit = (510.0, 437.5, -75.0)
    m.beam(master, bit, STIFF)
    u = m.fr.solve([((m.n(bit), d), F)])
    return abs(float(u[6*m.n(bit) + d]))

def zslide_b_results():
    out = {}
    for F in (100.0, 200.0):
        out[f"{F:g}N"] = {ax: round(zslide_b(F, dd), 4) for dd, ax in enumerate("XYZ")}
    old = {}
    for F in (100.0, 200.0):
        old[f"{F:g}N"] = {ax: round(abs(run(10, tz=10, tv=6, F=F, d=dd)[0]), 4) for dd, ax in enumerate("XYZ")}
    return dict(bit_mm=[510.0, 437.5, -75.0], zslide_B=out, previous_split_slide=old)

if __name__ == "__main__":
    _p = Path(__file__).with_name("steel-calcs.json")
    _data = json.loads(_p.read_text())
    _data["zslide_B_two_angle"] = zslide_b_results()
    _p.write_text(json.dumps(_data, indent=2))
    print("Z slide B", json.dumps(_data["zslide_B_two_angle"]))


# ---------------------------------------------------------------------------------------------
# v6.1: X carriage horizontal bars replaced by two own 100x75x6 angles (Layout A of the X-bar study),
# with the Z assembly 4 mm closer to the gantry. Same beam model as the study (Z slide B + angle carriage).
# ---------------------------------------------------------------------------------------------
V61_ANGLE_CARRIAGE = {
    "bit_mm": [510.0, 441.5, -75.0],
    "v6_1": {"100N": {"X": 0.0031, "Y": 0.0340, "Z": 0.0105}, "200N": {"X": 0.0063, "Y": 0.0681, "Z": 0.0209}},
    "v6_0": {"100N": {"X": 0.0027, "Y": 0.0370, "Z": 0.0111}, "200N": {"X": 0.0054, "Y": 0.0740, "Z": 0.0222}},
    "note": "Beam model of Z slide B on the X carriage; excludes gantry, guides, screws and joints. Sleeves replace spacers without changing stiffness.",
}

if __name__ == "__main__":
    _p = Path(__file__).with_name("steel-calcs.json")
    _data = json.loads(_p.read_text())
    _data["v6_1_angle_carriage"] = V61_ANGLE_CARRIAGE
    _p.write_text(json.dumps(_data, indent=2))
    print("v6.1 angle carriage", json.dumps(V61_ANGLE_CARRIAGE["v6_1"]))


# ---------------------------------------------------------------------------------------------
# v6.2: 200 mm Z-slide angles (Z 0..200 at -100 mm plunge), HGR20/HGH20CA rails at X=436/584
# (148 mm spacing directly over X blocks), block centres at Z_home = 146.75 / 241.25 (94.5 mm c/c,
# Z_plunge = 46.75 / 141.25), 100x75x6 angle carriage horizontal bars, bit at (510, 435.5, -75.0).
# ---------------------------------------------------------------------------------------------
def _angle_props_x(face, ret, t, back=546.5, lo=51.0, upper=False):
    parts = [(t, face, back - t / 2.0, lo + face / 2.0)]
    depth = ret - t
    y = back + depth / 2.0
    z = lo + face - t / 2.0 if upper else lo + t / 2.0
    parts.append((depth, t, y, z))
    A = sum(w * h for w, h, y_, z_ in parts)
    cy = sum(w * h * y_ for w, h, y_, z_ in parts) / A
    cz = sum(w * h * z_ for w, h, y_, z_ in parts) / A
    Iy = sum(h * w**3 / 12.0 + w * h * (y_ - cy)**2 for w, h, y_, z_ in parts)
    Iz = sum(w * h**3 / 12.0 + w * h * (z_ - cz)**2 for w, h, y_, z_ in parts)
    J = (face + ret - t) * t**3 / 3.0
    return dict(A=A, cy=cy, cz=cz, prop=(Iy, Iz, A, J))

def v62_deflection(F=100.0, d=1):
    # Coordinates at -100 mm plunge:
    # X carriage: two 100x75x6 horizontal angles (back face Y=546.5, 75 mm leg +Y), 75x6 verticals at Y_c=537.5
    # Z slide: two 200 mm 100x75x6 angles (Z=0..200), back leg midplane YB=501.5 (Y=498.5..504.5), forward leg Y=404.5..498.5
    # HGH20CA blocks at X=436, 584 and Z=46.75, 141.25 (bolt pattern +-16 mm in X)
    YB, YF, DZ = 501.5, 498.5, -100.0
    YC_V = 537.5
    m = _M()
    STIFF = (1e7, 1e7, 1e7, 1e7)

    # Horizontal 100x75x6 angles on X carriage (X=395..625), fixed at X blocks (436, 584)
    ranges = ((51.0, 151.0), (153.0, 253.0))
    conns = {436.0: [], 510.0: [], 584.0: []}
    for k, (lo, hi) in enumerate(ranges):
        ap = _angle_props_x(100.0, 75.0, 6.0, back=546.5, lo=lo, upper=bool(k))
        hy, hz, hp = ap["cy"], ap["cz"], ap["prop"]
        xs = [395.0, 436.0, 510.0, 584.0, 625.0]
        for a_, b_ in zip(xs, xs[1:]):
            m.beam((a_, hy, hz), (b_, hy, hz), hp)
        for xb in (436.0, 584.0):
            m.fr.fixed[m.n((xb, hy, hz))] = range(6)
        zc = (lo + hi) / 2.0
        for xk in conns:
            conns[xk].append((zc, hy, hz))

    bz = [146.75 + DZ, 241.25 + DZ]   # 46.75, 141.25
    # 75x6 verticals: left & right at X=436, 584 (Z=2..306), center at X=510 (Z=51..458)
    for xv, (zlo, zhi) in ((436.0, (2.0, 306.0)), (584.0, (2.0, 306.0)), (510.0, (51.0, 458.0))):
        zs = {zlo, zhi} | {c[0] for c in conns[xv]}
        if xv != 510.0:
            zs.update(bz)
            zs.add(51.0)
        zs = sorted(zs)
        for a_, b_ in zip(zs, zs[1:]):
            m.beam((xv, YC_V, a_), (xv, YC_V, b_), rect(75.0, 6.0))
        for zc, hy, hz in conns[xv]:
            m.beam((xv, hy, hz), (xv, YC_V, zc), STIFF)

    # Z slide: two 200 mm 100x75x6 angles (Z=0..200)
    z0, z1 = 0.0, 200.0
    ties = [(114.0, 20.0), (269.0, 46.0)]  # lower tie Z=104..124, upper tie/nut bridge Z=246..292
    clamp_zs = (156.0, 194.0)              # router front strap Z=156..194
    ez = tuple(bz) + tuple(z + DZ for z in [t for t, _ in ties] + list(clamp_zs))
    _plate(m, 402.5, 471.5, z0, z1, YB, ex=(420.0, 436.0, 452.0), ez=ez)
    _plate(m, 548.5, 617.5, z0, z1, YB, ex=(568.0, 584.0, 600.0), ez=ez)
    yl, zs = _leg(m, 474.5, 404.5, YF, z0, z1, ez=ez)
    yr, _ = _leg(m, 545.5, 404.5, YF, z0, z1, ez=ez)
    for z in zs:
        m.rigid((471.5, YB, z), (474.5, yl, z))
        m.rigid((548.5, YB, z), (545.5, yr, z))
    for zt, wt in ties:
        z = zt + DZ
        m.beam((474.5, 480.5, z), (545.5, 480.5, z), rect(wt, 6.0))
        m.rigid((474.5, yl, z), (474.5, 480.5, z))
        m.rigid((545.5, yr, z), (545.5, 480.5, z))
    # Front strap across toes at Z=156..194 (56..94 at plunge)
    for zc in clamp_zs:
        z = zc + DZ
        m.beam((474.5, 401.5, z), (545.5, 401.5, z), rect(19.0, 6.0))
        m.rigid((474.5, yl, z), (474.5, 401.5, z))
        m.rigid((545.5, yr, z), (545.5, 401.5, z))

    # HGH20CA block rigid links from carriage verticals (X=436, 584) to angle back legs (bolt lines +-16 mm)
    for xr in (436.0, 584.0):
        for z in bz:
            for xb in (xr - 16.0, xr + 16.0):
                m.rigid((xr, YC_V, z), (xb, YB, z))

    clamp_pts = [(474.5, yl, zc + DZ) for zc in clamp_zs] + [(545.5, yr, zc + DZ) for zc in clamp_zs]
    master = clamp_pts[0]
    for p in clamp_pts[1:]:
        m.beam(master, p, STIFF)
    bit = (510.0, 435.5, -75.0)
    m.beam(master, bit, STIFF)
    u = m.fr.solve([((m.n(bit), d), F)])
    return abs(float(u[6 * m.n(bit) + d]))

def v62_results():
    out = {}
    for F in (100.0, 200.0):
        out[f"{F:g}N"] = {ax: round(v62_deflection(F, dd), 4) for dd, ax in enumerate("XYZ")}
    return dict(
        bit_mm=[510.0, 435.5, -75.0],
        v6_2=out,
        v6_1=V61_ANGLE_CARRIAGE["v6_1"],
        v6_0=V61_ANGLE_CARRIAGE["v6_0"],
        note="v6.2 beam model: 200 mm Z angles, HGR20/HGH20CA at X=436/584 (148 mm spacing, 94.5 mm block c/c) on v6.1 angle carriage; excludes gantry, guides, screws and joints.",
    )

if __name__ == "__main__":
    _p = Path(__file__).with_name("steel-calcs.json")
    _data = json.loads(_p.read_text())
    _data["v6_2_hgh20_short_slide"] = v62_results()
    _p.write_text(json.dumps(_data, indent=2))
    print("v6.2 HGH20 short slide", json.dumps(_data["v6_2_hgh20_short_slide"]["v6_2"]))
