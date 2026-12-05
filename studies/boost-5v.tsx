// Isolated development circuit. No connection to SYS_5V, MODULE_5V or raw cells.
// EN is default-low. A qualified AON/UVLO path must request start, and a separate
// output disconnect must isolate loads from the boost's passive input-output path.
import {TPS61288LRQQR} from '../imports/TPS61288LRQQR';
import {A_104CDMCCDS_2R2MC as L2u2} from '../imports/Sumida104CDMCCDS_2R2MC';
import {RT0603BRD0768KL as R68k} from '../imports/RT0603BRD0768KL';
import {A_0603WAF6201T5E as R6k2} from '../imports/R0603_6k2_1pct';
import {RT0603BRD0710KL as R10k} from '../imports/RT0603BRD0710KL';
import {A_0402WGF1003TCE as R100k} from '../imports/models/C25741';
import {CL21A106KAYNNNE as C10u} from '../imports/models/C15850';
import {CL21A226MAQNNNE as C22u} from '../imports/CL21A226MAQNNNE';
import {CL05B104KO5NNNC as C100n} from '../imports/models/C1525';
import {CL05B103KB5NNNC as C10n} from '../imports/models/C15195';
import {CL10A225KO8NNNC as C2u2} from '../imports/models/C23630';
export default function Boost5VReview(){return <board width="48mm" height="36mm" layers={4} thickness="1.6mm" material="fr4" routingDisabled
 allowBlindAndBuriedVias={false} pcbStyle={{viaPadDiameter:.45,viaHoleDiameter:.3}}
 minTraceWidth="0.1mm" minViaHoleDiameter="0.3mm" minViaPadDiameter="0.45mm"
 minViaHoleEdgeToViaHoleEdgeClearance="0.24mm" minViaEdgeToPadEdgeClearance="0.15mm"
 minTraceToHoleEdgeClearance="0.2mm" minTraceToPadEdgeClearance="0.12mm"
 minPadEdgeToPadEdgeClearance="0.15mm" minPlatedHoleDrillEdgeToDrillEdgeClearance="0.45mm"
 minBoardEdgeClearance="0.2mm">
 <schematicsheet name="BOOST5_REVIEW" displayName="5V boost development — isolated, not connected to carrier" sheetWidth="600mm" sheetHeight="380mm">
 <TPS61288LRQQR name="U194" pcbX={0} pcbY={0} schX={0} schY={0} schWidth={3.2} schHeight={6.4} schPinSpacing={.6}
  schPinArrangement={{leftSide:{direction:'top-to-bottom',pins:[7,6,1,2,10]},rightSide:{direction:'top-to-bottom',pins:[9,4,8,5,11,3]}}}
  connections={{pin1:'net.B5_FB',pin2:'net.B5_COMP',pin3:'net.GND',pin4:'net.B5_SW',pin5:'net.B5_RAW_OUTPUT_REVIEW',pin6:'net.B5_START_PERMIT_REVIEW',pin7:'net.B5_SYS_1S_BOUNDARY',pin8:'net.B5_BST',pin9:'net.B5_SW',pin10:'net.GND',pin11:'net.B5_VCC'}}/>
 <L2u2 name="L194" pcbX={0} pcbY={9} schX={7} schY={6} connections={{pin1:'net.B5_SYS_1S_BOUNDARY',pin2:'net.B5_SW'}}/>
 <C10u name="C1940" pcbX={-7} pcbY={2} schX={-10} schY={9} connections={{pin1:'net.B5_SYS_1S_BOUNDARY',pin2:'net.GND'}}/>
 <C100n name="C1941" pcbX={-4} pcbY={2} schX={-7} schY={4} connections={{pin1:'net.B5_SYS_1S_BOUNDARY',pin2:'net.GND'}}/>
 <C2u2 name="C1942" pcbX={-4} pcbY={-2} schX={10} schY={-10} connections={{pin1:'net.B5_VCC',pin2:'net.GND'}}/>
 <C100n name="C1943" pcbX={3.3} pcbY={2} schX={8} schY={2} connections={{pin1:'net.B5_BST',pin2:'net.B5_SW'}}/>
 {Array.from({length:10},(_,i)=><C22u key={i} name={'C'+(1944+i)} pcbX={5.2+(i%2)*4.6} pcbY={-1-Math.floor(i/2)*3} schX={14+(i%3)*5} schY={10-Math.floor(i/3)*6} connections={{pin1:'net.B5_RAW_OUTPUT_REVIEW',pin2:'net.GND'}}/>)}
 <R68k name="R1940" pcbX={-5.5} pcbY={-5} schX={-10} schY={-4} connections={{pin1:'net.B5_RAW_OUTPUT_REVIEW',pin2:'net.B5_FB_TOP_MID'}}/>
 <R6k2 name="R1941" pcbX={-5.5} pcbY={-7.5} schX={-10} schY={-8} connections={{pin1:'net.B5_FB_TOP_MID',pin2:'net.B5_FB'}}/>
 <R10k name="R1942" pcbX={-5.5} pcbY={-10} schX={-10} schY={-13} connections={{pin1:'net.B5_FB',pin2:'net.GND'}}/>
 <R10k name="R1943" pcbX={-10} pcbY={-3} schX={-17} schY={-3} connections={{pin1:'net.B5_COMP',pin2:'net.B5_COMP_SERIES'}}/>
 <C10n name="C1960" pcbX={-10} pcbY={-5.5} schX={-17} schY={-8} connections={{pin1:'net.B5_COMP_SERIES',pin2:'net.GND'}}/>
 <C10n name="C1961" pcbX={-12.5} pcbY={-5.5} schX={-22} schY={-8} connections={{pin1:'net.B5_COMP_SERIES',pin2:'net.GND'}}/>
 <R100k name="R1944" pcbX={-1.5} pcbY={-8} schX={-5} schY={-13} connections={{pin1:'net.B5_START_PERMIT_REVIEW',pin2:'net.GND'}}/>
 </schematicsheet>
 </board>;}
