import React,{Children,cloneElement} from "react";
import Board from "./ground-coverage";
export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),
<via name="VG1" pcbX={25.7} pcbY={14.6} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
<via name="VG2" pcbX={15.3} pcbY={13.6} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
<via name="VG3" pcbX={-2.95} pcbY={15.2875} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
<via name="VG4" pcbX={43.325} pcbY={23.765} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
<via name="VG5" pcbX={7.1201} pcbY={-18.1} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
<via name="VG6" pcbX={43.5} pcbY={-8.4} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
<via name="VG7" pcbX={15.975} pcbY={17.5} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
<via name="VG8" pcbX={9.95} pcbY={-13.125} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
<via name="VG9" pcbX={11.8} pcbY={-14.0} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
<via name="VG10" pcbX={41.0} pcbY={-26.0} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,
);};
