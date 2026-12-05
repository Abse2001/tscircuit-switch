import {TPS61165DBVR} from '../imports/backlight/C58756';
import {SWPA6045S220MT} from '../imports/backlight/C83454';
import {RC0603FR_071R5L} from '../imports/backlight/C245932';
import {TCC0603X7R224K500CT} from '../imports/backlight/C344195';
import {GRM31CR71H475KA12L} from '../imports/backlight/C77096';
import {SS16_PEC} from '../imports/backlight/C263359';
import {A_0402WGF1003TCE} from '../imports/models/C25741';

// Isolated default-off review fixture, not installed on the carrier.
// Input requires protected, qualified 5V. Never raw PD VBUS or unprotected pack.
// LED_A/LED_K are boundary nets, not an invented panel or a verified cable fit.
// LED_K returns through R1960; do not connect LED_K directly to GND.
// CTRL has only a pull-down here; no MCU signal/firmware enable is installed.
// Placement is spread for review and is not an accepted switching-loop layout.
export default function PanelBacklightReview(){return <board width="40mm" height="32mm" layers={4} routingDisabled>
 <TPS61165DBVR name="U196" pcbX={0} pcbY={0} schX={0} schY={0}
  connections={{pin1:'net.BL_PROTECTED_5V_BOUNDARY',pin2:'net.BL_CTRL_DISABLED',
   pin3:'net.BL_SW',pin4:'net.GND',pin5:'net.BL_COMP',pin6:'net.BL_LED_K_SENSE_BOUNDARY'}}/>
 <SWPA6045S220MT name="L196" pcbX={0} pcbY={9} schX={0} schY={7}
  connections={{pin1:'net.BL_PROTECTED_5V_BOUNDARY',pin2:'net.BL_SW'}}/>
 <SS16_PEC name="D196" pcbX={10} pcbY={7} schX={6} schY={5}
  connections={{pin1:'net.BL_LED_A_BOUNDARY',pin2:'net.BL_SW'}}/>
 <GRM31CR71H475KA12L name="C1960" pcbX={-10} pcbY={7} schX={-6} schY={5}
  connections={{pin1:'net.BL_PROTECTED_5V_BOUNDARY',pin2:'net.GND'}}/>
 <GRM31CR71H475KA12L name="C1961" pcbX={11} pcbY={-1} schX={10} schY={0}
  connections={{pin1:'net.BL_LED_A_BOUNDARY',pin2:'net.GND'}}/>
 <TCC0603X7R224K500CT name="C1962" pcbX={-5} pcbY={-6} schX={-5} schY={-5}
  connections={{pin1:'net.BL_COMP',pin2:'net.GND'}}/>
 <RC0603FR_071R5L name="R1960" pcbX={5} pcbY={-8} schX={5} schY={-5}
  connections={{pin1:'net.BL_LED_K_SENSE_BOUNDARY',pin2:'net.GND'}}/>
 <A_0402WGF1003TCE name="R1961" pcbX={-10} pcbY={-2} schX={-7} schY={0}
  connections={{pin1:'net.BL_CTRL_DISABLED',pin2:'net.GND'}}/>
 </board>;}
