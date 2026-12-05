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
  pin12: ["pin12"]
} as const

const pinAttributes = {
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

export const HC_FPC_0_5_10P_FHH10 = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      pinAttributes={pinAttributes}
      supplierPartNumbers={{
  "jlcpcb": [
    "C49166976"
  ]
}}
      manufacturerPartNumber="HC-FPC-0.5-10P-FHH10"
      footprint={<footprint>
        <smtpad portHints={["pin10"]} pcbX="2.249551mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin9"]} pcbX="1.749679mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin8"]} pcbX="1.249553mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin7"]} pcbX="0.749681mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin6"]} pcbX="0.249555mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin5"]} pcbX="-0.250317mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin4"]} pcbX="-0.750443mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin3"]} pcbX="-1.250315mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="-1.750441mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-2.250313mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin11"]} pcbX="3.194939mm" pcbY="-1.249934mm" width="0.350012mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin12"]} pcbX="-3.194939mm" pcbY="-1.249934mm" width="0.350012mm" height="0.7999984mm" shape="rect" />
<silkscreenpath route={[{"x":-2.8424123999999438,"y":-1.7969991999999593},{"x":2.7999690000001465,"y":-1.7969991999999593}]} />
<silkscreenpath route={[{"x":2.630779599999869,"y":1.102995000000078},{"x":3.499967599999991,"y":1.102995000000078},{"x":3.499967599999991,"y":-0.597001599999885}]} />
<silkscreenpath route={[{"x":-3.5000184000000445,"y":-0.6594093999999586},{"x":-3.5000184000000445,"y":1.102995000000078},{"x":-2.631338400000004,"y":1.102995000000078}]} />
<silkscreentext text="{NAME}" pcbX="-0.012827mm" pcbY="2.679448mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-3.754996799999958,"y":1.9269842000001063},{"x":3.7549713999999312,"y":1.9269842000001063},{"x":3.7549713999999312,"y":-2.0730087999999114},{"x":-3.754996799999958,"y":-2.0730087999999114},{"x":-3.754996799999958,"y":1.9269842000001063}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C49166976.obj?uuid=4bb78557183641219d7160c83a1a41ab",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C49166976.step?uuid=4bb78557183641219d7160c83a1a41ab",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: 0.005012700000070147, y: -0.07698770000004052, z: -0.02 },
      }}
      {...props}
    />
  )
}