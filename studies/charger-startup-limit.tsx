import {TLV431AIDBZR} from '../imports/TLV431AIDBZR';
import {A_0402WGF1002TCE as R10k} from '../imports/models/C25744';
import {A_0402WGF1001TCE as R1k} from '../imports/models/C11702';
import {A_0402WGF4702TCE as R47k} from '../imports/models/C25792';
// Isolated startup-limit reference, not connected to the carrier or charger study.
// REF1=cathode2;anode3=GND per TI TLV431A DBZ Table4-1.
// Reuse existing basic resistor SKUs: (1k+1k)||47k =1918.367ohm.
// No shunt capacitor added; actual low-current tolerance/stability still unqualified.
export default function ChargerStartupLimit(){return <board width="30mm" height="20mm" layers={4} routingDisabled>
 <TLV431AIDBZR name="U192" pcbX={0} pcbY={0} schX={0} schY={0}
  connections={{pin1:'net.CHG_LIMIT_REF',pin2:'net.CHG_LIMIT_REF',pin3:'net.GND'}}/>
 <R10k name="R1920" pcbX={-5} pcbY={3} schX={-4} schY={4}
  connections={{pin1:'net.CHG_REGN_BOUNDARY',pin2:'net.CHG_LIMIT_REF'}}/>
 <R1k name="R1921" pcbX={4} pcbY={3} schX={4} schY={2}
  connections={{pin1:'net.CHG_LIMIT_REF',pin2:'net.CHG_LIMIT_MID'}}/>
 <R1k name="R1922" pcbX={7} pcbY={3} schX={8} schY={2}
  connections={{pin1:'net.CHG_LIMIT_MID',pin2:'net.CHG_ILIM_HIZ_REVIEW'}}/>
 <R47k name="R1923" pcbX={5} pcbY={0} schX={6} schY={-1}
  connections={{pin1:'net.CHG_LIMIT_REF',pin2:'net.CHG_ILIM_HIZ_REVIEW'}}/>
 <R10k name="R1924" pcbX={7} pcbY={-3} schX={8} schY={-5}
  connections={{pin1:'net.CHG_ILIM_HIZ_REVIEW',pin2:'net.GND'}}/>
 </board>;}
