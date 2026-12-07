// C140349 / TPS65150PWPR: JLCEDA/EasyEDA official library conversion for the carrier display bridge and LCD bias.
import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["FB"],
  pin2: ["DLY1"],
  pin3: ["DLY2"],
  pin4: ["VIN"],
  pin5: ["SW1"],
  pin6: ["SW2"],
  pin7: ["PGND1"],
  pin8: ["PGND2"],
  pin9: ["SUP"],
  pin10: ["VCOM"],
  pin11: ["IN"],
  pin12: ["FBP"],
  pin13: ["CTRL"],
  pin14: ["ADJ"],
  pin15: ["VGH"],
  pin16: ["CPI"],
  pin17: ["DRVP"],
  pin18: ["DRVN"],
  pin19: ["GND"],
  pin20: ["REF"],
  pin21: ["FBN"],
  pin22: ["COMP"],
  pin23: ["GD"],
  pin24: ["FDLY"],
  pin25: ["EP"]
} as const

const pinAttributes = {
  pin4: {requiresPower: true},
  pin7: {requiresGround: true},
  pin8: {requiresGround: true},
  pin19: {requiresGround: true}
} as const

export const TPS65150PWPR = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      pinAttributes={pinAttributes}
      supplierPartNumbers={{
  "jlcpcb": [
    "C140349"
  ]
}}
      manufacturerPartNumber="TPS65150PWPR"
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="-3.57505mm" pcbY="-2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin2"]} pcbX="-2.925064mm" pcbY="-2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin3"]} pcbX="-2.275078mm" pcbY="-2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin4"]} pcbX="-1.625092mm" pcbY="-2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin5"]} pcbX="-0.975106mm" pcbY="-2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin6"]} pcbX="-0.324866mm" pcbY="-2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin7"]} pcbX="0.32512mm" pcbY="-2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin8"]} pcbX="0.975106mm" pcbY="-2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin9"]} pcbX="1.625092mm" pcbY="-2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin10"]} pcbX="2.275078mm" pcbY="-2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin11"]} pcbX="2.925064mm" pcbY="-2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin12"]} pcbX="3.57505mm" pcbY="-2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin24"]} pcbX="-3.57505mm" pcbY="2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin23"]} pcbX="-2.925064mm" pcbY="2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin22"]} pcbX="-2.275078mm" pcbY="2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin21"]} pcbX="-1.625092mm" pcbY="2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin20"]} pcbX="-0.975106mm" pcbY="2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin19"]} pcbX="-0.324866mm" pcbY="2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin18"]} pcbX="0.32512mm" pcbY="2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin17"]} pcbX="0.975106mm" pcbY="2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin16"]} pcbX="1.625092mm" pcbY="2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin15"]} pcbX="2.275078mm" pcbY="2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin14"]} pcbX="2.925064mm" pcbY="2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin13"]} pcbX="3.57505mm" pcbY="2.654554mm" width="0.350012mm" height="1.808988mm" radius="0.175006mm" shape="pill" />
<smtpad portHints={["pin25"]} pcbX="0mm" pcbY="0mm" width="6.4000126mm" height="2.6500074mm" shape="rect" />
<silkscreenpath route={[{"x":-4.401210399999968,"y":-1.5214091999999937},{"x":-4.401210399999968,"y":1.5214092000001074},{"x":4.401210400000082,"y":1.5214092000001074},{"x":4.401210400000082,"y":-1.5214091999999937},{"x":-4.401210399999968,"y":-1.5214091999999937}]} />
<silkscreencircle pcbX="-3.57505mm" pcbY="-0.769112mm" radius="0.150114mm" />
<silkscreencircle pcbX="-4.20243mm" pcbY="-2.654554mm" radius="0.150114mm" />
<silkscreentext text="{NAME}" pcbX="0.0127mm" pcbY="4.3782mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-4.149992200000042,"y":3.8090480000000753},{"x":4.149992200000042,"y":3.8090480000000753},{"x":4.149992200000042,"y":-3.8090480000000753},{"x":-4.149992200000042,"y":-3.8090480000000753},{"x":-4.149992200000042,"y":3.8090480000000753}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C140349.obj?uuid=3217b10c00244e398721de73edce0343",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C140349.step?uuid=3217b10c00244e398721de73edce0343",
        pcbRotationOffset: 90,
        modelOriginPosition: { x: 0, y: 0, z: -0.074144 },
      }}
      {...props}
    />
  )
}