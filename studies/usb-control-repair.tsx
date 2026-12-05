import React,{Children,cloneElement} from "react";
import Board from "../index";
export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),
<autoroutingphase name="usb-control-repair-1" phaseIndex={20} connections={[".R214 > .pin1", ".U10 > .pin35", ".U21 > .pin16"]}/>,
<autoroutingphase name="usb-control-repair-2" phaseIndex={21} connections={[".R204 > .pin1", ".U10 > .pin30", ".U21 > .pin3"]}/>,
<autoroutingphase name="usb-control-repair-3" phaseIndex={22} connections={[".R215 > .pin1", ".U10 > .pin38", ".U21 > .pin13"]}/>,
<autoroutingphase name="usb-control-repair-4" phaseIndex={23} connections={[".R205 > .pin1", ".U10 > .pin39", ".U21 > .pin4"]}/>,
<autoroutingphase name="usb-control-repair-5" phaseIndex={24} connections={[".R216 > .pin1", ".U10 > .pin37", ".U21 > .pin12"]}/>,
<autoroutingphase name="usb-control-repair-6" phaseIndex={25} connections={[".R206 > .pin1", ".U10 > .pin36", ".U21 > .pin7"]}/>,
);};
