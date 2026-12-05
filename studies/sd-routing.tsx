import React,{Children,cloneElement} from "react";
import Board from "../index";
export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),
<autoroutingphase name="sd-local-power" phaseIndex={17} connections={[".C1401 > .pin2", ".J1 > .pin75", ".J140 > .pin4", ".R1400 > .pin1", ".R1401 > .pin1", ".R1401 > .pin2", ".R1402 > .pin2", ".U140 > .pin3", ".U140 > .pin5", ".U140 > .pin6"]}/>,
<autoroutingphase name="sd-data-lower" phaseIndex={18} connections={[".J1 > .pin63", ".J1 > .pin67", ".J1 > .pin69", ".J140 > .pin1", ".J140 > .pin7", ".J140 > .pin8"]}/>,
<autoroutingphase name="sd-data-upper" phaseIndex={19} connections={[".J1 > .pin57", ".J1 > .pin61", ".J1 > .pin62", ".J140 > .pin2", ".J140 > .pin3", ".J140 > .pin5"]}/>,
);};
