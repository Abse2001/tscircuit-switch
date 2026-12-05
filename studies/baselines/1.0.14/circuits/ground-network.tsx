// @ts-nocheck
// Draft ground network: continuity checked independently; return paths, antenna
// keep-outs, floating islands and thermal performance still require review.
export const GroundNetwork=()=> (<>
<copperpour name="GND_TOP" connectsTo="net.GND" layer="top" clearance="0.2mm" boardEdgeMargin="0.3mm" cutoutMargin="0.3mm" useThermalReliefs/>
<copperpour name="GND_INNER" connectsTo="net.GND" layer="inner1" clearance="0.2mm" boardEdgeMargin="0.3mm" cutoutMargin="0.3mm" useThermalReliefs/>
<copperpour name="GND_BOTTOM" connectsTo="net.GND" layer="bottom" clearance="0.2mm" boardEdgeMargin="0.3mm" cutoutMargin="0.3mm" useThermalReliefs/>
<via name="VG1" pcbX={25.7} pcbY={14.6} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>
<via name="VG2" pcbX={15.3} pcbY={13.6} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>
<via name="VG3" pcbX={-2.95} pcbY={15.2875} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>
<via name="VG4" pcbX={43.325} pcbY={23.765} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>
<via name="VG5" pcbX={7.1201} pcbY={-18.1} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>
<via name="VG6" pcbX={43.5} pcbY={-8.4} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>
<via name="VG7" pcbX={15.975} pcbY={17.5} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>
<via name="VG8" pcbX={9.95} pcbY={-13.125} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>
<via name="VG9" pcbX={11.8} pcbY={-14.0} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>
<via name="VG10" pcbX={41.0} pcbY={-26.0} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>
<via name="VG12" pcbX={7.1} pcbY={42.8499} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>
<via name="VG13" pcbX={44} pcbY={-21.8} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>
</>);
