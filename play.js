// A three-hop taste of Moon Hop.
(()=>{
const canvas=document.getElementById('orbit'),c=canvas.getContext('2d'),button=document.getElementById('hop'),say=document.getElementById('say')
const TAU=Math.PI*2,radii=[392,302,212],load=n=>Object.assign(new Image,{src:'assets/'+n+'.webp'})
const bunny=load('bunny-0'),asleep=load('moon-asleep'),awake=load('moon-awake')
const still=matchMedia('(prefers-reduced-motion:reduce)').matches
let ring,angle,state,arcs,flight,clock=0,last=0,visible=true,running=!still,sparks=[]
const gap=(a,b)=>Math.abs(((a-b)%TAU+TAU+Math.PI)%TAU-Math.PI)
function reset(){ring=0;angle=-2.6;state='orbit';arcs=[-.35,2.5,.9];button.textContent=running?'Tap to hop':'Start';say.textContent='Tap when the bunny is on the mint arc'}
function burst(x,y,n){if(still)return;for(let i=0;i<n;i++){const a=i*2.4,v=70+i*37%190;sparks.push({x,y,u:Math.cos(a)*v,v:Math.sin(a)*v,t:0,m:i%2})}}
function tap(){
 if(!running){running=true;button.textContent='Tap to hop';return}
 if(state==='won')return reset()
 if(state==='miss'){state='orbit';button.textContent='Tap to hop';say.textContent='Tap when the bunny is on the mint arc';return}
 if(state!=='orbit')return
 const off=gap(angle,arcs[ring])
 if(off>.44){state='miss';button.textContent='Try again';say.textContent='Missed! Wait for the mint arc.';return}
 say.textContent=off<.14?'Perfect!':'Nice hop!'
 burst(480+radii[ring]*Math.cos(angle),480+radii[ring]*Math.sin(angle),16)
 state='fly';flight=0
}
function draw(){
 c.clearRect(0,0,960,960);c.lineCap='round'
 radii.forEach((r,i)=>{if(i<ring)return
  c.beginPath();c.arc(480,480,r,0,TAU);c.strokeStyle=i===ring?'#b9f3ff':'#9a93ee99';c.lineWidth=i===ring?5:3;c.stroke()
  c.beginPath();c.arc(480,480,r,arcs[i]-.42,arcs[i]+.42)
  if(i===ring){c.strokeStyle='#27c99a66';c.lineWidth=36;c.stroke()}
  c.strokeStyle=i===ring?'#80ffcf':'#8d80e2';c.lineWidth=i===ring?20:13;c.stroke()
  star(480+r*Math.cos(arcs[i]),480+r*Math.sin(arcs[i]),i===ring?25:15,i===ring?'#ffd257':'#a99df5')})
 const won=state==='won',moon=won?awake:asleep,s=won?430:350
 if(moon.complete)c.drawImage(moon,480-s/2,480-s/2,s,s)
 let x,y
 if(won){x=480;y=480-122+(still?0:-10*Math.abs(Math.sin(clock*4)))}
 else{const from=radii[ring],to=ring===2?120:radii[ring+1],r=state==='fly'?from+(to-from)*flight:from;x=480+r*Math.cos(angle);y=480+r*Math.sin(angle)-(state==='fly'?70*Math.sin(flight*Math.PI):0)}
 if(bunny.complete)c.drawImage(bunny,x-68,y-86,136,136)
 for(const p of sparks){c.globalAlpha=1-p.t/.7;star(p.x+p.u*p.t,p.y+p.v*p.t+130*p.t*p.t,11,p.m?'#ffdc79':'#80ffcf')}c.globalAlpha=1
}
function star(x,y,r,color){c.beginPath();for(let i=0;i<10;i++){const a=i*TAU/10-Math.PI/2,q=i%2?r*.5:r;c.lineTo(x+q*Math.cos(a),y+q*Math.sin(a))}c.closePath();c.fillStyle=color;c.lineJoin='round';c.fill()}
function frame(ms){
 const dt=Math.min(.05,(ms-last)/1000||0);last=ms
 if(visible){if(running){clock+=dt
  if(state==='orbit')angle+=dt*(1.35+ring*.22)*(ring===1?-1:1)
  if(state==='fly'&&(flight+=dt/.3)>=1){ring++;state='orbit';if(ring===3){state='won';burst(480,400,40);button.textContent='Play again';say.textContent='You woke the moon!'}}}
  sparks=sparks.filter(p=>(p.t+=dt)<.7);draw()}
 requestAnimationFrame(frame)
}
new IntersectionObserver(e=>visible=e[0].isIntersecting).observe(canvas)
canvas.addEventListener('pointerdown',tap)
// A press fires at once, like the game. Keyboards and screen readers still use click.
let pressed=0
button.addEventListener('pointerdown',()=>{pressed=performance.now();tap()})
button.addEventListener('click',()=>{if(performance.now()-pressed>700)tap()})
reset();requestAnimationFrame(frame)
window.demo=()=>({ring,angle,state,arc:arcs[ring],off:ring<3?gap(angle,arcs[ring]):0})
})()
