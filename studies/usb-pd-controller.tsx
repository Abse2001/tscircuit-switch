import {STUSB4500QTR} from '../imports/STUSB4500QTR';
import {CL10A105KB8NNNC as C1u} from '../imports/models/C15849';
import {A_0402WGF1002TCE as R10k} from '../imports/models/C25744';

// Controller support circuit only. Power-path FETs, discharge resistors, ESD,
// source current limit and AON supply are separate unfinished design boundaries.
// DS12499 Rev8 Tables1/12 and Figure10; real supplier footprints and CAD.
export default function UsbPdControllerReview(){
 const caps=[['C1900','USB_C_INPUT_VBUS',5,4],['C1901','AON_3V3',5,1],
  ['C1902','PD_REG_1V2',5,-2],['C1903','PD_REG_2V7',5,-5]] as const;
 const pulls=[['R1900','PD_SCL',-6,5],['R1901','PD_SDA',-6,2],
  ['R1902','PD_ALERT_N',-6,-1],['R1903','PD_ATTACH_N',-6,-4]] as const;
 return <board width="42mm" height="28mm" layers={4} routingDisabled>
 <STUSB4500QTR name="U90" pcbX={0} pcbY={0} schX={0} schY={0}
  schWidth={4} schHeight={9} schPinSpacing={0.55}
  schPinArrangement={{leftSide:{direction:'top-to-bottom',pins:[1,2,4,5,7,8,19,11,6,12,13,10,25]},rightSide:{direction:'top-to-bottom',pins:[24,22,21,23,18,9,16,20,14,15,17,3]}}}
  connections={{pin1:'net.PD_CC1',pin2:'net.PD_CC1',pin4:'net.PD_CC2',pin5:'net.PD_CC2',
   pin6:'net.PD_RESET',pin7:'net.PD_SCL',pin8:'net.PD_SDA',pin9:'net.PD_DISCH_BOUNDARY',
   pin10:'net.GND',pin11:'net.PD_ATTACH_N',pin12:'net.GND',pin13:'net.GND',
   pin14:'net.PD_POWER_OK3_N',pin15:'net.PD_GPIO_N',pin16:'net.PD_SINK_GATE_BOUNDARY',
   pin17:'net.PD_ORIENTATION_N',pin18:'net.PD_VBUS_SENSE_BOUNDARY',pin19:'net.PD_ALERT_N',
   pin20:'net.PD_POWER_OK2_N',pin21:'net.PD_REG_1V2',pin22:'net.AON_3V3',pin23:'net.PD_REG_2V7',
   pin24:'net.USB_C_INPUT_VBUS',pin25:'net.GND'}} />
 {caps.map(([name,net,x,y])=><C1u key={name} name={name} pcbX={x} pcbY={y} schX={12} schY={y*1.5}
  connections={{pin1:`net.${net}`,pin2:'net.GND'}}/>)}
 {pulls.map(([name,net,x,y])=><R10k key={name} name={name} pcbX={x} pcbY={y} schX={-12} schY={y*1.5}
  connections={{pin1:'net.AON_3V3',pin2:`net.${net}`}}/>)}
 <R10k name="R1904" pcbX={0} pcbY={-7} schX={0} schY={-10}
  connections={{pin1:'net.PD_RESET',pin2:'net.GND'}}/>
 </board>;
}
