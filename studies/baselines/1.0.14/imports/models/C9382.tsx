// @ts-nocheck
import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["VCCA"],
  pin2: ["GND"],
  pin3: ["A"],
  pin4: ["B"],
  pin5: ["DIR"],
  pin6: ["VCCB"]
} as const

const pinAttributes = {
  pin2: {requiresGround: true}
} as const

export const SN74LVC1T45DCKR = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      pinAttributes={pinAttributes}
      supplierPartNumbers={{
  "jlcpcb": [
    "C9382"
  ]
}}
      manufacturerPartNumber="SN74LVC1T45DCKR"
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="0.9455658mm" pcbY="-0.649986mm" width="0.840994mm" height="0.3150108mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="0.9455658mm" pcbY="0mm" width="0.840994mm" height="0.3150108mm" shape="rect" />
<smtpad portHints={["pin3"]} pcbX="0.9455658mm" pcbY="0.649986mm" width="0.840994mm" height="0.3150108mm" shape="rect" />
<smtpad portHints={["pin4"]} pcbX="-0.9455658mm" pcbY="0.649986mm" width="0.840994mm" height="0.3150108mm" shape="rect" />
<smtpad portHints={["pin5"]} pcbX="-0.9455658mm" pcbY="0mm" width="0.840994mm" height="0.3150108mm" shape="rect" />
<smtpad portHints={["pin6"]} pcbX="-0.9455658mm" pcbY="-0.649986mm" width="0.840994mm" height="0.3150108mm" shape="rect" />
<silkscreenpath route={[{"x":0.7011923999998544,"y":1.0761980000000904},{"x":-0.7011924000000818,"y":1.0761980000000904}]} />
<silkscreenpath route={[{"x":0.7011923999998544,"y":-1.0761979999999767},{"x":-0.7011924000000818,"y":-1.0761979999999767}]} />
<silkscreencircle pcbX="0.997966mm" pcbY="-1.25984mm" radius="0.150114mm" />
<silkscreentext text="{NAME}" pcbX="0.0381mm" pcbY="2.0668mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-1.6160628000000088,"y":1.249998000000005},{"x":1.616062799999895,"y":1.249998000000005},{"x":1.616062799999895,"y":-1.249998000000005},{"x":-1.6160628000000088,"y":-1.249998000000005},{"x":-1.6160628000000088,"y":1.249998000000005}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C9382.obj?uuid=7a0f6368eaad4f179b3263108385ad41",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C9382.step?uuid=7a0f6368eaad4f179b3263108385ad41",
        pcbRotationOffset: 180,
        modelOriginPosition: { x: -0.000012700000070253736, y: 0, z: -0.1 },
      }}
      {...props}
    />
  )
}