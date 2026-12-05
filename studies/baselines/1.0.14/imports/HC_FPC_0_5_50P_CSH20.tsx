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
  pin52: ["pin52"]
} as const

const pinAttributes = {
  pin50: {},
  pin49: {},
  pin48: {},
  pin47: {},
  pin46: {},
  pin45: {},
  pin44: {},
  pin43: {},
  pin42: {},
  pin41: {},
  pin40: {},
  pin39: {},
  pin38: {},
  pin37: {},
  pin36: {},
  pin35: {},
  pin34: {},
  pin33: {},
  pin32: {},
  pin31: {},
  pin30: {},
  pin29: {},
  pin28: {},
  pin27: {},
  pin26: {},
  pin25: {},
  pin24: {},
  pin23: {},
  pin22: {},
  pin21: {},
  pin20: {},
  pin19: {},
  pin18: {},
  pin17: {},
  pin16: {},
  pin15: {},
  pin14: {},
  pin13: {},
  pin12: {},
  pin11: {},
  pin10: {},
  pin9: {},
  pin8: {},
  pin7: {},
  pin6: {},
  pin5: {},
  pin4: {},
  pin3: {},
  pin2: {},
  pin1: {}
} satisfies NonNullable<ChipProps["pinAttributes"]>

export const HC_FPC_0_5_50P_CSH20 = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      pinAttributes={pinAttributes}
      supplierPartNumbers={{
  "jlcpcb": [
    "C19273957"
  ]
}}
      manufacturerPartNumber="HC-FPC-0.5-50P-CSH20"
      footprint={<footprint>
        <smtpad portHints={["pin52"]} pcbX="14.199997mm" pcbY="-0.5999607mm" width="2.499995mm" height="3.1999936mm" shape="rect" />
<smtpad portHints={["pin51"]} pcbX="-14.199997mm" pcbY="-0.5999607mm" width="2.499995mm" height="3.1999936mm" shape="rect" />
<smtpad portHints={["pin50"]} pcbX="-12.249785mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin49"]} pcbX="-11.749913mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin48"]} pcbX="-11.249787mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin47"]} pcbX="-10.749915mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin46"]} pcbX="-10.249789mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin45"]} pcbX="-9.749917mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin44"]} pcbX="-9.249791mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin43"]} pcbX="-8.749919mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin42"]} pcbX="-8.249793mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin41"]} pcbX="-7.749921mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin40"]} pcbX="-7.249795mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin39"]} pcbX="-6.749923mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin38"]} pcbX="-6.249797mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin37"]} pcbX="-5.749925mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin36"]} pcbX="-5.249799mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin35"]} pcbX="-4.749927mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin34"]} pcbX="-4.249801mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin33"]} pcbX="-3.749929mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin32"]} pcbX="-3.249803mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin31"]} pcbX="-2.749931mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin30"]} pcbX="-2.249805mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin29"]} pcbX="-1.749933mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin28"]} pcbX="-1.249807mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin27"]} pcbX="-0.749935mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin26"]} pcbX="-0.249809mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin25"]} pcbX="0.250063mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin24"]} pcbX="0.750189mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin23"]} pcbX="1.250061mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin22"]} pcbX="1.750187mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin21"]} pcbX="2.250059mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin20"]} pcbX="2.750185mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin19"]} pcbX="3.250057mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin18"]} pcbX="3.750183mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin17"]} pcbX="4.250055mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin16"]} pcbX="4.750181mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin15"]} pcbX="5.250053mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin14"]} pcbX="5.750179mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin13"]} pcbX="6.250051mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin12"]} pcbX="6.750177mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin11"]} pcbX="7.250049mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin10"]} pcbX="7.750175mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin9"]} pcbX="8.250047mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin8"]} pcbX="8.750173mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin7"]} pcbX="9.250045mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin6"]} pcbX="9.750171mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin5"]} pcbX="10.250043mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin4"]} pcbX="10.750169mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin3"]} pcbX="11.250041mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="11.750167mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="12.250039mm" pcbY="1.2999593mm" width="0.2999994mm" height="1.7999964mm" shape="rect" />
<silkscreenpath route={[{"x":-15.493847599999981,"y":-3.5869752999998354},{"x":-15.493847599999981,"y":-2.426855699999919}]} />
<silkscreenpath route={[{"x":15.494101600000022,"y":-3.5869752999998354},{"x":-15.493847599999981,"y":-3.5869752999998354}]} />
<silkscreenpath route={[{"x":15.494101600000022,"y":-2.426855699999919},{"x":15.494101600000022,"y":-3.5869752999998354}]} />
<silkscreentext text="{NAME}" pcbX="0.000127mm" pcbY="3.2041993mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-15.699994499999889,"y":2.4499574999999822},{"x":15.699994500000003,"y":2.4499574999999822},{"x":15.699994500000003,"y":-4.124960499999929},{"x":-15.699994499999889,"y":-4.124960499999929},{"x":-15.699994499999889,"y":2.4499574999999822}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C19273957.obj?uuid=43726f44426f467281ee1d6fd2637565",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C19273957.step?uuid=43726f44426f467281ee1d6fd2637565",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: -0.00012700000002041634, y: 0.6999725999998647, z: -1 },
      }}
      {...props}
    />
  )
}