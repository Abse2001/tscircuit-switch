// @ts-nocheck
import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["GND1"],
  pin2: ["IN1"],
  pin3: ["N_EN1_"],
  pin4: ["N_EN2_"],
  pin5: ["GND2"],
  pin6: ["IN2"],
  pin7: ["N_EN3_"],
  pin8: ["N_EN4_"],
  pin9: ["N_OC4"],
  pin10: ["OUT4"],
  pin11: ["OUT3"],
  pin12: ["N_OC3"],
  pin13: ["N_OC2"],
  pin14: ["OUT2"],
  pin15: ["OUT1"],
  pin16: ["N_OC1"]
} as const

const pinAttributes = {
  pin1: {requiresGround: true},
  pin5: {requiresGround: true}
} as const

export const TPS2054BDR = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      pinAttributes={pinAttributes}
      supplierPartNumbers={{
  "jlcpcb": [
    "C485546"
  ]
}}
      manufacturerPartNumber="TPS2054BDR"
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="-4.445mm" pcbY="-2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin2"]} pcbX="-3.175mm" pcbY="-2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin3"]} pcbX="-1.905mm" pcbY="-2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin4"]} pcbX="-0.635mm" pcbY="-2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin5"]} pcbX="0.635mm" pcbY="-2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin6"]} pcbX="1.905mm" pcbY="-2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin7"]} pcbX="3.175mm" pcbY="-2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin8"]} pcbX="4.445mm" pcbY="-2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin16"]} pcbX="-4.445mm" pcbY="2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin15"]} pcbX="-3.175mm" pcbY="2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin14"]} pcbX="-1.905mm" pcbY="2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin13"]} pcbX="-0.635mm" pcbY="2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin12"]} pcbX="0.635mm" pcbY="2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin11"]} pcbX="1.905mm" pcbY="2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin10"]} pcbX="3.175mm" pcbY="2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<smtpad portHints={["pin9"]} pcbX="4.445mm" pcbY="2.600071mm" width="0.5999988mm" height="1.5999968mm" radius="0.2999994mm" shape="pill" />
<silkscreenpath route={[{"x":5.000091600000019,"y":-2.0000214000000085},{"x":5.000091600000019,"y":1.9999706000000117}]} />
<silkscreenpath route={[{"x":-4.999888399999975,"y":1.9999706000000117},{"x":-4.999888399999975,"y":0.7499857999999904}]} />
<silkscreenpath route={[{"x":-4.999888399999975,"y":-2.0000214000000085},{"x":-4.999888399999975,"y":-0.7500365999999872}]} />
<silkscreenpath route={[{"x":-4.999888399999975,"y":1.9999706000000117},{"x":-4.9761393999999655,"y":1.9999706000000117}]} />
<silkscreenpath route={[{"x":-3.913860600000021,"y":1.9999706000000117},{"x":-3.7061393999999837,"y":1.9999706000000117}]} />
<silkscreenpath route={[{"x":-2.6438605999999822,"y":1.9999706000000117},{"x":-2.436139400000002,"y":1.9999706000000117}]} />
<silkscreenpath route={[{"x":-1.3738605999999436,"y":1.9999706000000117},{"x":-1.16613940000002,"y":1.9999706000000117}]} />
<silkscreenpath route={[{"x":-0.10386060000001862,"y":1.9999706000000117},{"x":0.10386060000001862,"y":1.9999706000000117}]} />
<silkscreenpath route={[{"x":1.16613940000002,"y":1.9999706000000117},{"x":1.3738606000000004,"y":1.9999706000000117}]} />
<silkscreenpath route={[{"x":2.4361394000000587,"y":1.9999706000000117},{"x":2.643860600000039,"y":1.9999706000000117}]} />
<silkscreenpath route={[{"x":3.7061393999999837,"y":1.9999706000000117},{"x":3.913860600000021,"y":1.9999706000000117}]} />
<silkscreenpath route={[{"x":4.976139400000022,"y":1.9999706000000117},{"x":5.000091600000019,"y":1.9999706000000117}]} />
<silkscreenpath route={[{"x":-4.999888399999975,"y":-2.0000214000000085},{"x":-4.9761393999999655,"y":-2.0000214000000085}]} />
<silkscreenpath route={[{"x":-3.913860600000021,"y":-2.0000214000000085},{"x":-3.7061393999999837,"y":-2.0000214000000085}]} />
<silkscreenpath route={[{"x":-2.6438605999999822,"y":-2.0000214000000085},{"x":-2.436139400000002,"y":-2.0000214000000085}]} />
<silkscreenpath route={[{"x":-1.3738605999999436,"y":-2.0000214000000085},{"x":-1.16613940000002,"y":-2.0000214000000085}]} />
<silkscreenpath route={[{"x":-0.10386060000001862,"y":-2.0000214000000085},{"x":0.10386060000001862,"y":-2.0000214000000085}]} />
<silkscreenpath route={[{"x":1.16613940000002,"y":-2.0000214000000085},{"x":1.3738606000000004,"y":-2.0000214000000085}]} />
<silkscreenpath route={[{"x":2.4361394000000587,"y":-2.0000214000000085},{"x":2.643860600000039,"y":-2.0000214000000085}]} />
<silkscreenpath route={[{"x":3.7061393999999837,"y":-2.0000214000000085},{"x":3.913860600000021,"y":-2.0000214000000085}]} />
<silkscreenpath route={[{"x":4.976139400000022,"y":-2.0000214000000085},{"x":5.000091600000019,"y":-2.0000214000000085}]} />
<silkscreenpath route={[{"x":-5.2068984,"y":-2.4638254000000046},{"x":-5.355639455997618,"y":-2.6144674297039785},{"x":-5.205628399999966,"y":-2.763844824014754},{"x":-5.055617344002314,"y":-2.6144674297039217},{"x":-5.204358399999933,"y":-2.4638254000000046}]} />
<silkscreenpath route={[{"x":-4.999888399999975,"y":0.7499857999999904},{"x":-4.767941649106888,"y":0.7132490632170061},{"x":-4.558699458167666,"y":0.6066348586743118},{"x":-4.392643913069378,"y":0.4405793287409381},{"x":-4.286029689417944,"y":0.2313371475381416},{"x":-4.249292931452658,"y":-0.0006095999999899959},{"x":-4.286029689417944,"y":-0.23255634753815002},{"x":-4.392643913069378,"y":-0.4417985287409749},{"x":-4.558699458167666,"y":-0.6078540586743486},{"x":-4.767941649106888,"y":-0.7144682632170145},{"x":-4.999888399999975,"y":-0.7512050000000272}]} />
<silkscreentext text="{NAME}" pcbX="-0.179578mm" pcbY="4.096895mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-5.199977399999966,"y":3.6500694000000067},{"x":5.200002800000107,"y":3.6500694000000067},{"x":5.200002800000107,"y":-3.6500694000000067},{"x":-5.199977399999966,"y":-3.6500694000000067},{"x":-5.199977399999966,"y":3.6500694000000067}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C485546.obj?uuid=35eb3630a43941e1a375b6d459fabe79",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C485546.step?uuid=35eb3630a43941e1a375b6d459fabe79",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: -0.000012700000013410317, y: -0.000012700000013410317, z: 0 },
      }}
      {...props}
    />
  )
}