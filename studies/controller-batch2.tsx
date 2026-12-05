import React,{Children,cloneElement} from "react";
import Board from "./pre-controls1-board";
export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),
<autoroutingphase name="controller-signals-9" phaseIndex={28} connections={[".R602 > .pin1", ".U60 > .pin21"]}/>,
<autoroutingphase name="controller-signals-10" phaseIndex={29} connections={[".C614 > .pin1", ".R602 > .pin2", ".Y60 > .pin3"]}/>,
<autoroutingphase name="controller-signals-11" phaseIndex={30} connections={[".C110 > .pin1", ".U10 > .pin61", ".Y10 > .pin1"]}/>,
<autoroutingphase name="controller-signals-12" phaseIndex={31} connections={[".C111 > .pin1", ".U10 > .pin60", ".Y10 > .pin3"]}/>,
);};
