// Coco deck server: serves the deck and relays live events from Coco to every open deck.
//   DECK_TOKEN=long-random-string HOST=127.0.0.1 PORT=8787 node deck-server.js
// Node 18+, no dependencies. Keep it private: bind to localhost and publish it on your tailnet with
// `tailscale serve`, or bind HOST to the VPS's Tailscale IP. Never expose it to the public internet.
const http=require('http'),fs=require('fs'),path=require('path'),crypto=require('crypto');
const HOST=process.env.HOST||'127.0.0.1',PORT=+process.env.PORT||8787,TOKEN=process.env.DECK_TOKEN||'';
const ROOT=path.resolve(process.env.DECK_ROOT||path.join(__dirname,'..','public'));
if(TOKEN.length<16){console.error('Set DECK_TOKEN to a random string of 16+ characters.');process.exit(1)}

const TYPES=new Set(['task.start','task.end','approval.pending','approval.done','file.move','brain','heartbeat','health']);
const STATIONS=new Set(['server','vaultA','vaultB','mobile','hub','command','lounge']);
const HSTAT=new Set(['ok','warn','bad','grey']);
const MIME={'.html':'text/html; charset=utf-8','.js':'text/javascript','.json':'application/json','.glb':'model/gltf-binary','.png':'image/png','.jpg':'image/jpeg','.css':'text/css'};
const clients=new Set(),recent=[];let state={brain:'muse'},lastHealth=null,lastHeartbeat=null;

// Only short, known fields reach the deck: summaries, never message bodies or file contents.
function clean(e){if(!e||typeof e!=='object'||!TYPES.has(e.type))return null;
  const s=(v,n)=>v==null?undefined:String(v).replace(/[\u0000-\u001f]/g,' ').slice(0,n);
  const o={type:e.type,id:s(e.id,64)||crypto.randomUUID(),ts:new Date().toISOString(),summary:s(e.summary,140),tier:s(e.tier,2)};
  if(e.station!=null){if(!STATIONS.has(e.station))return null;o.station=e.station}
  if(e.type==='file.move'){if(!STATIONS.has(e.from)||!STATIONS.has(e.to))return null;o.from=e.from;o.to=e.to}
  if(e.type==='task.end')o.ok=e.ok!==false;
  if(e.type==='approval.done')o.approved=e.approved===true;
  if(e.type==='brain')o.brain=e.brain==='backup'?'backup':'muse';
  if(e.type==='heartbeat'){let any=false;for(const k of ['cpu','temp','devices','devicesTotal']){const n=Number(e[k]);if(Number.isFinite(n)){o[k]=n;any=true}}if(!any)return null}
  if(e.type==='health'){if(!Array.isArray(e.connections))return null;
    o.connections=e.connections.slice(0,40).map(c=>{if(!c||typeof c!=='object')return null;
      const at=Number(c.checkedAt);return{id:s(c.id,40)||'conn',name:s(c.name,48)||'Connection',
      status:HSTAT.has(c.status)?c.status:'grey',detail:s(c.detail,110)||'',
      checkedAt:Number.isFinite(at)&&at>0?Math.round(at):Date.now()}}).filter(Boolean);
    if(!o.connections.length)return null}
  return o}
function broadcast(o){const line=`data: ${JSON.stringify(o)}\n\n`;for(const c of clients)c.write(line);
  if(o.type==='brain')state.brain=o.brain;
  if(o.type==='health')lastHealth=line;   // replayed separately so it never pushes tasks out of recent[]
  else if(o.type==='heartbeat')lastHeartbeat=line;   // same: last beat replayed to new decks, cards fill at once
  else{recent.push(line);if(recent.length>20)recent.shift()}}
const authed=req=>{const h=req.headers.authorization||'',a=Buffer.from(h),b=Buffer.from('Bearer '+TOKEN);return a.length===b.length&&crypto.timingSafeEqual(a,b)};

http.createServer((req,res)=>{const url=new URL(req.url,'http://x');
  if(req.method==='GET'&&url.pathname==='/events'){
    res.writeHead(200,{'Content-Type':'text/event-stream','Cache-Control':'no-cache','Connection':'keep-alive','X-Accel-Buffering':'no'});
    res.write('retry: 3000\n\n');res.write(`data: ${JSON.stringify({type:'brain',brain:state.brain})}\n\n`);recent.forEach(l=>res.write(l));if(lastHeartbeat)res.write(lastHeartbeat);if(lastHealth)res.write(lastHealth);
    clients.add(res);req.on('close',()=>clients.delete(res));return}
  if(req.method==='POST'&&url.pathname==='/emit'){
    if(!authed(req)){res.writeHead(401).end('unauthorized');return}
    let body='';req.on('data',d=>{body+=d;if(body.length>16384)req.destroy()});
    req.on('end',()=>{let list;try{list=JSON.parse(body)}catch(_){res.writeHead(400).end('bad json');return}
      list=(Array.isArray(list)?list:[list]).map(clean);if(list.some(x=>!x)){res.writeHead(422).end('unknown type, station or shape');return}
      list.forEach(broadcast);res.writeHead(200,{'Content-Type':'application/json'}).end(JSON.stringify({ok:true,sent:list.length,decks:clients.size}))});return}
  if(req.method==='GET'&&url.pathname==='/health'){res.writeHead(200,{'Content-Type':'application/json'}).end(JSON.stringify({ok:true,decks:clients.size}));return}
  if(req.method!=='GET'){res.writeHead(405).end();return}
  let p=decodeURIComponent(url.pathname);if(p.endsWith('/'))p+='index.html';
  const f=path.resolve(ROOT,'.'+p);if(!f.startsWith(ROOT+path.sep)){res.writeHead(403).end();return}
  fs.stat(f,(err,st)=>{if(err||!st.isFile()){res.writeHead(404).end('not found');return}
    res.writeHead(200,{'Content-Type':MIME[path.extname(f)]||'application/octet-stream','Content-Length':st.size,'Cache-Control':p.endsWith('.glb')?'max-age=3600':'no-cache'});
    fs.createReadStream(f).pipe(res)})
}).listen(PORT,HOST,()=>console.log(`Coco deck on http://${HOST}:${PORT}  (events: /events, emit: POST /emit)`));
setInterval(()=>{for(const c of clients)c.write(': ping\n\n')},20000);   // keeps proxies from closing idle streams
