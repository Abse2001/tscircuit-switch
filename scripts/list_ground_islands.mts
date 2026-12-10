import {readFileSync} from 'node:fs'
import {getFullConnectivityMapFromCircuitJson} from 'circuit-json-to-connectivity-map'
// Lists ground pins that tscircuit's copper-pour connectivity puts outside the main ground island.
//   npx tsx scripts/list_ground_islands.mts dist/carrier-power/circuit.json
// The checks package does not export its pour connectivity, so a copy with one extra export is made beside it.
import {writeFileSync} from 'node:fs'
const D='node_modules/@tscircuit/checks/dist/'
writeFileSync(D+'index.dbg.mjs',readFileSync(D+'index.js','utf8').replace(/^export \{/m,'export { getCopperPourConnectivity as __pc,'))
const {__pc}=await import('../'+D+'index.dbg.mjs' as string)
const c=JSON.parse(readFileSync(process.argv[2],'utf8'))
const m=getFullConnectivityMapFromCircuitJson(c),pc=__pc(c,m)
const gnd=c.find((e:any)=>e.type==='source_net'&&e.name==='GND').source_net_id
const net=m.getNetConnectedToId(gnd)
const ports=c.filter((e:any)=>e.type==='pcb_port'&&m.getNetConnectedToId(e.pcb_port_id)===net)
const sp=new Map(c.filter((e:any)=>e.type==='source_port').map((e:any)=>[e.source_port_id,e]))
const sc=new Map(c.filter((e:any)=>e.type==='source_component').map((e:any)=>[e.source_component_id,e]))
const name=(p:any)=>{const s:any=sp.get(p.source_port_id);return `${(sc.get(s?.source_component_id) as any)?.name}.${s?.name}`}
// group ports by connectivity to others
const groups:any[][]=[]
for(const p of ports){let g=groups.find(g=>pc.arePortsConnected([g[0].pcb_port_id,p.pcb_port_id]));if(g)g.push(p);else groups.push([p])}
groups.sort((a,b)=>b.length-a.length)
console.log(ports.length,groups.map(g=>g.length).join(','))
for(const g of groups.slice(1))console.log(g.map(p=>`${name(p)}@${p.x.toFixed(2)},${p.y.toFixed(2)}`).join(' '))
