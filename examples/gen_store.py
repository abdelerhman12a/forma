# generates examples/legends_store.forma  (Z-up meters)  room 12 x 9 x 3.6
L=[]
def a(s): L.append(s)
W,D,H=12,9,3.6
a(f"floor = box({W},{D},0.1,z0=-0.1) | mat('floor',color=(0.8,0.8,0.84),roughness=0.25)")
a(f"back = box({W},0.2,{H},at=(0,{D/2},0),z0=0) | mat('backwall',color=(0.55,0.04,0.07),roughness=0.8)")
a(f"left = box(0.2,{D},{H},at=(-{W/2},0,0),z0=0) | mat('wall',color=(0.93,0.93,0.95),roughness=0.9)")
a(f"ceil = box({W},{D},0.1,z0={H}) | mat('ceil',color=(0.95,0.95,0.97),roughness=0.9)")
# shirt rail wall (back): 3 rails, shirts hanging
CMAP={'shirt_red':(0.78,0.05,0.08),'shirt_white':(0.95,0.95,0.95),'shirt_black':(0.08,0.08,0.1),'shirt_green':(0.05,0.45,0.2),'shirt_gold':(0.85,0.65,0.1),'shirt_blue':(0.1,0.25,0.7)}
def shirt(x,y,z,name,rotz=0):
    return (f"extrude2d([(-0.3,0),(0.3,0),(0.3,0.5),(0.55,0.6),(0.45,0.8),(0.2,0.7),(0.1,0.78),(-0.1,0.78),(-0.2,0.7),(-0.45,0.8),(-0.55,0.6),(-0.3,0.5)],0,0.05)"
            f" | rot(90,0,0) | move({x},{y},{z}) | mat('{name}',color={CMAP[name]},roughness=0.8)")
cols=[('shirt_red',(0.78,0.05,0.08)),('shirt_white',(0.95,0.95,0.95)),('shirt_black',(0.08,0.08,0.1)),('shirt_green',(0.05,0.45,0.2)),('shirt_gold',(0.85,0.65,0.1)),('shirt_blue',(0.1,0.25,0.7))]
names=[];i=0
for row,z in enumerate([0.9,1.8]):
    a(f"rail{row} = cyl(0.025,{W-1.5},axis=x,at=(0,{D/2-0.45},{z+0.8})) | mat('steel',color=(0.75,0.75,0.8),metallic=0.9,roughness=0.3)"); names.append(f"rail{row}")
    for k in range(10):
        n,c=cols[(k+row*2)%6]
        a(f"s{i} = {shirt(-5+k*1.05,D/2-0.45,z,n)}"); names.append(f"s{i}"); i+=1
# colour table
for n,c in cols: pass
# left wall shelving with folded stacks
for row,z in enumerate([0.5,1.2,1.9]):
    a(f"sh{row} = box(0.5,{D-2},0.05,at=(-{W/2}+0.35,0,{z})) | mat('wood',color=(0.8,0.6,0.4),roughness=0.6)"); names.append(f"sh{row}")
    for k in range(6):
        n,c=cols[(k+row)%6]
        a(f"f{row}_{k} = box(0.35,0.5,0.18,at=(-{W/2}+0.4,{-3+k*1.15},{z+0.115})) | bevel(vertical,0.02,segs=1) | mat('{n}',color={CMAP[n]},roughness=0.8)"); names.append(f"f{row}_{k}")
# central display tables with shirts on stands
for k,x in enumerate([-3,0,3]):
    a(f"tb{k} = cyl(0.9,0.75,at=({x},-0.5,0),z0=0) | mat('wood',color=(0.8,0.6,0.4),roughness=0.5)"); names.append(f"tb{k}")
    n,c=cols[k*2%6]
    a(f"ts{k} = {shirt(x,-0.5,0.8,n)}"); names.append(f"ts{k}")
# brand column + counter + sign
a(f"col = box(0.8,0.8,{H},at=(5.4,2.5,0),z0=0) | mat('wall',color=(0.78,0.05,0.08),roughness=0.5)"); names.append("col")
a(f"counter = box(3.2,0.9,1.05,at=(3.5,-1.2,0),z0=0) | bevel(vertical,0.05,segs=2) | mat('counter',color=(0.12,0.12,0.15),metallic=0.3,roughness=0.4)"); names.append("counter")
a(f"sign = text3d('LEGENDS STORE',height=0.6,depth=0.08) | rot(90,0,0) | move(-2.0,{D/2-0.12},3.0) | mat('sign',color=(1,1,1),roughness=0.4)"); names.append("sign")
pass
open('examples/legends_store.forma','w').write("\n".join(L)+"\n")
import json
json.dump(['floor','back','left','ceil']+names, open('examples/legends_store.parts.json','w'))
