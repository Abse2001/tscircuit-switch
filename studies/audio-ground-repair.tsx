import React,{Children,cloneElement} from "react";
import Board from "./audio-dac-rework-replay";
export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),
<via name="VG13" pcbX={44.0} pcbY={-21.8} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
);};
