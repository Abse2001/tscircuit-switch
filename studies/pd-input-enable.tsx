// Isolated DC enable/bias study. NOT installed; no full input protection claim.
import{cloneElement}from'react';
import{TPS259470ARPWR}from'../imports/TPS259470ARPWR';
import{TLV431AIDBZR}from'../imports/TLV431AIDBZR';
import{A_0402WGF4701TCE as R4k7}from'../imports/models/C25900';
import{A_0402WGF1202TCE as R12k}from'../imports/models/C25752';
import{A_0402WGF1001TCE as R1k}from'../imports/models/C11702';
import{A_0402WGF1002TCE as R10k}from'../imports/models/C25744';
import{A_0402WGF1003TCE as R100k}from'../imports/models/C25741';
import{A_0603WAF6201T5E as R6k2}from'../imports/R0603_6k2_1pct';
import{CL05B103KB5NNNC as C10n}from'../imports/models/C15195';
import{CL05B104KO5NNNC as C100n}from'../imports/models/C1525';
// Supplier labels cover several variants; the fixture names only the 470A functions.
const Exact470A=(props:Parameters<typeof TPS259470ARPWR>[0])=>cloneElement(TPS259470ARPWR(props),{pinLabels:{pin1:['EN_UVLO'],pin2:['OVLO'],pin3:['AUXOFF'],pin4:['FLT_N'],pin5:['IN'],pin6:['OUT'],pin7:['DVDT'],pin8:['GND'],pin9:['ILM'],pin10:['ITIMER']}});
export default()=> <board width="46mm" height="32mm" layers={4} routingDisabled>
 <Exact470A name="U198" pcbX={9} pcbY={0} schX={9} schY={0} connections={{pin1:'net.INPUT_EN_BIAS',pin2:'net.PD_SINK_GATE_N_BOUNDARY',pin3:'net.INPUT_AUXOFF_BOUNDARY',pin4:'net.INPUT_FAULT_N_BOUNDARY',pin5:'net.RAW_VBUS_BOUNDARY',pin6:'net.SWITCHED_VBUS_REVIEW',pin7:'net.INPUT_DVDT',pin8:'net.GND',pin9:'net.INPUT_ILM',pin10:'net.INPUT_ITIMER_OPEN'}}/>
 <TLV431AIDBZR name="U199" pcbX={-9} pcbY={0} schX={-9} schY={0} connections={{pin1:'net.INPUT_REF_SENSE',pin2:'net.INPUT_BIAS_1V41_REVIEW',pin3:'net.GND'}}/>
 <R4k7 name="R1980" pcbX={-17} pcbY={9} schX={-17} schY={9} connections={{pin1:'net.RAW_VBUS_BOUNDARY',pin2:'net.INPUT_BIAS_MID_A'}}/>
 <R4k7 name="R1981" pcbX={-12} pcbY={9} schX={-12} schY={9} connections={{pin1:'net.INPUT_BIAS_MID_A',pin2:'net.INPUT_BIAS_1V41_REVIEW'}}/>
 <R4k7 name="R1982" pcbX={-17} pcbY={5} schX={-17} schY={5} connections={{pin1:'net.RAW_VBUS_BOUNDARY',pin2:'net.INPUT_BIAS_MID_B'}}/>
 <R4k7 name="R1983" pcbX={-12} pcbY={5} schX={-12} schY={5} connections={{pin1:'net.INPUT_BIAS_MID_B',pin2:'net.INPUT_BIAS_1V41_REVIEW'}}/>
 <R12k name="R1984" pcbX={-5} pcbY={8} schX={-5} schY={8} connections={{pin1:'net.INPUT_BIAS_1V41_REVIEW',pin2:'net.INPUT_REF_TOP_MID'}}/>
 <R1k name="R1985" pcbX={0} pcbY={8} schX={0} schY={8} connections={{pin1:'net.INPUT_REF_TOP_MID',pin2:'net.INPUT_REF_TOP_MID_2'}}/>
 <R1k name="R1991" pcbX={0} pcbY={12} schX={0} schY={12} connections={{pin1:'net.INPUT_REF_TOP_MID_2',pin2:'net.INPUT_REF_SENSE'}}/>
 <R100k name="R1986" pcbX={-4} pcbY={-5} schX={-4} schY={-5} connections={{pin1:'net.INPUT_REF_SENSE',pin2:'net.GND'}}/>
 <R10k name="R1987" pcbX={3} pcbY={4} schX={3} schY={4} connections={{pin1:'net.INPUT_BIAS_1V41_REVIEW',pin2:'net.INPUT_EN_BIAS'}}/>
 <R100k name="R1988" pcbX={3} pcbY={-4} schX={3} schY={-4} connections={{pin1:'net.INPUT_EN_BIAS',pin2:'net.GND'}}/>
 <R4k7 name="R1989" pcbX={9} pcbY={7} schX={9} schY={7} connections={{pin1:'net.INPUT_BIAS_1V41_REVIEW',pin2:'net.PD_SINK_GATE_N_BOUNDARY'}}/>
 <R6k2 name="R1990" pcbX={14} pcbY={4} schX={14} schY={4} connections={{pin1:'net.INPUT_ILM',pin2:'net.GND'}}/>
 <C10n name="C1980" pcbX={14} pcbY={-4} schX={14} schY={-4} connections={{pin1:'net.INPUT_DVDT',pin2:'net.GND'}}/>
 <C100n name="C1981" pcbX={5} pcbY={12} schX={5} schY={12} connections={{pin1:'net.RAW_VBUS_BOUNDARY',pin2:'net.GND'}}/>
 <C100n name="C1982" pcbX={17} pcbY={9} schX={17} schY={9} connections={{pin1:'net.SWITCHED_VBUS_REVIEW',pin2:'net.GND'}}/>
</board>;
