"""EB-01 R5. Coordinates in mm: X rear to nose, Y transverse, Z up."""
from pathlib import Path
import json, csv, math
from types import SimpleNamespace
import cadquery as cq
import trimesh
root=Path(__file__).resolve().parent
p=SimpleNamespace(**json.loads((root/'dimensions.json').read_text()))
dest=root/'Build'
for sub in ['STEP','STL','Assembly']: (dest/sub).mkdir(exist_ok=True,parents=True)
def block(x,y,z,a,b,c,r=0,axis='Z'):
    q=cq.Workplane('XY').box(a,b,c,centered=False)
    if r:q=q.edges('|'+axis).fillet(r)
    return q.val().translate((x,y,z))
X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
def cyl(x,y,z,d,h,v=Z):return cq.Solid.makeCylinder(d/2,h,(x,y,z),v)
def cut(s,*tools):
    for c in tools:s=s.cut(c)
    return s.clean()
def join(s,*things):
    for t in things:s=s.fuse(t)
    return s.clean()
def window(points):
    return cq.Workplane('XZ').polyline(points).close().extrude(80,both=True).edges('|Y').fillet(3).val()
parts={}; refs={}
graphite=(.21,.25,.29); orange=(1,.38,.055); silver=(.64,.69,.74)
def add(name,shape,move,rot=None,col=graphite):
    assert shape.isValid() and len(shape.Solids())==1,name
    parts[name]=(shape.Solids()[0],move,rot,col)
def ref(name,shape,col=silver):refs[name]=shape,col
w=p.deck_width/2; t=p.deck_thickness; g=p.rail_thickness
z=p.deck_floor_z; u=z+t+p.battery_bay_height; n=p.omni_x+5
C=p.m3_clearance; P=p.m3_pilot; tie=p.tie_slot_width
A=p.rear_axle_x; R=p.rear_diameter/2; B=A-p.bo_body_before_axle
by=p.bo_offset_to_inner_face; bw=p.bo_width; bz=R+p.bo_top_above_axle
boX=[B+p.bo_mount_end_inset,B+p.bo_length-p.bo_mount_end_inset]; boY=(by+w)/2
F=p.omni_x-p.omni_thickness/2-p.coupler_exposed; E=F-p.encoder_length
H=p.omni_diameter/2; rad=p.encoder_diameter/2+p.saddle_radial_gap
mx=[E+p.saddle_rear_inset,F-p.saddle_front_inset]; sx=p.side_sensor_x; sz=p.side_sensor_z; nz=p.nose_sensor_z
sw=p.sensor_board_width; sh=p.sensor_board_height; sp=p.sensor_pitch
bottom=[20,n-27]; top=[27,n-20]; noseX=n-8
lz=z+t+5; hz=u-5
assert by>p.rear_tire_width/2 and by+5<=boY<=w-5,'BO mounting land too narrow'
assert p.battery_width+9<2*w and p.battery_height+3<p.battery_bay_height
assert p.sensor_bore<sp-tie-1 and p.encoder_length>42
assert z>max(2*H+3,2*R+2) and z-bz>=22 and z-H-rad>21
assert nz-sh/2-6>2*H and sz+sh/2+4<z and sz-sh/2>10
assert u-10>nz+23 and n-16>bottom[-1]+7
assert w+g<48 and sw/2<w-4
# Deck bosses are tapped from outside. Top deck prints upside down.
for upper,stations,bz0,joint in [(False,bottom,z,lz),(True,top,u,hz)]:
    deck=block(12,-w,bz0,n-18 if not upper else n-16,2*w,t,2)
    for x in stations:
        for y in (-w,w-12):
            boss=block(x-7,y,u-10 if upper else z+t,14,12,10)
            deck=join(deck,cut(boss,cyl(x,y-1,joint,P,14,Y)))
    if not upper:
        for x,y in [(i,boY) for i in boX]+[(i,0) for i in mx]:
            d=p.countersink_diameter; h=(d-C)/2
            deck=cut(deck,cyl(x,y,z-1,C,t+2),cq.Solid.makeCone(C/2,d/2,h,(x,y,z+t-h),Z))
        for x in (B+p.bo_length+8,F-36):
            for s in (-1,1):
                deck=cut(deck,block(x-p.strap_slot_length/2,s*(p.battery_width/2+3)-1.6,z-1,p.strap_slot_length,3.2,t+2))
        add('01_Battery_deck',deck,(0,0,0))
    else:
        deck=join(deck,block(p.pcb_center_x-p.pcb_length/2,-p.pcb_width/2,u+t,p.pcb_length,p.pcb_width,3,2))
        for x in [p.pcb_center_x+i*p.pcb_hole_pitch_x/2 for i in (-1,1)]:
            for y in (-p.pcb_hole_pitch_y/2,p.pcb_hole_pitch_y/2):
                assert 35+C/2<x<n-27-C/2 and abs(y)<p.pcb_width/2-C/2-1
                deck=cut(deck,cyl(x,y,u-1,C,t+5))
        for i in (-1,1):
            for j in (-1,1):
                deck=cut(deck,cyl(110+i*p.imu_hole_pitch_x/2,j*p.imu_hole_pitch_y/2,u-1,p.imu_hole_diameter,t+5))
            for x in (69,151):deck=cut(deck,block(x-5,i*(w-8)-2,u-1,10,4,t+5))
        deck=cut(deck,block(26-p.switch_cut_x/2,-p.switch_cut_y/2,u-1,p.switch_cut_x,p.switch_cut_y,t+2))
        add('02_Electronics_bridge',deck,(0,0,75),('X',180))
# Twin side panels. A small cable tie between cans retain each board.
def ports(s,x,y,h,front=False):
    for i in (-1,1):
        a=i*sp/2; b=h+i*(sh/2+2.5)
        s=cut(s,cyl(x-1,a,h,p.sensor_bore,10,X) if front else cyl(x+a,y-1,h,p.sensor_bore,g+2,Y))
        for k in (0,):
            j=0
            s=cut(s,block(x-1,j-tie/2,b-1,10,tie,2) if front else block(x+j-tie/2,y-1,b-1,tie,g+2,2))
    return s
rail=block(12,w,z,n-12,g,u+t-z,4,'Y')
rail=join(rail,block(sx-sw/2-6,w,sz-sh/2-6,sw+12,g,z-sz+sh/2+9,3,'Y'))
lo=z+9; hi=u+t-9
for pts in [[(29,lo),(70,lo),(48,hi)],[(56,hi),(100,hi),(78,lo)],[(86,lo),(137,lo),(110,hi)],[(119,hi),(163,hi),(145,lo)],[(155,lo),(n-37,hi),(n-35,lo)]]:
    rail=cut(rail,window(pts))
for x,h in [(i,lz) for i in bottom]+[(i,hz) for i in top]+[(noseX,nz+2),(noseX,nz+18)]:
    rail=cut(rail,cyl(x,w-1,h,C,g+2,Y))
rail=ports(rail,sx,w,sz)
add('03_Rail_plusY',rail,(0,55,0),('X',90))
add('04_Rail_minusY',rail.mirror('XZ'),(0,-55,0),('X',90))
nose=block(n,-w,nz-sh/2-6,5,2*w,sh/2+29,3,'X')
for y in (-w,w-6):
    tab=block(n-15,y,nz-4,15,6,27,2,'Y')
    for h in [nz+2,nz+18]:tab=cut(tab,cyl(noseX,y-1,h,P,12,Y))
    nose=join(nose,tab)
add('05_Nose',ports(nose,n,0,nz,True),(55,0,0),('Y',90),orange)
# Wheel-facing opening. Coordinates stay registered to the existing deck.
L=p.bo_length+p.bo_tab_extension+3
D=p.bo_pocket_depth
floor=R-12
roof=R+12
left=B-p.bo_tab_extension-2.5
back=by+D
shim=D-bw-p.bo_shim_clearance
assert shim>0 and p.bo_height<=24 and back+3<49
bo=block(left-2.5,by,floor-2.5,L+5,D+3,29)
bo=cut(bo,block(left,by-1,floor,L,D+1,24))
for x in boX:
    bo=join(bo,block(x-6,by,roof+2.5,12,14,z-roof-2.5))
    bo=cut(bo,cyl(x,boY,z-13,P,14))
# Open-ended terminal relief on the forward end
bo=cut(bo,block(left+L-1,by-1,R-p.wire_hole_d/2,5,bw+2,p.wire_hole_d))
# Retaining tie crosses both skins beyond the tire
for h in [floor-3,roof-1]:
    bo=cut(bo,block(B+45,by+bw-1,h,tie,3,5))
# Backing plate with a pilot for the tab screw, accessed from wheel side
pad=block(left+1,back-shim,floor+.25,L-2,shim,23.5)
pad=cut(pad,block(B+44,back-shim-1,floor,7,3,25))
tx=B-p.bo_tab_extension+p.bo_screw_from_rear
tz=R+p.bo_screw_above_axle
assert left+3+C/2<tx<left+L-1-C/2 and math.hypot(tx-A,tz-R)>C/2+2.75 and floor+3<tz<roof-3
pad=cut(pad,cyl(tx,back-shim-1,tz,C,shim+2,Y))
bo=cut(bo,cyl(tx,back-1,tz,C,6,Y))
add('06_Rear_BO_cradle',bo,(0,28,-20),('X',90),orange)
add('11_BO_spacer',pad,(0,-35,-20),('X',90),silver)
ref('BO_shaft_reference',cyl(A,p.rear_tire_width/2,R,5.5,by-p.rear_tire_width/2,Y))
for i,x in enumerate(mx):
    pitch=p.clamp_bolt_pitch
    half=pitch/2+4
    assert pitch/2-C/2>rad+1 and half<48
    saddle=block(x-8,-half,H,16,2*half,z-H)
    cap=block(x-8,-half,H-rad-4,16,2*half,rad+4-p.clamp_gap)
    bore=cyl(x-9,0,H,2*rad,18,X)
    saddle=cut(saddle,bore,cyl(x,0,z-13,P,14))
    cap=cut(cap,bore)
    for y in [-pitch/2,pitch/2]:
        saddle=cut(saddle,cyl(x,y,H-1,P,12))
        # Recess puts the M3 screw head close to the split plane.
        cap=cut(cap,cyl(x,y,H-rad-5,C,rad+6),cyl(x,y,H-rad-5,6.5,rad+1))
    add('0'+str(7+i)+'_Encoder_saddle_'+str(i+1),saddle,(0,0,-34),('Y',90),orange)
    add(f'{9+i:02d}_Encoder_cap_{i+1}',cap,(0,0,-64),('Y',90),orange)
# Simplified hardware envelopes. These are references only.
dark=(.1,.12,.15); green=(.04,.45,.36); blue=(.05,.34,.66)
ref('Rear_tire',cyl(A,-p.rear_tire_width/2,R,2*R,p.rear_tire_width,Y),dark)
ref('BO_motor',block(B-p.bo_tab_extension,by,bz-p.bo_height,p.bo_length+p.bo_tab_extension,bw,p.bo_height),(.95,.65,.1))
ref('Omni',cyl(F+p.coupler_exposed,0,H,2*H,p.omni_thickness,X),dark)
ref('Coupler',cyl(F,0,H,12,p.coupler_exposed,X))
assert 0 < p.encoder_total_length-p.encoder_length <= p.coupler_exposed, 'Check shaft projection and coupling length'
ref('Encoder',cyl(E,0,H,p.encoder_diameter,p.encoder_length,X))
ref('Pack',block(p.battery_center_x-p.battery_length/2,-p.battery_width/2,z+t,p.battery_length,p.battery_width,p.battery_height,3),dark)
ref('PCB',block(p.pcb_center_x-p.pcb_length/2,-p.pcb_width/2,u+t+3+p.pcb_spacer,p.pcb_length,p.pcb_width,p.pcb_height),green)
# PCB envelope includes the Nano.
ref('IMU',block(97,-10,u+t+6,26,20,6),blue)
for i in (-1,1):
    ref('Side_board'+str(i),block(sx-sw/2,w-2 if i==1 else -w,sz-sh/2,sw,2,sh),blue)
    for k in (-1,1):ref('Side_can'+str(i)+'_'+str(k),cyl(sx+k*sp/2,i*w,sz,16,p.sensor_can_length,(0,i,0)))
    ref('Nose_can'+str(i),cyl(n,i*sp/2,nz,16,p.sensor_can_length,X))
ref('Nose_board',block(n-2,-sw/2,nz-sh/2,2,sw,sh),blue)
allitems={k:(s,col) for k,(s,_,_,col) in parts.items()}|refs
errors=[]; report=[]
for a,(sa,_) in allitems.items():
    for b,(sb,_) in allitems.items():
        if a>=b:continue
        aa=sa.BoundingBox(); bb=sb.BoundingBox()
        if any(getattr(aa,k+'max')<=getattr(bb,k+'min')+1e-5 or getattr(bb,k+'max')<=getattr(aa,k+'min')+1e-5 for k in 'xyz'):continue
        v=sa.intersect(sb).Volume()
        if v>0.001:errors.append(f'Overlap {a} / {b}: {v:.3f} mm3')
bounds=cq.Compound.makeCompound([s for s,c in allitems.values()]).BoundingBox()
dims=[bounds.xlen,bounds.ylen,bounds.zlen]
report.append('Model extents with simplified hardware, mm: '+' x '.join(f'{a:.2f}' for a in dims))
if any(a>=b for a,b in zip(dims,[250,100,230])):errors.append('Envelope exceeds competition limits')
if errors:raise ValueError(str(errors))
report.append('No positive-volume overlaps above 0.001 mm3 between modeled components. Hardware, cable paths, ties and tolerances require physical checks.')
rows=[]
for name,(s,move,rot,col) in parts.items():
    print(name,flush=True)
    cq.exporters.export(s,str(dest/'STEP'/(name+'.step')))
    axis,deg=rot or ('X',0)
    out=s.rotate((0,0,0),dict(X=X,Y=Y,Z=Z)[axis],deg)
    bb=out.BoundingBox(); out=out.translate((-bb.xmin,-bb.ymin,-bb.zmin))
    path=dest/'STL'/(name+'.stl')
    out.exportStl(str(path),tolerance=.03,angularTolerance=.12,relative=False)
    mesh=trimesh.load_mesh(path)
    assert mesh.is_volume and mesh.body_count==1 and abs(mesh.volume-s.Volume())/s.Volume()<.002,name
    check=cq.importers.importStep(str(dest/'STEP'/(name+'.step'))).val()
    assert check.isValid() and abs(check.Volume()-s.Volume())<.01
    rows.append([name,1,*[round(i,2) for i in mesh.extents],round(s.Volume()/1000,2)])
for label in ['Chassis','Exploded','Fit_study']:
    assy=cq.Assembly(name='EB01_'+label)
    for name,(s,col) in allitems.items():
        if name not in parts and label!='Fit_study':continue
        if label=='Exploded':s=s.translate(parts[name][1])
        assy.add(s,name=name,color=cq.Color(*col))
    path=dest/'Assembly'/(label+'.step')
    assy.save(str(path))
    a=cq.importers.importStep(str(path)).val()
    assert a.isValid() and len(a.Solids())==(len(allitems) if label=='Fit_study' else len(parts))
report.append('Individual STEPs reimported. Assembly solid counts checked. STL files each contain one watertight volume.')
with (dest/'Parts.csv').open('w',newline='') as f:
    wr=csv.writer(f);wr.writerow(['Item','Qty','Print X mm','Print Y mm','Print Z mm','Solid cm3']);wr.writerows(rows)
(dest/'Checks.txt').write_text('\n'.join(report))
print(*report,sep='\n')






