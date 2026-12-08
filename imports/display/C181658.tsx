// C181658 / TPS65105PWPR: JLCEDA/EasyEDA official library conversion for the carrier DSI panel supply.
import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["FB1"],
  pin2: ["FB4"],
  pin3: ["BASE"],
  pin4: ["VIN"],
  pin5: ["SW1"],
  pin6: ["SW2"],
  pin7: ["PGND1"],
  pin8: ["PGND2"],
  pin9: ["SUP"],
  pin10: ["VCOM"],
  pin11: ["VCOMIN"],
  pin12: ["FB3"],
  pin13: ["OUT3"],
  pin14: ["C2_POS"],
  pin15: ["C2_NEG","MODE"],
  pin16: ["C1_POS"],
  pin17: ["C1_NEG"],
  pin18: ["DRV"],
  pin19: ["EP"],
  pin20: ["REF"],
  pin21: ["FB2"],
  pin22: ["COMP"],
  pin23: ["ENR"],
  pin24: ["EN"],
  pin25: ["pin25"]
} as const

const pinAttributes = {
  pin4: {requiresPower: true},
  pin7: {requiresGround: true},
  pin8: {requiresGround: true}
} as const

export const TPS65105PWPR = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      pinAttributes={pinAttributes}
      supplierPartNumbers={{
  "jlcpcb": [
    "C181658"
  ]
}}
      manufacturerPartNumber="TPS65105PWPR"
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="-3.57505mm" pcbY="-2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin2"]} pcbX="-2.925064mm" pcbY="-2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin3"]} pcbX="-2.275078mm" pcbY="-2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin4"]} pcbX="-1.625092mm" pcbY="-2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin5"]} pcbX="-0.975106mm" pcbY="-2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin6"]} pcbX="-0.324866mm" pcbY="-2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin7"]} pcbX="0.32512mm" pcbY="-2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin8"]} pcbX="0.975106mm" pcbY="-2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin9"]} pcbX="1.625092mm" pcbY="-2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin10"]} pcbX="2.275078mm" pcbY="-2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin11"]} pcbX="2.925064mm" pcbY="-2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin12"]} pcbX="3.57505mm" pcbY="-2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin24"]} pcbX="-3.57505mm" pcbY="2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin23"]} pcbX="-2.925064mm" pcbY="2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin22"]} pcbX="-2.275078mm" pcbY="2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin21"]} pcbX="-1.625092mm" pcbY="2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin20"]} pcbX="-0.975106mm" pcbY="2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin19"]} pcbX="-0.324866mm" pcbY="2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin18"]} pcbX="0.32512mm" pcbY="2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin17"]} pcbX="0.975106mm" pcbY="2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin16"]} pcbX="1.625092mm" pcbY="2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin15"]} pcbX="2.275078mm" pcbY="2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin14"]} pcbX="2.925064mm" pcbY="2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin13"]} pcbX="3.57505mm" pcbY="2.873248mm" width="0.3430016mm" height="1.746504mm" radius="0.1715008mm" shape="pill" />
<smtpad portHints={["pin25"]} pcbX="0mm" pcbY="0mm" width="4.6399958mm" height="2.0049998mm" shape="rect" />
<silkscreenpath route={[{"x":-3.976192200000014,"y":-1.7713960000000952},{"x":-3.976192200000014,"y":1.7713959999999815},{"x":3.976192200000014,"y":1.7713959999999815},{"x":3.976192200000014,"y":-1.7713960000000952},{"x":-3.976192200000014,"y":-1.7713960000000952}]} />
<silkscreencircle pcbX="-3.57505mm" pcbY="-1.019048mm" radius="0.150114mm" />
<silkscreencircle pcbX="-4.198874mm" pcbY="-2.873248mm" radius="0.150114mm" />
<silkscreentext text="{NAME}" pcbX="-0.1778mm" pcbY="4.5814mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-4.149992200000042,"y":3.996499999999969},{"x":4.149992200000042,"y":3.996499999999969},{"x":4.149992200000042,"y":-3.996499999999969},{"x":-4.149992200000042,"y":-3.996499999999969},{"x":-4.149992200000042,"y":3.996499999999969}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C181658.obj?uuid=201b76eaa53c49c78e9369cc2765b531",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C181658.step?uuid=201b76eaa53c49c78e9369cc2765b531",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: 0, y: 0, z: -0.65 },
      }}
      {...props}
    />
  )
}