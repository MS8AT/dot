// Seven ice crystals. Positive wheel delta travels up.
function renderFlake(n) {
 const c=document.createElement('canvas');c.width=c.height=96;
 const g=c.getContext('2d');g.scale(4,4);g.translate(12,12);g.rotate([.12,.28,-.18,.38,.04,-.37,.23][n]);
 const r=[.68,1,.84,.72,.96,.81,.66][n];g.scale(r,r);
 g.lineJoin=g.lineCap="round";
 let branch=new Path2D("M0 0V-10 M-3.1 -7.5 L0 -4.3 L3.1 -7.5 M0 -8.7 L1 -10 L0 -11 L-1 -10Z");
 for(const [col,width] of [['#1562c9',3.2],['#57ddff',2.1],['#f3ffff',1.08]]) {
  g.lineWidth=width;g.strokeStyle=col;
  for(let i=0;i<6;i++){g.stroke(branch);g.rotate(Math.PI/3)}
 }
 g.fillStyle='#fff';g.beginPath();g.arc(0,0,2,0,Math.PI*2);g.fill();
 const ans=document.createElement('canvas');ans.width=ans.height=24;
 const k=ans.getContext('2d');k.imageSmoothingQuality='high';k.drawImage(c,0,0,24,24);return ans
}
function flight(ctx,flakes,dir,elapsed,held) {
 for(let i=0;i<7;i++){
  const delay=[.18,.065,.12,0,.19,.09,.23][i], z=elapsed-delay;
  if(z<0)continue;
  const life=.77, lap=Math.floor(z/life);
  if(lap>0 && lap*life>held+.015)continue;
  const t=(z-lap*life)/life;
  const x=(i-3)*25+3.7*Math.sin(i+t*3.85),y=dir*(7+74*t);
  ctx.globalAlpha=Math.min(1,(1-t)*4,t*8+.22);
  ctx.drawImage(flakes[i],84+x,84+y);
 }
 ctx.globalAlpha=1;
}
