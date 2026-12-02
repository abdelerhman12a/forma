# Hilal-style mall kiosk (generic red club). Z-up meters. python3 examples/gen_kiosk.py
import json
L=[];N=[]
def a(n,s): L.append(f"{n} = {s}");N.append(n)
CM={'shirt_red':(0.78,0.05,0.08),'shirt_white':(0.95,0.95,0.95),'shirt_black':(0.08,0.08,0.1),'shirt_gold':(0.85,0.65,0.1),'shirt_blue':(0.1,0.25,0.7)}
cols=list(CM)
P="[(-0.3,0),(0.3,0),(0.3,0.5),(0.55,0.6),(0.45,0.8),(0.2,0.7),(0.1,0.78),(-0.1,0.78),(-0.2,0.7),(-0.45,0.8),(-0.55,0.6),(-0.3,0.5)]"
def shirt(n,x,y,z,col,s=1.0):
    a(n,f"extrude2d({P},0,0.05) | scale({s},1,{s}) | rot(90,0,0) | move({x},{y},{z}) | mat('{col}',color={CM[col]},roughness=0.8)")
a('floor',"box(24,18,0.1,z0=-0.1) | mat('floor',color=(0.92,0.92,0.94),roughness=0.2)")
a('platform',"box(8,5.6,0.12,z0=0) | mat('platform',color=(0.16,0.17,0.2),roughness=0.5)")
# frame wall with header and TV (left)
a('frame',"box(4.0,0.35,3.1,at=(-2.4,1.2,0),z0=0.12) | mat('brand',color=(0.7,0.04,0.07),roughness=0.45)")
a('tv',"box(2.4,0.05,1.4,at=(-2.4,1.0,0),z0=1.0) | mat('screen',color=(0.05,0.07,0.12),roughness=0.1,metallic=0.4)")
a('peg',"box(2.4,0.04,1.0,at=(-2.4,1.0,0),z0=0.2) | mat('peg',color=(0.45,0.47,0.5),roughness=0.7)")
a('header',"text3d('CLUB STORE',height=0.4,depth=0.08) | rot(90,0,0) | move(-3.2,0.98,2.6) | mat('sign',color=(1,1,1),roughness=0.4)")
# black rail wall (right/back) with shirts on 2 rails
a('rwall',"box(4.2,0.3,2.7,at=(1.9,1.4,0),z0=0.12) | mat('blackwall',color=(0.06,0.06,0.08),roughness=0.6)")
a('rwall_frame',"box(4.4,0.38,0.2,at=(1.9,1.4,0),z0=2.82) | mat('brand',color=(0.7,0.04,0.07),roughness=0.45)")
for r,z in enumerate([0.9,1.8]):
    a(f'rail{r}',f"cyl(0.02,3.8,axis=x,at=(1.9,1.1,{z+0.82})) | mat('steel',color=(0.75,0.75,0.8),metallic=0.9,roughness=0.3)")
    for k in range(7):
        c=cols[(k+r*2)%5];shirt(f's{r}_{k}',0.25+k*0.52,1.1,z,c,0.75)
# freestanding double rack
for x in (0.9,3.1):
    pass
for i,x in enumerate((1.2,3.2)):
    a(f'post{i}a',f"cyl(0.025,1.7,at=({x-0.9},-0.9,0),z0=0.12) | mat('steel',color=(0.2,0.2,0.22),metallic=0.8,roughness=0.4)")
    a(f'post{i}b',f"cyl(0.025,1.7,at=({x+0.9},-0.9,0),z0=0.12) | mat('steel',color=(0.2,0.2,0.22),metallic=0.8,roughness=0.4)")
    a(f'bar{i}',f"cyl(0.02,1.8,axis=x,at=({x},-0.9,1.7)) | mat('steel',color=(0.75,0.75,0.8),metallic=0.9,roughness=0.3)")
    for k in range(4):
        c=cols[(k+i*2)%5];shirt(f'fs{i}_{k}',x-0.65+k*0.43,-0.9,0.95,c,0.7)
# benches with caps, 360 platform
a('bench1',"box(1.8,0.5,0.45,at=(3.0,-2.0,0),z0=0.12) | mat('bench',color=(0.08,0.08,0.1),roughness=0.4)")
a('bench2',"box(1.8,0.5,0.7,at=(3.0,-2.8,0),z0=0.12) | mat('bench',color=(0.08,0.08,0.1),roughness=0.4)")
for k in range(3): a(f'cap{k}',f"cyl(0.12,0.08,at=({2.4+k*0.6},-2.0,0),z0=0.57) | mat('shirt_red',color={CM['shirt_red']},roughness=0.8)")
a('disc',"cyl(0.8,0.1,at=(-1.0,-1.8,0),z0=0.12) | mat('brand',color=(0.7,0.04,0.07),roughness=0.4)")
# branded columns
a('col1',"cyl(0.45,3.6,at=(-5.6,1.5,0),z0=0) | mat('column',color=(0.85,0.85,0.9),roughness=0.4)")
a('col2',"cyl(0.55,3.6,at=(5.3,-0.5,0),z0=0) | mat('brand',color=(0.7,0.04,0.07),roughness=0.4)")
open('examples/kiosk.forma','w').write("\n".join(L)+"\n");json.dump(N,open('examples/kiosk.parts.json','w'))
