"use strict";
const $ = id => document.getElementById(id);
const names = {human:"Вы", moroz:"Дед Мороз", sneg:"Снегурочка"};
const canvas = $("fieldCanvas"), ctx = canvas.getContext("2d");
const sprites = Array.from({length:25}, (_,i)=>renderMagic(i ? (i-1)/24 : -1,2));
const crystals = Array.from({length:7}, (_,i)=>renderFlake(i));
const position = {x:50, y:56}, target = {...position};
let current, pulse = -Infinity, snow = null, pending = false, ended = false;
let lastResponse = 0, online = false, lastWheel = 0, lastPaint = 0;
function requestPaint(){
  if (!pending) {pending = true; requestAnimationFrame(paint)}
}
function paint(t){
  pending = false;
  const w = canvas.clientWidth, h = canvas.clientHeight;
  if (!w || !h) return;
  const density = Math.min(2, devicePixelRatio || 1);
  if (canvas.width !== Math.round(w*density) || canvas.height !== Math.round(h*density)){
    canvas.width = Math.round(w*density); canvas.height = Math.round(h*density)
  }
  ctx.setTransform(density,0,0,density,0,0);
  ctx.clearRect(0,0,w,h);
  if (ended || !online || current.stopped) return;
  const f = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 1 :
    1-Math.exp(-Math.min(45,t-lastPaint)/55);
  lastPaint=t;
  let moving=false;
  for(const axis of ["x","y"]){
    const delta=target[axis]-position[axis];
    if (Math.abs(delta)>.04){position[axis]+=delta*f;moving=true}
    else position[axis]=target[axis];
  }
  const x=w*position.x/100,y=h*position.y/100;
  const size=Math.min(1.6,Math.max(.88,w/490));
  const phase=Math.max(0,(t-pulse)/940);
  ctx.save();ctx.translate(x,y);ctx.scale(size,size);
  if(snow){
    ctx.save();ctx.translate(-96,-96);
    flight(ctx,crystals,snow.dir,Math.max(0,t-snow.start)/1000,(snow.last-snow.start)/1000);
    ctx.restore();
    if(t-snow.last>1050)snow=null;
  }
  ctx.scale(x>w-65*size?-1:1,y>h-65*size?-1:1);
  ctx.drawImage(sprites[phase<1?1+Math.floor(phase*24):0],-58.5,-58.5,128,128);
  ctx.restore();
  if (phase<1 || snow || moving) requestPaint();
}
new ResizeObserver(requestPaint).observe(canvas);
function effect(e){
  const t=performance.now();
  if (e.action==="press") pulse=t;
  if (e.action==="scroll"){
    const dir=e.direction==="down"?1:-1;
    if(!snow || snow.dir!==dir || t-snow.last>300) snow={dir,start:t,last:t};
    else snow.last=t;
  }
  if (e.action==="stop" || e.action==="take" || e.action==="timeout"){
    snow=null;pulse=-Infinity;
  }
  requestPaint();
}
function description(e){
  const transfer=e.target==="moroz"?"Ход у Деда Мороза":"Ход у Снегурочки";
  return ({start:"Поле готово. Попробуйте палочку на картинке.",
    move:"Палочка переместилась", press:"Нажатие · одна снежинка",
    scroll:(e.direction==="down"?"Вниз":"Вверх")+" · семь снежинок · "+e.before+" → "+e.row,
    demo:"Начало показа · "+transfer,grant:transfer,pass:transfer,release:"Ход вернулся к вам",
    take:"Ход снова у вас",timeout:"Время вышло или связь прервалась. Ход у вас.",
    cancel:"Показ прерван. Ход у вас.",stop:"Поле остановлено",resume:"Поле снова доступно"})[e.action];
}
function updateLog(events){
  $("events").replaceChildren(...events.slice(-4).reverse().map(e=>{
    const li=document.createElement("li");
    const clock=document.createElement("time"), who=document.createElement("strong");
    const message=document.createElement("span");
    const local=new Date();
    local.setUTCHours(...e.utc.split(":").map(Number));
    clock.textContent=local.toLocaleTimeString("ru-RU",{hour12:false});
    who.textContent=names[e.role];who.className=e.role;message.textContent=description(e);
    li.append(clock,who,message);return li;
  }))
}
function own(){return online && current?.owner==="human" && !current.stopped}
function refresh(s){
  const fresh=!current || current.session!==s.session;
  if (!fresh && current.seq>s.seq) return;
  const changed=fresh || current.seq!==s.seq;
  if(changed){
    if(fresh || s.owner!=="human" || current?.owner!=="human"){
      target.x=s.x;target.y=s.y;
    }
    if(!fresh) s.events.filter(e=>e.id>current.seq).forEach(effect);
    updateLog(s.events);
  }
  current=s;online=true;
  $("online").textContent="На связи";$("online").classList.add("ok");
  $("fieldOwner").textContent=own()?"Ваш ход":s.stopped?"Пауза":names[s.owner];
  $("count").textContent="Нажатий · "+s.presses;
  $("row").textContent="Строка "+s.row;
  $("pause").hidden=!s.stopped;
  $("pause").textContent="Поле остановлено";
  $("timer").textContent=s.owner==="human"?"":s.seconds+" с";
  $("stop").disabled=s.stopped;
  $("take").hidden=s.stopped;
  $("resume").hidden=!s.stopped;
  $("resume").disabled=!s.stopped;
  $("quit").disabled=false;
  $("duet").querySelector("span").textContent=s.demo?"Идёт показ…":"Показать вдвоём";
  for (const id of ["moroz","sneg","press","up","down","duet"]) $(id).disabled=!own();
  for (const id of ["moroz","sneg"]){
    const active=id===s.owner;
    $(id).classList.toggle("on",active);
    $(id).querySelector("small").textContent=active?"Управляет палочкой":own()?"Передать ход":"Ждёт хода";
    $(id).querySelector("b").textContent=active?"✦":own()?"→":"";
  }
  $("take").disabled=s.owner==="human" || s.stopped;
  $("notice").textContent=s.stopped?"Все команды приостановлены.":own()?
    "Нажмите на картинку или прокрутите колёсико. Можно дать ход агенту.":
    s.demo?"Смотрите, как агенты передают палочку друг другу.":"Ход передан. Жду команду через инструмент агента.";
  $("indicator").textContent=({visible:"Палочка КВМ видна",hidden:"Палочка КВМ скрыта",
      stand:"Учебный режим",unknown:"Нет свежих данных КВМ"})[s.indicator]+" · Только этот компьютер";
  canvas.classList.toggle("active",own());requestPaint();
}
function disconnected(){
  online=false;
  $("online").textContent=ended?"Завершено":"Нет связи";$("online").classList.remove("ok");
  $("pause").hidden=false;
  $("pause").textContent=ended?"Сеанс завершён":"Связь прервалась";
  $("notice").textContent=ended?"Запустите панель для новой игры.":"Жду ответа. Команда не будет повторена.";
  for (const b of document.querySelectorAll("button")) b.disabled=ended||b.id!=="quit";
  canvas.classList.remove("active");requestPaint();
}
let sent=0;
async function send(action,args={},turn=current?.turn){
  if (ended) return false;
  const seq=++sent;
  const data={action,...args};
  if (!["stop","shutdown","status"].includes(action)) data.turn=turn;
  try{
    const response=await fetch("/api/panel",{method:"POST",
      headers:{"Content-Type":"application/json","X-Iskra":"panel"},
      body:JSON.stringify(data),signal:AbortSignal.timeout(2800)});
    const reply=await response.json();
    if (!reply.state) throw new Error("No state");
    if(action==="shutdown" && reply.ok){ended=true;disconnected();return true}
    if(seq>=lastResponse && !ended){
      lastResponse=seq;refresh(reply.state);
      if(!reply.ok) $("notice").textContent=reply.error;
    }
    return reply.ok;
  }catch{
    if(seq>=lastResponse && !ended){lastResponse=seq;disconnected()}
    return false;
  }
}
async function poll(){
  if(ended)return;
  if(!document.hidden)await send("status");
  setTimeout(poll,!online?1200:own()||current?.stopped?850:115);
}
function point(e){
  if(!own())return;
  const rect=canvas.getBoundingClientRect();
  target.x=Math.min(100,Math.max(0,(e.clientX-rect.left)*100/rect.width));
  target.y=Math.min(100,Math.max(0,(e.clientY-rect.top)*100/rect.height));
  Object.assign(position,target);requestPaint();
}
async function press(){
  if(!own())return;
  const turn=current.turn;
  if(await send("move",{x:Math.round(target.x),y:Math.round(target.y)},turn) &&
      own() && current.turn===turn) await send("press",{},turn)
}
function wheel(dir){if(own())send("scroll",{direction:dir})}
canvas.onpointermove=point;
canvas.onpointerdown=e=>{if(e.button===0 && e.isPrimary){point(e);press()}};
canvas.addEventListener("wheel",e=>{
  if(!own() || !e.deltaY || e.ctrlKey)return;
  e.preventDefault();point(e);
  const now=performance.now();
  if(now-lastWheel>=70){lastWheel=now;wheel(e.deltaY>0?"down":"up")}
},{passive:false});
canvas.onkeydown=e=>{
  if([" ","Enter","ArrowUp","ArrowDown"].includes(e.key)){
    e.preventDefault();
    if(e.key.startsWith("Arrow"))wheel(e.key==="ArrowUp"?"up":"down");
    else if(!e.repeat)press();
  }
};
for(const role of ["moroz","sneg"]) $(role).onclick=()=>send("grant",{role});
for(const dir of ["up","down"]) $(dir).onclick=()=>wheel(dir);
$("press").onclick=press;
$("take").onclick=()=>send("take");
$("duet").onclick=()=>send("demo");
$("stop").onclick=()=>send("stop");
$("resume").onclick=()=>send("resume");
document.addEventListener("keydown",e=>{if(e.key==="Escape" && !e.repeat)send("stop")});
document.addEventListener("visibilitychange",()=>{if(!document.hidden)send("status")});
$("quit").onclick=()=>{if(confirm("Завершить сеанс для обоих агентов и выключить панель?"))send("shutdown")};
poll();
