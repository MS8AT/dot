/* Original KVM cursor. All artwork is drawn here, no external assets. */
function renderMagic(t=-1,scale=1) {
 const c=document.createElement('canvas'), S=128, k=3*scale, a=58;
 c.width=c.height=S*k; const g=c.getContext('2d');g.scale(k,k);g.translate(a+.5,a+.5);
 const p=Math.max(0,t), clamp=x=>Math.max(0,Math.min(1,x)), ease=x=>1-Math.pow(1-clamp(x),3);
 const light=t<0?0:Math.sin(Math.PI*clamp(t));
 const path=(s,fill,edge,w=1)=>{let q=new Path2D(s);if(edge){g.strokeStyle=edge;g.lineWidth=w;g.stroke(q)}if(fill){g.fillStyle=fill;g.fill(q)}};
 const grad=(x1,y1,x2,y2,...colors)=>{const z=g.createLinearGradient(x1,y1,x2,y2);colors.forEach((col,i)=>z.addColorStop(i/(colors.length-1),col));return z};
 const glow=(x,y,r,color)=>{let q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,color);q.addColorStop(1,'rgba(0,165,255,0)');g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r)};
 const sparkle=(x,y,r,rot=0)=>{g.save();g.translate(x,y);g.rotate(rot);glow(0,0,1.65*r,'#69eaffcd');g.scale(r,r);
  path('M0 -1 Q.1 -.1 .76 0 Q.1 .1 0 1 Q-.13 .1 -.76 0 Q-.1 -.1 0 -1Z','#f4ffff','#0073e8',.25);g.restore()};
 g.lineCap='round';g.lineJoin='round';
 if(t>=0 && p<1) {
  g.save();
  g.globalAlpha=clamp((1-p)*3.1)*clamp((p+.02)*11);
  const radius=13+29*ease(2.25*p)+3.2*p;
  glow(0,0,radius+7,'#00bfff73');
  if(p<.44){g.save();g.globalAlpha*=1-p/.44;g.beginPath();g.arc(0,0,10+42*ease(p/.46),0,2*Math.PI);g.lineWidth=1.6;g.strokeStyle='#68edff';g.stroke();g.restore()}
  g.rotate(-.18+.36*ease(p));g.scale(radius/42,radius/42);
  const line='M0 -5 L0 -41 M-8 -31 L0 -23 L8 -31 M-4.5 -37 L0 -32.5 L4.5 -37 M-5 -21 L0 -16 L5 -21 M0 -13 L11.26 -6.5 L0 -5 L0 -13Z';
  for(let [col,w] of [['#024dcbcc',4.4],['#2dd9ff',2.9],['#f4ffff',1.22]]){
   g.save();for(let i=0;i<6;i++){g.rotate(Math.PI/3);path(line,null,col,w)}g.restore()
  }
  for(let i=0;i<6;i++){g.rotate(Math.PI/3);
   path('M0 -36.6 L2.4 -40 L0 -43 L-2.4 -40 Z','#b3faff','#1760bd',.95);
   sparkle(12.5,-21.7,3.75,.52)
  }
  g.restore();
  for(let i=0;i<12;i++){
    const z=clamp((p-.055*(i%4))/.84), d=14+(33+(i*13%9))*ease(z), theta=i*Math.PI/6+.3+z*.12;
    g.save();g.globalAlpha=Math.pow(Math.sin(Math.PI*z),.8);
    sparkle(Math.cos(theta)*d,Math.sin(theta)*d+5*z*z,2.1+(i%3)*1.05,theta+.5);
    g.restore()
  }
 }
 // Hexagonal blue crystal grip, bevels and ribbon of polished silver.
 g.save();g.rotate(Math.PI/4+.067);
 const shaft='M7 -2.7 L56 -3.4 L63 -2 L67 0 L63 2 L56 3.4 L7 2.7 Z';
 path(shaft,'#075bb4','#f1ffff',3.8);path(shaft,grad(26,-3.5,26,3.5,'#9cdfff','#3a9dff','#1055e6','#0927a3','#179ffc'),'#09286a',1.95);
 path('M10 -.85 L55 -1.52 L60 -.5 L56 -.17 Z','#d1faff');
 path('M15 1.5 L53 1.4 L59 1.1 L54 2.58 Z','#0c2987');
 for(const x of [14,45,55]){g.save();g.translate(x,0);path('M-1.1 -3.8 L1.35 -3.8 L1.35 3.8 L-1.1 3.8 Z',grad(0,-4,0,4,'#72acff','#fbffff','#70e5ff','#847ae9'),'#0c377c',1.15);g.restore()}
 for(const x of [24,30,36,48]){g.save();g.translate(x,0);path('M-2.4 2.7 Q.9 .3 1 -2.9',null,'#9efaff',1);g.restore()}
 path('M57.4 0 L62 -3.7 L69 0 L62 3.7Z','#8dfaff','#eaffff',3.3);
 path('M57.4 0 L62 -3.7 L69 0 L62 3.7Z','#2972ef','#0a378f',1.65);
 path('M58.7 0 L62 -2.75 L67.5 0Z','#b0ffff');
 path('M7 -2 L9 -5 L13 -2.8 L13 2.8 L9 5 L7 2Z',grad(9,-4,9,4,'#96ccff','#ffffff','#1ec4ff','#183dba'),'#14297c',1.45);
 g.restore();
 glow(0,0,15+5*light,'#1bdbffe9');g.save();g.scale(1+light*.13,1+light*.13);
 const star='M0 -12 L3.1 -4.4 L11.4 -3.9 L5 1.9 L7.1 10 L0 5.6 L-7.1 10 L-5 1.8 L-11.4 -3.9 L-3.1 -4.4Z';
 path(star,'#fff','#fff',3.8);path(star,grad(-5,-9,4,9,'#e4ffff','#68faff','#2fa2ff','#1740df'),'#0b378e',1.85);
 path('M0 -10.2 L0 0 L-3.05 -3.7Z M0 0 L9 -3.2 L4.5 1.6Z M0 0 L0 5 L-6.1 8.2Z','#e5ffff');
 path('M0 0 L2.75 -3.7 L0 -10Z M0 0 L-9 -3.2 L-4.35 1.2Z M0 0 L5.9 8.2 L0 5Z','#2882ff');
 path('M0 -4.1 L1 -1 L4.1 0 L1 1 L0 4.1 L-1 1 L-4.1 0 L-1 -1Z','#fff');g.restore();
 if(t<0||p>.78){g.save();g.globalAlpha=t<0?1:clamp((p-.78)/.22);sparkle(13,-12,4.3,.05);sparkle(-12,7,2.7);sparkle(18,-5,2.15);g.restore()}
 if(light>.01)glow(0,0,9*light,'#ffffffae');
 const result=document.createElement('canvas');result.width=result.height=S*scale;
 const ctx=result.getContext('2d');ctx.imageSmoothingQuality='high';ctx.drawImage(c,0,0,result.width,result.height);return result
}
