// @ts-nocheck
import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["SDO","SA0"],
  pin2: ["SDX"],
  pin3: ["SCX"],
  pin4: ["INT1"],
  pin5: ["VDDIO"],
  pin6: ["GND1"],
  pin7: ["GND2"],
  pin8: ["VDD"],
  pin9: ["INT2"],
  pin10: ["OSC_AUX"],
  pin11: ["SDO_AUX"],
  pin12: ["CS"],
  pin13: ["SCL"],
  pin14: ["SDA"]
} as const

const pinAttributes = {
  pin6: {requiresGround: true},
  pin7: {requiresGround: true},
  pin8: {requiresPower: true}
} as const

export const LSM6DSOXTR = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      pinAttributes={pinAttributes}
      supplierPartNumbers={{
  "jlcpcb": [
    "C481766"
  ]
}}
      manufacturerPartNumber="LSM6DSOXTR"
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="-1.1749532mm" pcbY="0.750062mm" width="0.499999mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="-1.1749532mm" pcbY="0.249936mm" width="0.499999mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin3"]} pcbX="-1.1749532mm" pcbY="-0.249936mm" width="0.499999mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin4"]} pcbX="-1.1749532mm" pcbY="-0.750062mm" width="0.499999mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin5"]} pcbX="-0.499872mm" pcbY="-0.9250172mm" width="0.2800096mm" height="0.499999mm" shape="rect" />
<smtpad portHints={["pin6"]} pcbX="0mm" pcbY="-0.9250172mm" width="0.2800096mm" height="0.499999mm" shape="rect" />
<smtpad portHints={["pin7"]} pcbX="0.500126mm" pcbY="-0.9250172mm" width="0.2800096mm" height="0.499999mm" shape="rect" />
<smtpad portHints={["pin8"]} pcbX="1.1749532mm" pcbY="-0.750062mm" width="0.499999mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin9"]} pcbX="1.1749532mm" pcbY="-0.249936mm" width="0.499999mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin10"]} pcbX="1.1749532mm" pcbY="0.249936mm" width="0.499999mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin11"]} pcbX="1.1749532mm" pcbY="0.750062mm" width="0.499999mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin12"]} pcbX="0.500126mm" pcbY="0.9250172mm" width="0.2800096mm" height="0.499999mm" shape="rect" />
<smtpad portHints={["pin13"]} pcbX="0mm" pcbY="0.9250172mm" width="0.2800096mm" height="0.499999mm" shape="rect" />
<smtpad portHints={["pin14"]} pcbX="-0.499872mm" pcbY="0.9250172mm" width="0.2800096mm" height="0.499999mm" shape="rect" />
<silkscreenpath route={[{"x":0.830503799999974,"y":1.326210200000105},{"x":1.5761969999998655,"y":1.326210200000105},{"x":1.5761969999998655,"y":1.0804906000000756}]} />
<silkscreenpath route={[{"x":0.830503799999974,"y":-1.326210200000105},{"x":1.5761969999998655,"y":-1.326210200000105},{"x":1.5761969999998655,"y":-1.0804906000000756}]} />
<silkscreenpath route={[{"x":-0.830503799999974,"y":1.326210200000105},{"x":-1.5761970000000929,"y":1.326210200000105},{"x":-1.5761970000000929,"y":1.0804906000000756}]} />
<silkscreenpath route={[{"x":-0.830503799999974,"y":-1.326210200000105},{"x":-1.5761970000000929,"y":-1.326210200000105},{"x":-1.5761970000000929,"y":-1.0804906000000756}]} />
<silkscreencircle pcbX="-1.778mm" pcbY="0.762mm" radius="0.07493mm" />
<silkscreentext text="{NAME}" pcbX="-0.1397mm" pcbY="2.3208mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-1.7499970000000076,"y":1.500010199999906},{"x":1.7499969999998939,"y":1.500010199999906},{"x":1.7499969999998939,"y":-1.499984799999993},{"x":-1.7499970000000076,"y":-1.499984799999993},{"x":-1.7499970000000076,"y":1.500010199999906}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C481766.obj?uuid=f43373e142124ec98babb70d58d97864",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C481766.step?uuid=f43373e142124ec98babb70d58d97864",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: 0, y: -0.000012700000070253736, z: 0 },
      }}
      {...props}
    />
  )
}