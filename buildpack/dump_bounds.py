import sys, pickle
sys.path.insert(0, '.')
import build_model as bm
res = bm.build_router('A')
rows=[]
for p in res['PARTS']:
    b = p['mesh'].bounds
    rows.append((p['name'], p['group'], p['material'], [round(float(v),2) for v in b.flatten()], len(p['mesh'].faces)))
    print(f"{p['name']:62s} {p['group']:6s} " + " ".join(f"{v:8.2f}" for v in b.flatten()))
pickle.dump([dict(name=p['name'], group=p['group'], material=p['material'], color=p['color'], mesh=p['mesh']) for p in res['PARTS']], open('buildpack/parts_A.pkl','wb'))
