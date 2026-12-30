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
 d=load();ch=d['mixed']['X10_V6_Z10']
 fig=new_page('Steel Carriage and Z Slide — Thickness Calculations',
 'Full plunge, bit at Z = −75. Deflections in mm. Full calculations are in rebuild-notes.md.',num,total)
 rows=[]
 cases=[(f'{t} / {t}'+(' *' if int(t)<6 else ''),v) for t,v in d['thickness'].items()]
 cases += [('8 / 6 / 8',d['mixed']['X8_V6_Z8']),('10 / 6 / 10 — previous',ch)]
 for label,v in cases:
  r=v['result'];m=v['mass']
  row=[label,f"{m['x']:.2f}",f"{m['z']:.2f}",f"{r['Y']['xcarriage']:.4f}",f"{r['Y']['zslide']:.4f}",
       f"{r['Y']['total']/2:.4f}",f"{r['Y']['total']:.4f}",f"{r['X']['total']:.4f}",f"{r['Z']['total']:.4f}",f"{m['total']:.2f}"]
  if 'BUILD' in label: row=[(x,'#1d6b2f') for x in row]
  rows.append(row)
 table(fig,[.03,.59,.94,.32],
 ['X / Z (mm)','X kg','Z kg','Y: carriage @200','Y: slide @200','Y total @100','Y total @200','X total @200','Z total @200','Total kg'],
 rows,[.13,.075,.075,.13,.115,.105,.105,.09,.09,.085],fs=7.2,title='EARLIER STUDY — split 100×10 Z slide bars (superseded by Z slide B below)')
 fig.text(.03,.57,'* Not stocked as 100 mm flat bar. SA steel merchants list 100 mm flat in 6, 8, 10, 12, 20 and 25 mm. Columns give gross mass of the carriage and Z slide members.',fontsize=7,color='#333')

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
 v62=d['v6_2_hgh20_short_slide']; b100=v62['v6_2']['100N']; b200=v62['v6_2']['200N']
 o100=v62['v6_1']['100N']; o200=v62['v6_1']['200N']
 rows=[]
 for name,data in [('v6.2 HGH20 + 200 mm (BUILD), ',v62['v6_2']),('v6.1 HGH15 + 250 mm, ',v62['v6_1'])]:
  for force in ('100N','200N'):
   vals=[name+force.replace('N',' N')]+[f"{data[force][ax]:.4f}" for ax in 'XYZ']
   if name.startswith('v6.2'): vals=[(x,'#1d6b2f') for x in vals]
   rows.append(vals)
 fig.text(.515,.310,'v6.2 HGH20 + 200 mm Z SLIDE B — DEFLECTION AT THE BIT (mm)',fontsize=8.6,fontweight='bold',color=NAVY,va='top')
 table(fig,[.515,.175,.455,.12],['Load at the bit','X (mm)','Y (mm)','Z (mm)'],rows,[.48,.173,.173,.174],fs=7.0)

 block(fig,.03,.30,'v6.2 MODEL',[ 
 '200 mm Z angles, HGR20/HGH20CA at X=436/584 (over X blocks); bit at (510, 435.5, −75).',
 f"Y at 100 N: {b100['Y']:.4f} mm (v6.1 {o100['Y']:.4f} mm — 33% stiffer).",
 f"Z at 100 N: {b100['Z']:.4f} mm (v6.1 {o100['Z']:.4f} mm — 41% stiffer).",
 f"X at 100 N: {b100['X']:.4f} mm (v6.1 {o100['X']:.4f} mm).",
 f"Y stays within the 0.05 mm target up to about {100*0.05/b100['Y']:.0f} N (v6.1 about {100*0.05/o100['Y']:.0f} N).",
 'Excludes flex of gantry beam, guides, bearings, screws and router.',
 ],fs=7.1,step=.025)

 block(fig,.515,.163,'STEEL MASS',[
 'X carriage steel (2 angles, 3 verticals, 2 extensions, 16 sleeves): 7.391 kg',
 f'Z slide B: 2×100×75×6×200 angles = 3.224 kg (0.81 kg lighter than 250 mm)',
 f'Z slide B with strap, ties & 6 mm packer: 3.816 kg (+0.60 kg laser bracket)',
 'Bought steel: still 3 × 6 m lengths only (50×50×3 SHS, 20×6 flat, 19×2 tube).',
 ],fs=7.1,step=.024)

 ax=fig.add_axes([.03,.040,.46,.085]);ax.axis('off')
 ax.add_patch(plt.Rectangle((0,0),1,1,fc='#eef6ee',ec='#8eae8e',lw=.6,transform=ax.transAxes))
 ax.text(.03,.86,'BUILD v6.2: HGR20/HGH20CA on Z + 200 mm angles',fontsize=9,fontweight='bold',color='#1d6b2f',va='top')
 ax.text(.03,.48,'Z rails at 148 mm directly over X blocks; 300 mm HGR20 on 255 mm verticals.\n'
'No 100×10 flat bought; all 3 axes share HGR20 / HGH20CA.',fontsize=7.1,va='top',linespacing=1.4)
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
   elif n.startswith('X_carriage_horizontal'):colors[n]=[160,168,178,255]
   elif n.startswith(('Z_slide_angle','Z_router_strap_75','Z_lower_tie_75','Z_upper_tie_nut','Z_nut_bridge_6mm')):colors[n]=[222,184,60,255]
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
