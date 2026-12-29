"""First-principles SFU1605 drive check from mass-by-part.csv."""
import csv, json, math
from pathlib import Path

def masses(path):
    g = {}
    with open(path) as f:
        for r in csv.DictReader(f):
            if r['group'] != 'reference':
                g[r['group']] = g.get(r['group'], 0.0) + float(r['mass_kg'])
    return {k: round(v, 4) for k, v in g.items()}

K = 0.005 / (2 * math.pi * 0.90)  # Nm per N

def screw_torque(length, diameter=0.016, a=1.0):
    m = 7850 * math.pi * diameter**2 / 4 * length
    j = 0.5 * m * (diameter / 2)**2
    alpha = a * 2 * math.pi / 0.005
    return m, j, alpha, j * alpha

def calculate(g):
    mz = g['zslide']
    mx = g['xcar'] + g['zslide']
    my = g['gantry'] + mx
    a = 1.0
    cut = 200.0
    out = {'groups': g, 'K': K}
    # Z: weight + lift acceleration + cutting force + 20 N friction allowance.
    zw = mz * 9.81
    zs = screw_torque(0.30, a=a)[3]
    zf = zw + mz*a + cut + 20.0
    zt = zf*K + zs
    out['Z'] = dict(mass=mz, weight=zw, force=zf, screw=zs, torque=zt,
                    lift_torque=(zw+10)*K, available=2.2, sf=2.2/zt)
    for name,m,n,share in [('X',mx,1,1.0),('Y',my,2,0.6)]:
        fr = 0.05*m*9.81
        f = m*a + fr + cut
        # Y: worse motor takes 60% of the linear load.
        sc = screw_torque(1.0,a=a)[3]
        t = f*share*K+sc
        out[name] = dict(mass=m,motors=n,share=share,friction=fr,accel=m*a,
                         force=f,screw=sc,torque=t,available=1.5,sf=1.5/t)
    return out

if __name__ == '__main__':
    root=Path(__file__).resolve().parent
    print(json.dumps(calculate(masses(root/'mass-by-part.csv')),indent=2))
