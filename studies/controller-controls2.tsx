import React,{Children,cloneElement} from "react";
import Board from "./pre-controls2-board";
export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),
<autoroutingphase name="controller-signals-18" phaseIndex={37} connections={[".R2520 > .pin2", ".R2521 > .pin1", ".U97 > .pin31"]}/>,
<autoroutingphase name="controller-signals-19" phaseIndex={38} connections={[".R933 > .pin2", ".U97 > .pin21"]}/>,
<autoroutingphase name="controller-signals-20" phaseIndex={39} connections={[".R934 > .pin2", ".U97 > .pin22"]}/>,
<autoroutingphase name="controller-signals-21" phaseIndex={40} connections={[".R500 > .pin2", ".U50 > .pin6"]}/>,
<autoroutingphase name="controller-signals-22" phaseIndex={41} connections={[".R501 > .pin1", ".U50 > .pin9"]}/>,
);};
