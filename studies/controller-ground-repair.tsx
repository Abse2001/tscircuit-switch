import React,{Children,cloneElement} from "react";
import Board from "./controller-batch1";
export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),
<via name="VG11" pcbX={-2.0} pcbY={-18.9251} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
);};
