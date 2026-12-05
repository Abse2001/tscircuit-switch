import React,{Children,cloneElement} from "react";
import Board from "./pre-controls1-board";
export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),
<autoroutingphase name="controller-signals-13" phaseIndex={32} connections={[".R151 > .pin1", ".U15 > .pin8"]}/>,
<autoroutingphase name="controller-signals-14" phaseIndex={33} connections={[".R150 > .pin1", ".U15 > .pin3"]}/>,
<autoroutingphase name="controller-signals-15" phaseIndex={34} connections={[".C939 > .pin1", ".R931 > .pin2", ".SW97 > .pin1", ".U97 > .pin10"]}/>,
<autoroutingphase name="controller-signals-16" phaseIndex={35} connections={[".R930 > .pin1", ".U97 > .pin44"]}/>,
<autoroutingphase name="controller-signals-17" phaseIndex={36} connections={[".C938 > .pin1", ".R932 > .pin2", ".U97 > .pin11"]}/>,
);};
