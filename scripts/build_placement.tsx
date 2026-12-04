import {Circuit} from '@tscircuit/core';import {cloneElement} from 'react';
import {writeFileSync,mkdirSync} from 'node:fs';import {runAllPlacementChecks} from '@tscircuit/checks';
import Board from '../index';
mkdirSync('dist/placement-ready',{recursive:true});
const c=new Circuit();c.schematicDisabled=true;c.add(cloneElement(Board(),{routingDisabled:true}));
await c.renderUntilSettled();const j=c.getCircuitJson();
writeFileSync('dist/placement-ready/circuit.json',JSON.stringify(j,null,2));
const findings=await runAllPlacementChecks(j);writeFileSync('dist/placement-ready/checks.json',JSON.stringify(findings,null,2));
console.log(JSON.stringify({components:j.filter(x=>x.type==='source_component').length,placementFindings:findings.map(x=>({type:x.type,message:x.message}))}));
