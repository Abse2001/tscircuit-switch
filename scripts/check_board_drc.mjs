// tscircuit DRC (@tscircuit/checks runAllChecks: clearances, shorts between copper, pours, contiguity, unconnected
// ports, placement, netlist, pin specification) on a built circuit JSON. Writes <dir>/drc.json and prints a summary
// grouped by finding type. Usage: node scripts/check_board_drc.mjs <dir containing circuit.json>
import{runAllChecks}from'@tscircuit/checks';import{readFileSync,writeFileSync}from'node:fs';
const d=process.argv[2]??'dist/board';const j=JSON.parse(readFileSync(d+'/circuit.json','utf8'));
const t0=Date.now();const out=await runAllChecks(j);const by={};
for(const e of out){const k=e.type+(e.error_type&&e.error_type!==e.type?':'+e.error_type:'');(by[k]??=[]).push(e.message??'');}
writeFileSync(d+'/drc.json',JSON.stringify({seconds:Math.round((Date.now()-t0)/1000),counts:Object.fromEntries(Object.entries(by).map(([k,v])=>[k,v.length])),findings:out},null,1)+'\n');
for(const[k,v]of Object.entries(by)){console.log(k,v.length);for(const m of v.slice(0,6))console.log('   ',m.slice(0,220));}
console.log('DRC_DONE',out.length,'findings',Math.round((Date.now()-t0)/1000)+'s');
