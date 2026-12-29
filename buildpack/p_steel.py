import sys, os, json
sys.path.insert(0,'..'); sys.path.insert(0,'.')
from pages_common import *
from p_tables import table
from drive_calcs import calculate, masses

ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))

def block(fig,x,y,title,lines,fs=7.5,step=.026):
 fig.text(x,y,title,fontsize=9,fontweight='bold',color=NAVY,va='top')
 y-=step*1.15
 for ln in lines:
  fig.text(x,y,ln,fontsize=fs,va='top',color='#111')
  y-=step

def load():
 return json.load(open(os.path.join(ROOT,'steel-calcs.json')))

def page_steel(num,total):
 d=load();ch=d['mixed']['X8_V8_Z10']
 fig=new_page('Steel Carriage and Z Slide — Thickness Calculations',
 'Full plunge, bit at Z = −75. Deflections in mm. Full calculations are in rebuild-notes.md.',num,total)
 rows=[]
 cases=[(f'{t} / {t}'+(' *' if int(t)<6 else ''),v) for t,v in d['thickness'].items()]
 cases += [('6 / 10',d['mixed']['X6_V6_Z10']),('8 / 10 — BUILD',ch)]
 for label,v in cases:
  r=v['result'];m=v['mass']
  row=[label,f"{m['x']:.2f}",f"{m['z']:.2f}",f"{r['Y']['xcarriage']:.4f}",f"{r['Y']['zslide']:.4f}",
       f"{r['Y']['total']/2:.4f}",f"{r['Y']['total']:.4f}",f"{r['X']['total']:.4f}",f"{r['Z']['total']:.4f}",f"{m['total']:.2f}"]
  if 'BUILD' in label: row=[(x,'#1d6b2f') for x in row]
  rows.append(row)
 table(fig,[.03,.59,.94,.32],
 ['X / Z (mm)','X kg','Z kg','Y: carriage @200','Y: slide @200','Y total @100','Y total @200','X total @200','Z total @200','Total kg'],
 rows,[.13,.075,.075,.13,.115,.105,.105,.09,.09,.085],fs=7.2,title='COMBINED 3D BEAM MODEL — deflection at bit for 100 N or 200 N')
 fig.text(.03,.57,'* Not stocked as 100 mm flat bar. Steel & Pipes 100 mm flat: 6, 8, 10, 12, 20 and 25 mm. Columns give gross mass of the carriage and Z slide members.',fontsize=7,color='#333')

 block(fig,.03,.535,'LOCAL BENDING AND TWISTING',[
 'E = 200 000 MPa; G = 77 000 MPa; bar width = 100 mm; span = 148 mm.',
 'I = b t³ / 12;    δ = F L³ / (192 E I);    θ = T L / (4 G J)',
 '6 mm:   I = 1800.0 mm⁴;   δ(200 N) = 0.0094 mm;   θ = 0.001387 rad',
 '8 mm:   I = 4266.7 mm⁴;   δ(200 N) = 0.0040 mm;   θ = 0.000593 rad',
 '10 mm:  I = 8333.3 mm⁴;   δ(200 N) = 0.0020 mm;   θ = 0.000308 rad',
 'Local twist uses T = 200 N × 100 mm at mid-span, both ends fixed.',
 ],fs=7.3,step=.027)

 rows=[]
 for t in ('4','5','6','8','10'):
  v=d['thickness'][t]['threads']
  rows.append([t]+[f"{v[n]['strip']/1000:.2f}" for n in ('M4','M5','M6')])
 rows.append([('Bolt 8.8 proof load','#16243d'),'5.09','8.24','11.66'])
 table(fig,[.515,.325,.455,.215],['Thread t (mm)','M4 strip kN','M5 strip kN','M6 strip kN'],rows,[.28,.24,.24,.24],fs=6.8)

 fig.text(.515,.55,'',fontsize=1)
 # Place heading independently above right table by using matching spacing.
 block(fig,.03,.335,'COMBINED MODEL AT THE BIT',[
 'At full plunge, bit lever ≈ 138 + 75 = 213 mm below lower Z blocks.',
 '8 / 10 mm at 200 N in Y: 0.0133 (carriage) + 0.0506 (Z slide)',
 '= 0.0639 mm. At 100 N: 0.0319 mm.',
 'Router weight, 1.8 × 9.81 = 17.66 N, adds about 0.0020 mm in Y.',
 'Split 10 mm Z slide: 0.0639 mm; solid 10 mm plate: 0.0586 mm.',
 'Excludes flex of gantry beam, guides, bearings, screws and router.',
 'M5 tapped through 8 mm: π × 5 × 8 × 0.5 × 141 MPa = 8859 N.',
 'Right table: tapped steel strips; a bolt with a nut uses the full nut.',
 'Counterbores: 3.5 mm in 8 mm leaves 4.5 mm; in 6 mm leaves 2.5 mm.',
 'Relief pockets: 4.2 mm deep; in 8 mm leaves 3.8 mm.',
 ],fs=7.3,step=.025)

 block(fig,.515,.30,'STEEL MASS',[
 'X: 83 050 mm² × 8 × 7.85×10⁻⁶ = 5.216 kg',
 'Z: 2 × 100 × 145 × 10 × 7.85×10⁻⁶ = 2.277 kg',
 ],fs=7.3,step=.026)

 ax=fig.add_axes([.515,.065,.455,.145]);ax.axis('off')
 ax.add_patch(plt.Rectangle((0,0),1,1,fc='#eef6ee',ec='#8eae8e',lw=.6,transform=ax.transAxes))
 ax.text(.03,.88,'BUILD: 8 mm X carriage + 10 mm Z slide',fontsize=9.5,fontweight='bold',color='#1d6b2f',va='top')
 ax.text(.03,.64,'Within 0.05 mm up to about 157 N in Y.\nNo compared thickness from 4 to 10 mm meets 0.05 mm at 200 N;\n10 mm throughout gives 0.0588 mm. The mix saves 1.30 kg.',fontsize=7.5,va='top',linespacing=1.4)
 return fig

def page_drive(num,total):
 from views import render,show_img
 from dlib import PM
 dr=calculate(masses(os.path.join(ROOT,'mass-by-part.csv')))
 fig=new_page('Steel Carriage Assembly and Drive Check','NEMA 23, 2.8 N·m holding torque; direct SFU1605, 5 mm lead, 90% efficiency; acceleration 1.0 m/s².',num,total)
 colors={};ps=[]
 for n,p in PM.items():
  if p['group'] in ('xcar','zslide'):
   ps.append(p)
   if n.startswith('X_carriage_vertical'):colors[n]=[70,120,170,255]
   elif n.startswith(('X_carriage_horizontal','Z_slide_')):colors[n]=[160,168,178,255]
   elif n.startswith('Z_rail_backing'):colors[n]=[205,145,65,255]
 # Two isometric views.
 for i,(az,title) in enumerate([(-55,'FRONT-LEFT ISOMETRIC'),(125,'REAR-RIGHT ISOMETRIC')]):
  img,pr=render(ps,elev=22,azim=az,width=1300,colors=colors)
  ax=fig.add_axes([.02+.49*i,.42,.47,.475]);show_img(ax,img,pr)
  ax.set_title(title,fontsize=8.5,fontweight='bold',loc='left',color=NAVY)
 g=dr['groups'];z,x,y=dr['Z'],dr['X'],dr['Y']
 rows=[
 ['X carriage group',f"{g['xcar']:.3f}",'Includes purchased Z motor; excludes Z slide'],
 ['Z slide group',f"{g['zslide']:.3f}",'Includes 1.8 kg router and laser'],
 ['Gantry group',f"{g['gantry']:.3f}",'Gantry only'],
 ['Total moved by X',f"{x['mass']:.3f}",f"{g['xcar']:.3f} + {g['zslide']:.3f}"],
 ['Total moved by Y',f"{y['mass']:.3f}",f"{g['gantry']:.3f} + {x['mass']:.3f}"],
 ]
 table(fig,[.03,.08,.43,.29],['Moving assembly','Mass (kg)','Contents'],rows,[.32,.18,.50],fs=7)
 block(fig,.49,.375,'TORQUE CHECK',[
 'T = F × 0.005 / (2π × 0.90) + torque to accelerate the screw.',
 f"Z, 500 mm/min: {z['weight']:.2f} weight + {z['mass']:.2f} accel. + 200 cutting + 20 friction",
 f"   = {z['force']:.2f} N → {z['torque']:.3f} N·m. Available 2.2 N·m: margin {z['sf']:.1f}×.",
 f"X, 2000 mm/min: {x['accel']:.2f} accel. + {x['friction']:.2f} friction + 200 cutting",
 f"   = {x['force']:.2f} N → {x['torque']:.3f} N·m. Available 1.5 N·m: margin {x['sf']:.1f}×.",
 f"Y, 2000 mm/min: {y['accel']:.2f} accel. + {y['friction']:.2f} friction + 200 cutting",
 f"   = {y['force']:.2f} N; 60% on one of two motors → {y['torque']:.3f} N·m.",
 f"   Available 1.5 N·m: margin {y['sf']:.1f}×.",
 'Running torques are estimates; confirm against the purchased motor curve.',
 ],fs=7.6,step=.028)
 return fig
