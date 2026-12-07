// C246085 / ICN6211: JLCEDA/EasyEDA official library conversion for the carrier display bridge and LCD bias.
import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["DATA18"],
  pin2: ["DATA19"],
  pin3: ["VDD3"],
  pin4: ["DATA20"],
  pin5: ["DATA21"],
  pin6: ["DATA22"],
  pin7: ["DATA23"],
  pin8: ["TEST"],
  pin9: ["SCL"],
  pin10: ["SDA"],
  pin11: ["EN"],
  pin12: ["VDD1"],
  pin13: ["REF_CLK"],
  pin14: ["DA0P"],
  pin15: ["DA0N"],
  pin16: ["DA1P"],
  pin17: ["DA1N"],
  pin18: ["DACP"],
  pin19: ["DACN"],
  pin20: ["DA2P"],
  pin21: ["DA2N"],
  pin22: ["DA3P"],
  pin23: ["DA3N"],
  pin24: ["VDD2"],
  pin25: ["PCLK"],
  pin26: ["HSYNC"],
  pin27: ["VSYNC"],
  pin28: ["DATA_DB"],
  pin29: ["DATA0"],
  pin30: ["DATA1"],
  pin31: ["DATA2"],
  pin32: ["DATA3"],
  pin33: ["DATA4"],
  pin34: ["DATA5"],
  pin35: ["GND"],
  pin36: ["DATA6"],
  pin37: ["DATA7"],
  pin38: ["DATA8"],
  pin39: ["DATA9"],
  pin40: ["VCORE"],
  pin41: ["DATA10"],
  pin42: ["DATA11"],
  pin43: ["DATA12"],
  pin44: ["DATA13"],
  pin45: ["DATA14"],
  pin46: ["DATA15"],
  pin47: ["DATA16"],
  pin48: ["DATA17"],
  pin49: ["EP"]
} as const

const pinAttributes = {
  pin35: {requiresGround: true}
} as const

export const ICN6211 = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      pinAttributes={pinAttributes}
      supplierPartNumbers={{
  "jlcpcb": [
    "C246085"
  ]
}}
      manufacturerPartNumber="ICN6211"
      footprint={<footprint>
        <smtpad portHints={["pin49"]} pcbX="0mm" pcbY="-0mm" width="4.1999916mm" height="4.1999916mm" shape="rect" />
<smtpad portHints={["pin37"]} pcbX="2.199894mm" pcbY="2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin38"]} pcbX="1.800098mm" pcbY="2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin39"]} pcbX="1.400048mm" pcbY="2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin40"]} pcbX="0.999998mm" pcbY="2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin41"]} pcbX="0.599948mm" pcbY="2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin42"]} pcbX="0.200152mm" pcbY="2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin43"]} pcbX="-0.199898mm" pcbY="2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin44"]} pcbX="-0.599948mm" pcbY="2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin45"]} pcbX="-0.999998mm" pcbY="2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin46"]} pcbX="-1.400048mm" pcbY="2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin47"]} pcbX="-1.800098mm" pcbY="2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin48"]} pcbX="-2.199894mm" pcbY="2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin36"]} pcbX="2.9000196mm" pcbY="2.199894mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin35"]} pcbX="2.9000196mm" pcbY="1.79959mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin34"]} pcbX="2.9000196mm" pcbY="1.400048mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin33"]} pcbX="2.9000196mm" pcbY="0.999998mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin32"]} pcbX="2.9000196mm" pcbY="0.599948mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin31"]} pcbX="2.9000196mm" pcbY="0.199898mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin30"]} pcbX="2.9000196mm" pcbY="-0.199898mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin29"]} pcbX="2.9000196mm" pcbY="-0.599948mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin28"]} pcbX="2.9000196mm" pcbY="-0.999998mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin27"]} pcbX="2.9000196mm" pcbY="-1.400048mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin26"]} pcbX="2.9000196mm" pcbY="-1.79959mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin25"]} pcbX="2.9000196mm" pcbY="-2.199894mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin12"]} pcbX="-2.9000196mm" pcbY="-2.199894mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin11"]} pcbX="-2.9000196mm" pcbY="-1.79959mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin10"]} pcbX="-2.9000196mm" pcbY="-1.400048mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin9"]} pcbX="-2.9000196mm" pcbY="-0.999998mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin8"]} pcbX="-2.9000196mm" pcbY="-0.599948mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin7"]} pcbX="-2.9000196mm" pcbY="-0.199898mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin6"]} pcbX="-2.9000196mm" pcbY="0.199898mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin5"]} pcbX="-2.9000196mm" pcbY="0.599948mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin4"]} pcbX="-2.9000196mm" pcbY="0.999998mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin3"]} pcbX="-2.9000196mm" pcbY="1.400048mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="-2.9000196mm" pcbY="1.79959mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-2.9000196mm" pcbY="2.199894mm" width="0.5999988mm" height="0.1999996mm" shape="rect" />
<smtpad portHints={["pin13"]} pcbX="-2.199894mm" pcbY="-2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin14"]} pcbX="-1.800098mm" pcbY="-2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin15"]} pcbX="-1.400048mm" pcbY="-2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin16"]} pcbX="-0.999998mm" pcbY="-2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin17"]} pcbX="-0.599948mm" pcbY="-2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin18"]} pcbX="-0.199898mm" pcbY="-2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin19"]} pcbX="0.199898mm" pcbY="-2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin20"]} pcbX="0.599948mm" pcbY="-2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin21"]} pcbX="0.999998mm" pcbY="-2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin22"]} pcbX="1.400048mm" pcbY="-2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin23"]} pcbX="1.800098mm" pcbY="-2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<smtpad portHints={["pin24"]} pcbX="2.199894mm" pcbY="-2.9000196mm" width="0.1999996mm" height="0.5999988mm" shape="rect" />
<silkscreenpath route={[{"x":-2.9845253999999386,"y":2.6034492},{"x":-2.9845253999999386,"y":2.984449199999972},{"x":-2.603525399999853,"y":2.984449199999972}]} />
<silkscreenpath route={[{"x":2.9845254000000523,"y":-2.603474600000027},{"x":2.9845254000000523,"y":-2.9844745999999986},{"x":2.6035254000000805,"y":-2.9844745999999986}]} />
<silkscreenpath route={[{"x":-2.603474600000027,"y":-2.9845253999999386},{"x":-2.9844745999999986,"y":-2.9845253999999386},{"x":-2.9844745999999986,"y":-2.603525399999967}]} />
<silkscreenpath route={[{"x":2.603474600000027,"y":2.9845254000000523},{"x":2.9844745999999986,"y":2.9845254000000523},{"x":2.9844745999999986,"y":2.6035254000000805}]} />
<silkscreenpath route={[{"x":-3.399993199999926,"y":2.7999943999998322},{"x":-3.550622529249722,"y":2.948722755883864},{"x":-3.699987223559674,"y":2.798724400000083},{"x":-3.550622529249722,"y":2.6487260441163016},{"x":-3.399993199999926,"y":2.7974543999999923}]} />
<silkscreentext text="{NAME}" pcbX="-0.25273mm" pcbY="4.20167mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-3.450019000000111,"y":3.450019000000111},{"x":3.450019000000111,"y":3.450019000000111},{"x":3.450019000000111,"y":-3.4500189999999975},{"x":-3.450019000000111,"y":-3.4500189999999975},{"x":-3.450019000000111,"y":3.450019000000111}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C246085.obj?uuid=44e592ba449744bb861f4ebabfb9711c",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C246085.step?uuid=44e592ba449744bb861f4ebabfb9711c",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: 0, y: -0.000012700000070253736, z: -0.02 },
      }}
      {...props}
    />
  )
}