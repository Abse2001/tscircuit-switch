// Isolated carrier fanout/plane study; no pin/net or power-enable changes.
import React,{Children,cloneElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from './mcu-core-power';
const plan=JSON.parse(readFileSync('evidence/controller/ctrl-3v3-endpoints.json','utf8'));
export default()=>{
 const b=Board() as React.ReactElement<any>;
 return cloneElement(b,{fanoutPourNetMap:{inner1:'GND',inner2:'CTRL_3V3'}},...Children.toArray(b.props.children),
 <autoroutingphase name="ctrl-3v3-fanout" phaseIndex={74} autorouter="fanout" fanoutPourNetMap={{inner1:'GND',inner2:'CTRL_3V3'}} minTraceWidth="0.25mm" minViaHoleDiameter="0.3mm" minViaPadDiameter="0.45mm" connections={plan.ports.map((p:any)=>p.connection)} fanoutBoundaryPadding="1mm" fanoutRoutingLayers={['top','inner2']}/>,
 <copperpour name="CTRL_3V3_INNER2_STUDY" connectsTo="net.CTRL_3V3" layer="inner2" outline={plan.plane_outline} clearance="0.2mm" boardEdgeMargin="0.3mm" cutoutMargin="0.3mm" useThermalReliefs/>);
};
