import {TPS63031DSKR} from '../imports/TPS63031DSKR';
import {SPM6530T_1R5M100} from '../imports/SPM6530T_1R5M100';
import {CL21A106KAYNNNE as C10u} from '../imports/models/C15850';
import {CL05B104KO5NNNC as C100n} from '../imports/models/C1525';

// Isolated 1S-system-to-3.3V AON support circuit, not installed on the carrier.
// TI SLVS696D Figure3/Table2: fixed-output FB senses VOUT, PS/SYNC low.
// Input must be protected 1S SYS, never USB-C raw VBUS (which may be20V).
// EN follows input for autonomous start; pack UVLO/shipping control remains external.
// Supplier footprints/CAD are preserved. Placement is a review fixture, not power layout.
export default function AonSupplyReview(){return <board width="40mm" height="30mm" layers={4} routingDisabled>
 <TPS63031DSKR name="U191" pcbX={0} pcbY={0} schX={0} schY={0}
  schWidth={3.2} schHeight={5.2} schPinSpacing={0.55}
  schPinArrangement={{leftSide:{direction:'top-to-bottom',pins:[5,8,6,7,9]},rightSide:{direction:'top-to-bottom',pins:[4,2,1,10,3,11]}}}
  connections={{pin1:'net.AON_3V3_REVIEW',pin2:'net.AON_SW2',pin3:'net.GND',pin4:'net.AON_SW1',
   pin5:'net.AON_SYS_1S_BOUNDARY',pin6:'net.AON_SYS_1S_BOUNDARY',pin7:'net.GND',
   pin8:'net.AON_SYS_1S_BOUNDARY',pin9:'net.GND',pin10:'net.AON_3V3_REVIEW',pin11:'net.GND'}}/>
 <SPM6530T_1R5M100 name="L191" pcbX={0} pcbY={8} schX={6} schY={4}
  connections={{pin1:'net.AON_SW1',pin2:'net.AON_SW2'}}/>
 <C10u name="C1910" pcbX={-7} pcbY={2} schX={-7} schY={2}
  connections={{pin1:'net.AON_SYS_1S_BOUNDARY',pin2:'net.GND'}}/>
 <C100n name="C1911" pcbX={-4} pcbY={-3} schX={-7} schY={-3}
  connections={{pin1:'net.AON_SYS_1S_BOUNDARY',pin2:'net.GND'}}/>
 <C10u name="C1912" pcbX={7} pcbY={2} schX={7} schY={-1}
  connections={{pin1:'net.AON_3V3_REVIEW',pin2:'net.GND'}}/>
 <C10u name="C1913" pcbX={7} pcbY={-1} schX={7} schY={-5}
  connections={{pin1:'net.AON_3V3_REVIEW',pin2:'net.GND'}}/>
 <C10u name="C1914" pcbX={-7} pcbY={-1} schX={-7} schY={5}
  connections={{pin1:'net.AON_SYS_1S_BOUNDARY',pin2:'net.GND'}}/>
 </board>;}
