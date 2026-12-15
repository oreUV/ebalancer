// Echo Balancer | packaging study, mm. Preview with F5 in OpenSCAD.
// X forward, Y across, Z up. Origin is on floor behind rear tyre.
// All bodies are envelopes. No drilling pattern, wire paths or fabrication joints.
// Replace estimates with measured dimensions. Inspect with layers hidden.
wheelbase=172;
rearX=35;
frontX=rearX+wheelbase;
omniThickness=20;
couplerGap=17; // exposed length, from motor face to nearest wheel face
encoderLength=72;
encoderDiameter=26;
rearWidth=24;
boLength=57;
boWidth=23;
pack=[110,34,32];
packY=0;
pcb=[138,66,4];
showBridge=true;
showPack=true;
showFrame=true;
showLimit=false;
$fn=72;
navy="#193448"; steel="#617988"; blue="#256da5"; green="#008575";
module block(p,size,c){color(c) translate(p) cube(size);}
module shaft(p,rot,h,d,c){color(c) translate(p) rotate(rot) cylinder(h=h,d=d);}
face=frontX-omniThickness/2-couplerGap;
tail=face-encoderLength;
endX=frontX+7;
echo("Approximate longitudinal gap between motor envelopes",tail-rearX-boLength);
echo("Battery to bridge underside",118-74-pack[2]);
echo("Bare board side margin if centred",(100-pcb[1])/2);
if(showLimit) %translate([-7.5,-50,0]) cube([250,100,230]);
shaft([rearX,rearWidth/2,32.5],[90,0,0],rearWidth,65,navy);
shaft([rearX,rearWidth/2+1,32.5],[90,0,0],rearWidth+2,40,steel);
shaft([rearX,0,32.5],[90,0,0],rearWidth/2+4,6,"silver");
block([rearX,-rearWidth/2-3-boWidth,22],[boLength,boWidth,21],"goldenrod");
block([rearX+30,-rearWidth/2-3-boWidth,43],[7,boWidth,27],steel);
shaft([tail,0,29],[0,90,0],encoderLength,encoderDiameter,steel);
shaft([face,0,29],[0,90,0],couplerGap,10,"silver");
shaft([frontX-omniThickness/2,0,29],[0,90,0],omniThickness,58,navy);
shaft([frontX+omniThickness/2,0,29],[0,90,0],1,35,steel);
// Simplified hanging bracket, adapt to kit L clamp
block([face-13,-10,29+encoderDiameter/2],[5,20,41-encoderDiameter/2],steel);
if(showFrame){
 block([12,-30,70],[endX-12,60,4],navy);
 for(y=[-30,26]){
 block([12,y,60],[68,4,10],steel);
 block([endX-61,y,62],[56,4,8],steel);
 }
}
for(s=[-1,1]){
 block([98,s>0?27:-31,44],[45,4,24],blue);
 for(x=[108,133]) shaft([x,31*s,56],[-90*s,0,0],16,16,"silver");
 block([100,s>0?24:-27,61],[41,3,9],steel);
}
block([endX,-22.5,64],[4,45,24],blue);
for(y=[-13,13]) shaft([endX+4,y,76],[0,90,0],17,16,"silver");
if(showPack) block([105-pack[0]/2,packY-pack[1]/2,74],pack,"gold");
if(showBridge){
 for(x=[29,172],y=[-25,20]) block([x,y,74],[5,5,44],steel);
 block([24,-30,118],[160,60,4],navy);
 for(x=[44,162],y=[-24,24]) shaft([x,y,122],[0,0,0],20,5,"ivory");
 block([105-pcb[0]/2,-pcb[1]/2,142],pcb,green);
 block([77,-10,142+pcb[2]],[48,20,13],blue);
 // Example IMU location and switch volume only
 block([95,-12,122],[25,24,6],green);
 block([13,-9,74],[15,18,18],"tomato");
}
