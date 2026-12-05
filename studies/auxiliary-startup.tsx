import {Children,cloneElement,isValidElement,type ReactElement} from 'react';
import AonSupplyReview from './aon-supply';
import {AP63203WU_7} from '../imports/AP63203WU_7';
import {SWPA6045S4R7MT} from '../imports/SWPA6045S4R7MT';
import {CL31A106KBHNNNE as C10u50} from '../imports/CL31A106KBHNNNE';
import {CL21A226MAQNNNE as C22u25} from '../imports/CL21A226MAQNNNE';
import {CL05B104KO5NNNC as C100n50} from '../imports/models/C1525';
import {SS14} from '../imports/SS14';

// DEVELOPMENT FIXTURE ONLY. This autonomous path breaks the SYS -> MCU -> charger
// startup dependency, without enabling charging or the main system loads.
// AP63203 input must come AFTER the qualified autonomous PD input FET/protection
// and inrush-control path. It is NOT connected directly to the receptacle here.
// Both SS14 cathodes join the TPS63031 input; their anodes remain on separate
// protected battery and auxiliary rails. Reverse leakage/UVLO/ship are unresolved.
// Diodes DS41326 Rev3-2 Fig21: fixed-output FB senses the pre-diode buck output.
export default function AuxiliaryStartupReview(){
 const aon=Children.map(AonSupplyReview().props.children,child=>{
  if(!isValidElement(child))return child;
  const el=child as ReactElement<{pcbX:number;schX:number;connections:Record<string,string>}>;
  return cloneElement(el,{pcbX:el.props.pcbX+22,schX:el.props.schX+18,
   connections:Object.fromEntries(Object.entries(el.props.connections).map(([pin,net])=>[pin,net==='net.AON_SYS_1S_BOUNDARY'?'net.AON_OR_INPUT_REVIEW':net]))});
 });
 return <board width="88mm" height="40mm" layers={4} routingDisabled>
 <schematicsheet name="AUX_REVIEW" displayName="Auxiliary startup study - NOT connected to carrier" sheetWidth="1000mm" sheetHeight="300mm">
  <AP63203WU_7 name="U193" pcbX={-26} pcbY={0} schX={-22} schY={0}
   schWidth={3} schHeight={4} schPinSpacing={0.7}
   schPinArrangement={{leftSide:{direction:'top-to-bottom',pins:[3,2,4]},rightSide:{direction:'top-to-bottom',pins:[6,5,1]}}}
   connections={{pin1:'net.AUX_USB_3V3_REVIEW',pin2:'net.PD_SWITCHED_VBUS_BOUNDARY',pin3:'net.PD_SWITCHED_VBUS_BOUNDARY',pin4:'net.GND',pin5:'net.AUX_SW',pin6:'net.AUX_BST'}}/>
  <SWPA6045S4R7MT name="L193" pcbX={-26} pcbY={9} schX={-13} schY={3}
   connections={{pin1:'net.AUX_SW',pin2:'net.AUX_USB_3V3_REVIEW'}}/>
  <C10u50 name="C1930" pcbX={-36} pcbY={3} schX={-34} schY={5}
   connections={{pin1:'net.PD_SWITCHED_VBUS_BOUNDARY',pin2:'net.GND'}}/>
  <C10u50 name="C1931" pcbX={-36} pcbY={-2} schX={-34} schY={0}
   connections={{pin1:'net.PD_SWITCHED_VBUS_BOUNDARY',pin2:'net.GND'}}/>
  <C100n50 name="C1932" pcbX={-30} pcbY={4} schX={-15} schY={7}
   connections={{pin1:'net.AUX_BST',pin2:'net.AUX_SW'}}/>
  <C22u25 name="C1933" pcbX={-17} pcbY={3} schX={-8} schY={-1}
   connections={{pin1:'net.AUX_USB_3V3_REVIEW',pin2:'net.GND'}}/>
  <C22u25 name="C1934" pcbX={-17} pcbY={-2} schX={-8} schY={-6}
   connections={{pin1:'net.AUX_USB_3V3_REVIEW',pin2:'net.GND'}}/>
  <C100n50 name="C1935" pcbX={-30} pcbY={-4} schX={-34} schY={-5}
   connections={{pin1:'net.PD_SWITCHED_VBUS_BOUNDARY',pin2:'net.GND'}}/>
  <SS14 name="D193" pcbX={-6} pcbY={4} pcbRotation={180} schX={0} schY={3}
   connections={{pin1:'net.AON_OR_INPUT_REVIEW',pin2:'net.AUX_USB_3V3_REVIEW'}}/>
  <SS14 name="D194" pcbX={6} pcbY={-5} pcbRotation={180} schX={0} schY={-4}
   connections={{pin1:'net.AON_OR_INPUT_REVIEW',pin2:'net.PROTECTED_PACK_BOUNDARY'}}/>
  {aon}
 </schematicsheet>
 </board>;
}
