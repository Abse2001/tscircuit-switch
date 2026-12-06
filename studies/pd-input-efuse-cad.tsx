// Single-part library/CAD fixture only; not a functioning or routed power path.
import{TPS259470ARPWR}from'../imports/TPS259470ARPWR';
export default()=> <board width="20mm" height="16mm" layers={4} routingDisabled>
 <TPS259470ARPWR name="U198" pcbX={0} pcbY={0} connections={{pin1:'net.EN_UVLO_UNQUALIFIED_BOUNDARY',pin2:'net.OVLO_UNQUALIFIED_BOUNDARY',pin3:'net.AUXOFF_BOUNDARY',pin4:'net.FAULT_N_BOUNDARY',pin5:'net.INPUT_UNQUALIFIED_BOUNDARY',pin6:'net.OUTPUT_UNQUALIFIED_BOUNDARY',pin7:'net.DVDT_UNQUALIFIED_BOUNDARY',pin8:'net.GND',pin9:'net.ILM_UNQUALIFIED_BOUNDARY',pin10:'net.ITIMER_UNQUALIFIED_BOUNDARY'}}/>
</board>;
