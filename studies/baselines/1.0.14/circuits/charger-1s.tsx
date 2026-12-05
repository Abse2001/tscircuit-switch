// @ts-nocheck
import { BQ25798RQMR } from '../imports/BQ25798RQMR';

// Development schematic only. Its boundary nets are NOT connected to the carrier.
// TI SLUSDV2C: pin table pp. 4-6, PROG configuration p. 25.
// Passive ratings, inductor, input protection and thermistor circuit still need BOM review.
export default function Charger1SReview() {
  const caps: [string, string, string, string][] = [
    ['C1200','10uF','CHG_INPUT','GND'], ['C1201','10uF','CHG_INPUT','GND'],
    ['C1202','100nF','CHG_INPUT','GND'],
    ['C1203','10uF','CHG_PMID','GND'], ['C1204','10uF','CHG_PMID','GND'],
    ['C1205','10uF','CHG_PMID','GND'], ['C1206','100nF','CHG_PMID','GND'],
    ['C1207','10uF','CHG_SYS_1S','GND'], ['C1208','10uF','CHG_SYS_1S','GND'],
    ['C1209','10uF','CHG_SYS_1S','GND'], ['C1210','10uF','CHG_SYS_1S','GND'],
    ['C1211','10uF','CHG_SYS_1S','GND'], ['C1212','100nF','CHG_SYS_1S','GND'],
    ['C1213','10uF','CHG_BAT','GND'], ['C1214','10uF','CHG_BAT','GND'],
    ['C1215','4.7uF','CHG_REGN','GND'],
    ['C1216','47nF','CHG_BTST1','CHG_SW1'], ['C1217','47nF','CHG_BTST2','CHG_SW2'],
    ['C1218','1nF','CHG_SDRV','GND'],
  ];
  const resistors: [string,string,string,string][] = [
    ['R1200','4.7k','CHG_PROG','GND'], // 1S, 750 kHz at power-on
    ['R1201','100','CHG_BAT','CHG_BATP'],
    ['R1202','10k','CHG_REGN','CHG_CE_N'], // disable unless external open-drain permits charging
    ['R1203','100k','CHG_ILIM_HIZ','GND'], // hold converter in HiZ until a qualified input-limit circuit exists
    ['R1204','10k','CHG_LOGIC_3V3','CHG_SCL'],
    ['R1205','10k','CHG_LOGIC_3V3','CHG_SDA'],
    ['R1206','10k','CHG_LOGIC_3V3','CHG_INT_N'],
    ['R1207','10k','CHG_LOGIC_3V3','CHG_STAT_N'],
  ];
  return <board width="80mm" height="60mm" routingDisabled>
    <schematicsheet name="PWR1S" displayName="1S charger development — not connected to carrier" sheetWidth="56mm" sheetHeight="28mm">
    <BQ25798RQMR name="U120" schX={0} schY={0} schWidth={3.2} schHeight={6.4} schPinSpacing={0.4}
      schPinArrangement={{leftSide:{direction:"top-to-bottom",pins:[2,3,8,9,29,28,4,5,6,7,10,11,12,13]},rightSide:{direction:"top-to-bottom",pins:[25,26,19,22,23,18,16,17,20,14,15,21,1,24,27]}}}
      connections={{pin1:'net.CHG_STAT_N',pin2:'net.CHG_INPUT',pin3:'net.CHG_INPUT',
        pin4:'net.CHG_BTST1',pin5:'net.CHG_REGN',pin6:'net.CHG_DP_REVIEW',pin7:'net.CHG_DM_REVIEW',
        pin8:'net.CHG_INPUT',pin9:'net.CHG_INPUT',pin10:'net.GND',pin11:'net.GND',
        pin12:'net.CHG_QON_N',pin13:'net.CHG_CE_N',pin14:'net.CHG_SCL',pin15:'net.CHG_SDA',
        pin16:'net.CHG_PACK_TS_REVIEW',pin17:'net.CHG_ILIM_HIZ',pin18:'net.CHG_BATP',
        pin19:'net.CHG_BTST2',pin20:'net.CHG_PROG',pin21:'net.CHG_INT_N',
        pin22:'net.CHG_BAT',pin23:'net.CHG_BAT',pin24:'net.CHG_SDRV',pin25:'net.CHG_SYS_1S',
        pin26:'net.CHG_SW2',pin27:'net.GND',pin28:'net.CHG_SW1',pin29:'net.CHG_PMID'}} />
    <inductor name="L120" inductance="2.2uH" schX={0} schY={5}
      connections={{pin1:'net.CHG_SW1',pin2:'net.CHG_SW2'}} />
    {caps.map(([name,value,positive,negative],i)=><capacitor key={name} name={name}
      capacitance={value} schX={7+(i%4)*5} schY={8-Math.floor(i/4)*3.5}
      connections={{pin1:`net.${positive}`,pin2:`net.${negative}`}} />)}
    {resistors.map(([name,value,a,b],i)=><resistor key={name} name={name}
      resistance={value} schX={-7-(i%2)*7} schY={8-Math.floor(i/2)*4}
      connections={{pin1:`net.${a}`,pin2:`net.${b}`}} />)}
    </schematicsheet>
  </board>;
}
