import{REF3312AIDBZR}from'../imports/REF3312AIDBZR';
import{A_0402WGF1001TCE as R1k}from'../imports/models/C11702';
import{A_0402WGF4702TCE as R47k}from'../imports/models/C25792';
import{A_0402WGF1002TCE as R10k}from'../imports/models/C25744';
import{CL10A105KB8NNNC as C1u}from'../imports/models/C15849';
// Isolated alternative to the earlier low-current TLV431 startup-limit fixture.
// Supply only from charger REGN, never raw VBUS. Not installed on the carrier.
// REF3312 DBZ: IN1, OUT2, GND3 (SBOS392I Table5-1).
// Neither the BQ pin's ADC behavior nor 100mA whole-input compliance is accepted.
export default()=> <board width="32mm" height="22mm" layers={4} routingDisabled>
 <REF3312AIDBZR name="U2040" pcbX={0} pcbY={0} schX={0} schY={0} connections={{pin1:'net.CHG_REGN_BOUNDARY',pin2:'net.CHG_LIMIT_1V25_REVIEW',pin3:'net.GND'}}/>
 <C1u name="C2040" pcbX={-4} pcbY={2} schX={-5} schY={2} connections={{pin1:'net.CHG_REGN_BOUNDARY',pin2:'net.GND'}}/>
 <C1u name="C2041" pcbX={4} pcbY={2} schX={5} schY={2} connections={{pin1:'net.CHG_LIMIT_1V25_REVIEW',pin2:'net.GND'}}/>
 <R1k name="R2041" pcbX={4} pcbY={-2} schX={4} schY={-2} connections={{pin1:'net.CHG_LIMIT_1V25_REVIEW',pin2:'net.CHG_LIMIT_MID_REVIEW'}}/>
 <R1k name="R2042" pcbX={7} pcbY={-2} schX={8} schY={-2} connections={{pin1:'net.CHG_LIMIT_MID_REVIEW',pin2:'net.CHG_ILIM_HIZ_REVIEW'}}/>
 <R47k name="R2043" pcbX={5} pcbY={-5} schX={6} schY={-5} connections={{pin1:'net.CHG_LIMIT_1V25_REVIEW',pin2:'net.CHG_ILIM_HIZ_REVIEW'}}/>
 <R10k name="R2044" pcbX={8} pcbY={-7} schX={9} schY={-8} connections={{pin1:'net.CHG_ILIM_HIZ_REVIEW',pin2:'net.GND'}}/>
 </board>;
