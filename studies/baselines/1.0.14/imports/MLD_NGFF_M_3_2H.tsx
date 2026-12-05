// @ts-nocheck
import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["pin1"],
  pin2: ["pin2"],
  pin3: ["pin3"],
  pin4: ["pin4"],
  pin5: ["pin5"],
  pin6: ["pin6"],
  pin7: ["pin7"],
  pin8: ["pin8"],
  pin9: ["pin9"],
  pin10: ["pin10"],
  pin11: ["pin11"],
  pin12: ["pin12"],
  pin13: ["pin13"],
  pin14: ["pin14"],
  pin15: ["pin15"],
  pin16: ["pin16"],
  pin17: ["pin17"],
  pin18: ["pin18"],
  pin19: ["pin19"],
  pin20: ["pin20"],
  pin21: ["pin21"],
  pin22: ["pin22"],
  pin23: ["pin23"],
  pin24: ["pin24"],
  pin25: ["pin25"],
  pin26: ["pin26"],
  pin27: ["pin27"],
  pin28: ["pin28"],
  pin29: ["pin29"],
  pin30: ["pin30"],
  pin31: ["pin31"],
  pin32: ["pin32"],
  pin33: ["pin33"],
  pin34: ["pin34"],
  pin35: ["pin35"],
  pin36: ["pin36"],
  pin37: ["pin37"],
  pin38: ["pin38"],
  pin39: ["pin39"],
  pin40: ["pin40"],
  pin41: ["pin41"],
  pin42: ["pin42"],
  pin43: ["pin43"],
  pin44: ["pin44"],
  pin45: ["pin45"],
  pin46: ["pin46"],
  pin47: ["pin47"],
  pin48: ["pin48"],
  pin49: ["pin49"],
  pin50: ["pin50"],
  pin51: ["pin51"],
  pin52: ["pin52"],
  pin53: ["pin53"],
  pin54: ["pin54"],
  pin55: ["pin55"],
  pin56: ["pin56"],
  pin57: ["pin57"],
  pin58: ["pin58"],
  pin67: ["pin67"],
  pin68: ["pin68"],
  pin69: ["pin69"],
  pin70: ["pin70"],
  pin71: ["pin71"],
  pin72: ["pin72"],
  pin73: ["pin73"],
  pin74: ["pin74"],
  pin75: ["pin75"],
  pin76: ["pin76"],
  pin77: ["pin77"]
} as const

export const MLD_NGFF_M_3_2H = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      supplierPartNumbers={{
  "jlcpcb": [
    "C52766481"
  ]
}}
      manufacturerPartNumber="MLD-NGFF-M-3.2H"
      footprint={<footprint>
        <hole pcbX="-9.99998mm" pcbY="-1.500124mm" diameter="1.1000232mm" />
<hole pcbX="9.99998mm" pcbY="-1.500124mm" diameter="1.5999968mm" />
<smtpad portHints={["pin1"]} pcbX="-9.249918mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin3"]} pcbX="-8.750046mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin5"]} pcbX="-8.24992mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin7"]} pcbX="-7.750048mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin9"]} pcbX="-7.249922mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin11"]} pcbX="-6.75005mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin13"]} pcbX="-6.249924mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin15"]} pcbX="-5.750052mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin17"]} pcbX="-5.249926mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin19"]} pcbX="-4.750054mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin21"]} pcbX="-4.249928mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin23"]} pcbX="-3.750056mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin25"]} pcbX="-3.24993mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin27"]} pcbX="-2.750058mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin29"]} pcbX="-2.249932mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin31"]} pcbX="-1.75006mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin33"]} pcbX="-1.249934mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin35"]} pcbX="-0.750062mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin37"]} pcbX="-0.249936mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin39"]} pcbX="0.249936mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin41"]} pcbX="0.750062mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin43"]} pcbX="1.249934mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin45"]} pcbX="1.75006mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin47"]} pcbX="2.249932mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin49"]} pcbX="2.750058mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin51"]} pcbX="3.24993mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin53"]} pcbX="3.750056mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin55"]} pcbX="4.249928mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin57"]} pcbX="4.750054mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin75"]} pcbX="9.249918mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin73"]} pcbX="8.750046mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin71"]} pcbX="8.24992mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin69"]} pcbX="7.750048mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin67"]} pcbX="7.249922mm" pcbY="3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin38"]} pcbX="0mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin36"]} pcbX="-0.500126mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin34"]} pcbX="-0.999998mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin32"]} pcbX="-1.500124mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin30"]} pcbX="-1.999996mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin28"]} pcbX="-2.500122mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin26"]} pcbX="-2.999994mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin24"]} pcbX="-3.50012mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin22"]} pcbX="-3.999992mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin20"]} pcbX="-4.500118mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin18"]} pcbX="-4.99999mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin16"]} pcbX="-5.500116mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin14"]} pcbX="-5.999988mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin12"]} pcbX="-6.500114mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin10"]} pcbX="-6.999986mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin8"]} pcbX="-7.500112mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin6"]} pcbX="-7.999984mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin4"]} pcbX="-8.50011mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="-8.999982mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin40"]} pcbX="0.499872mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin42"]} pcbX="0.999998mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin44"]} pcbX="1.49987mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin46"]} pcbX="1.999996mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin48"]} pcbX="2.499868mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin50"]} pcbX="2.999994mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin52"]} pcbX="3.499866mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin54"]} pcbX="3.999992mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin56"]} pcbX="4.499864mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin58"]} pcbX="4.99999mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin74"]} pcbX="8.999982mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin72"]} pcbX="8.499856mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin70"]} pcbX="7.999984mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin68"]} pcbX="7.499858mm" pcbY="-3.774948mm" width="0.2999994mm" height="1.5500096mm" shape="rect" />
<smtpad portHints={["pin76"]} pcbX="-10.349992mm" pcbY="2.999994mm" width="1.1999976mm" height="2.7500072mm" shape="rect" />
<smtpad portHints={["pin77"]} pcbX="10.349992mm" pcbY="2.999994mm" width="1.1999976mm" height="2.7500072mm" shape="rect" />
<silkscreenpath route={[{"x":-10.921974599999885,"y":-4.10204920000001},{"x":-10.921974599999885,"y":1.3938249999999925}]} />
<silkscreenpath route={[{"x":10.92497179999998,"y":-1.143279399999983},{"x":10.92497179999998,"y":1.3938504000000194}]} />
<silkscreenpath route={[{"x":10.92497179999998,"y":-4.100042600000052},{"x":10.92497179999998,"y":-1.8568162000000257}]} />
<silkscreenpath route={[{"x":6.868845800000031,"y":3.0499558000000206},{"x":5.131130200000143,"y":3.0499558000000206}]} />
<silkscreenpath route={[{"x":9.381109000000038,"y":-4.10204920000001},{"x":10.7950254000001,"y":-4.10204920000001}]} />
<silkscreenpath route={[{"x":5.381117000000131,"y":-4.10204920000001},{"x":7.118832600000019,"y":-4.10204920000001}]} />
<silkscreenpath route={[{"x":-10.921974599999885,"y":-4.10204920000001},{"x":-9.381134399999837,"y":-4.10204920000001}]} />
<silkscreentext text="{NAME}" pcbX="0.0508mm" pcbY="6.756148mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-11.199990800000023,"y":4.799952800000028},{"x":11.199990800000137,"y":4.799952800000028},{"x":11.199990800000137,"y":-4.799952800000028},{"x":-11.199990800000023,"y":-4.799952800000028},{"x":-11.199990800000023,"y":4.799952800000028}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C52766481.obj?uuid=f9b3975efbaf4a2290f7a6ba06daea48",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C52766481.step?uuid=f9b3975efbaf4a2290f7a6ba06daea48",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: -0.005013200000070661, y: -0.18748709999990743, z: -0.05000120000000008 },
      }}
      {...props}
    />
  )
}