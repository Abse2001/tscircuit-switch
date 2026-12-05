// Core-rail routing study only. This does not enable any charger or main power path.
import React,{Children,cloneElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from './oscillator-cluster-rework';
const plan=JSON.parse(readFileSync('evidence/controller/mcu-core-power-paths.json','utf8'));
export default()=>{
 if(plan.status!=='ROUTED_NATIVE_CHECKS_PENDING'||plan.paths.length!==5)throw new Error('Incomplete core rail');
 const b=Board() as React.ReactElement<any>;
 return cloneElement(b,{},...Children.toArray(b.props.children),
 <autoroutingphase name="mcu-core-power" phaseIndex={73} connections={[".U60 > .pin23",".U60 > .pin45",".U60 > .pin50",".C608 > .pin1",".C609 > .pin1",".C611 > .pin1"]} pcbTracePaths={plan.paths}/>);
};
