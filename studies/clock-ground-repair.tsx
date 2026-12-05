import React,{Children,cloneElement} from "react";
import Board from "./controller-batch2-replay";
export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),
<via name="VG12" pcbX={-1.2} pcbY={20.8} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
<via name="VG13" pcbX={-1.95} pcbY={-25.125} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
);};
