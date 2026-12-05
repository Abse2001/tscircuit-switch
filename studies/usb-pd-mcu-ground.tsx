import React,{Children,cloneElement} from "react";
import Board from "./usb-pd-mcu-replay";
export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),
<via name="VG12" pcbX={7.1} pcbY={42.8499} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
);};
