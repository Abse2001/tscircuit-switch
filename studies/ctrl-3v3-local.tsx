// Local 3.3 V escape/pour development study; no pin/net or power-enable changes.
import React,{Children,cloneElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from './mcu-core-power';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const plan=JSON.parse(readFileSync('evidence/controller/ctrl-3v3-local-paths.json','utf8'));
export default()=>{
 if(plan.status!=='GEOMETRY_ONLY_NATIVE_CHECKS_PENDING'||plan.net!=='CTRL_3V3'||plan.baseline_sha256!=='d0e347dc5ff9a3f5e771a960fc3fad3e5e39208c46a35c33803ed1560f77d5bf')throw new Error('Invalid local routing plan');
 const b=Board() as React.ReactElement<any>;
 return cloneElement(b,{fanoutPourNetMap:{inner1:'GND',inner2:'CTRL_3V3'}},...Children.toArray(b.props.children),
 <autoroutingphase name="ctrl-3v3-local" phaseIndex={74} autorouter="fanout" fanoutPourNetMap={{inner1:'GND',inner2:'CTRL_3V3'}} connections={plan.paths.map((p:any)=>p.connection)} algorithmFn={savedLocalFanout(plan)}/>,
 <copperpour name="CTRL_3V3_INNER2_STUDY" connectsTo="net.CTRL_3V3" layer="inner2" outline={plan.plane_outline} clearance="0.2mm" boardEdgeMargin="0.3mm" cutoutMargin="0.3mm" useThermalReliefs/>);
};
