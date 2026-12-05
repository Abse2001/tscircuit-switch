import React,{Children,cloneElement} from 'react';
import Board from './pre-ground-board';
// Diagnostic coverage study. Existing inner-layer signals may split the pour;
// RF antenna keep-outs and complete high-speed return paths are not qualified.
export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),
 <copperpour name="GND_TOP_STUDY" connectsTo="net.GND" layer="top" clearance="0.2mm" boardEdgeMargin="0.3mm" cutoutMargin="0.3mm" useThermalReliefs/>,
 <copperpour name="GND_INNER_STUDY" connectsTo="net.GND" layer="inner1" clearance="0.2mm" boardEdgeMargin="0.3mm" cutoutMargin="0.3mm" useThermalReliefs/>,
 <copperpour name="GND_BOTTOM_STUDY" connectsTo="net.GND" layer="bottom" clearance="0.2mm" boardEdgeMargin="0.3mm" cutoutMargin="0.3mm" useThermalReliefs/>
);};
