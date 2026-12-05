import React,{Children,cloneElement} from "react";
import Board from "./control-relocated-escape";
export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),
<via name="VG17" pcbX={-5.7201} pcbY={-19.7} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
);};
