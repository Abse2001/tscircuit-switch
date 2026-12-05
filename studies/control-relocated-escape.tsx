import React,{Children,cloneElement} from 'react';
import {readFileSync} from 'node:fs';
const paths = JSON.parse(readFileSync('evidence/control-escapes/relocated-stick-paths.json','utf8'));
import Board from './display-connector-relocation';
export default()=>{const b=Board() as React.ReactElement<any>;return cloneElement(b,{},...Children.toArray(b.props.children),
<autoroutingphase name="relocated-left-stick" phaseIndex={69} connections={[".U60 > .pin15", ".R662 > .pin2"]} pcbTracePaths={[paths[0]]}/>,
<autoroutingphase name="relocated-right-stick" phaseIndex={70} connections={[".U60 > .pin16", ".R663 > .pin2"]} pcbTracePaths={[paths[1]]}/>);};
