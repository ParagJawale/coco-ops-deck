// Plays a believable stretch of Coco's day into the deck, to test the live wiring before Coco is hooked up.
//   DECK_TOKEN=... node replay.js [http://127.0.0.1:8787] [speed]
const URL_=process.argv[2]||'http://127.0.0.1:8787',SPEED=+process.argv[3]||1,TOKEN=process.env.DECK_TOKEN;
const day=[
 [0,{type:'heartbeat',cpu:41,temp:46,devices:3,devicesTotal:3}],
 [1,{type:'task.start',id:'t1',station:'hub',summary:'Morning digest: reading mail and calendar',tier:'0'}],
 [6,{type:'task.end',id:'t1',summary:'Digest sent to Telegram'}],
 [2,{type:'task.start',id:'t2',station:'mobile',summary:'Checking new phone notifications',tier:'0'}],
 [5,{type:'task.end',id:'t2',summary:'3 notifications summarised'}],
 [2,{type:'approval.pending',id:'a1',station:'hub',summary:'Reply to Priya: "Thursday 4pm works"',tier:'2'}],
 [7,{type:'approval.done',id:'a1',approved:true,summary:'Reply to Priya'}],
 [1,{type:'task.start',id:'t3',station:'mobile',summary:'Sending design file to laptop',tier:'1'}],
 [4,{type:'task.end',id:'t3',summary:'File opened on laptop'}],
 [2,{type:'task.start',id:'t4',station:'command',summary:'Opening the project in VS Code',tier:'1'}],
 [6,{type:'task.end',id:'t4',summary:'Project open'}],
 [2,{type:'heartbeat',cpu:63,temp:52}],
 [1,{type:'task.start',id:'t5',station:'server',summary:'Running the daily backup',tier:'1'}],
 [2,{type:'file.move',from:'vaultA',to:'vaultB',summary:'Backup copied to the archive'}],
 [7,{type:'task.end',id:'t5',summary:'Backup verified'}],
 [2,{type:'brain',brain:'backup'}],
 [1,{type:'task.start',id:'t6',station:'hub',summary:'Answering a quick question on the backup brain',tier:'0'}],
 [5,{type:'task.end',id:'t6',summary:'Answered'}],
 [3,{type:'brain',brain:'muse'}],
 [1,{type:'heartbeat',cpu:38,temp:45}],
];
(async()=>{if(!TOKEN){console.error('Set DECK_TOKEN');process.exit(1)}
 for(const [wait,ev] of day){await new Promise(r=>setTimeout(r,wait*1000/SPEED));
  const r=await fetch(URL_+'/emit',{method:'POST',headers:{'Content-Type':'application/json',Authorization:'Bearer '+TOKEN},body:JSON.stringify(ev)});
  console.log(r.status,ev.type,ev.summary||ev.brain||'')}})();
