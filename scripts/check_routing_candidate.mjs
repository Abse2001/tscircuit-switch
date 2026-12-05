import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {runAllRoutingChecks,runAllPlacementChecks} from '@tscircuit/checks';
const directory=process.argv[2]??'dist/routing-candidate';
const j=JSON.parse(readFileSync(`${directory}/circuit.json`,'utf8'));
const [routing,placement]=await Promise.all([runAllRoutingChecks(j),runAllPlacementChecks(j)]);
const counts=xs=>Object.fromEntries([...new Set(xs.map(x=>x.type))].map(t=>[t,xs.filter(x=>x.type===t).length]));
const report={input_sha256:createHash('sha256').update(readFileSync(`${directory}/circuit.json`)).digest('hex'),scope:'Independent rerun of routing and placement checks with original board tolerances',routing,placement,counts:{routing:counts(routing),placement:counts(placement)},hardware_accepted:false};
writeFileSync(`${directory}/independent-checks.json`,JSON.stringify(report,null,2));console.log(JSON.stringify(report.counts));
