// Public JLCEDA/EasyEDA Official Library; rights remain with respective owners.
// C263359 / SS16-PEC; isolated backlight study only.
import type { DiodeProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["cathode","neg"],
  pin2: ["anode","pos"]
} as const

export const SS16_PEC = (props: DiodeProps) => {
  const { name = "D1", ...restProps } = props

  return (
    <diode
      name={name}
      pinLabels={pinLabels}
      supplierPartNumbers={{
  "jlcpcb": [
    "C263359"
  ]
}}
      manufacturerPartNumber="SS16-PEC"
      footprint={<footprint>
        <smtpad portHints={["pin2","anode","pos"]} pcbX="2.5654mm" pcbY="0mm" width="2.0463764mm" height="1.620012mm" shape="rect" />
<smtpad portHints={["pin1","cathode","neg"]} pcbX="-2.5654mm" pcbY="0mm" width="2.0463764mm" height="1.620012mm" shape="rect" />
<silkscreenpath route={[{"x":-2.701137600000038,"y":1.3636751999999888},{"x":2.7011883999998645,"y":1.3636751999999888}]} />
<silkscreenpath route={[{"x":-2.701137600000038,"y":-1.3637260000000424},{"x":2.7011883999998645,"y":-1.3637260000000424}]} />
<silkscreenpath route={[{"x":-1.3389356000001271,"y":1.3636751999999888},{"x":-1.3389356000001271,"y":-1.3637260000000424}]} />
<silkscreenpath route={[{"x":2.7011883999998645,"y":1.3636751999999888},{"x":2.7011883999998645,"y":1.0131805999999415}]} />
<silkscreenpath route={[{"x":2.7011883999998645,"y":-1.3637260000000424},{"x":2.7011883999998645,"y":-1.0132313999999951}]} />
<silkscreentext text="{NAME}" pcbX="0.0127mm" pcbY="2.4478mm" anchorAlignment="center" fontSize="1mm" />
<fabricationnotepath route={[{"x":-2.4318468000000166,"y":-0.09659620000002178},{"x":-2.4318468000000166,"y":0.09654539999996814},{"x":-1.6593566000000237,"y":0.09654539999996814},{"x":-1.6593566000000237,"y":-0.09659620000002178},{"x":-2.4318468000000166,"y":-0.09659620000002178}]} strokeWidth="0mm" isFilled hasStroke={false} />
<fabricationnotepath route={[{"x":2.4318975999999566,"y":-0.09659620000002178},{"x":2.4318975999999566,"y":0.09654539999996814},{"x":1.6594073999999637,"y":0.09654539999996814},{"x":1.6594073999999637,"y":-0.09659620000002178},{"x":2.4318975999999566,"y":-0.09659620000002178}]} strokeWidth="0mm" isFilled hasStroke={false} />
<fabricationnotepath route={[{"x":2.1422105999999985,"y":-0.6437630000000354},{"x":2.1422105999999985,"y":0.6437121999999817},{"x":1.9490944000000354,"y":0.6437121999999817},{"x":1.9490944000000354,"y":-0.6437630000000354},{"x":2.1422105999999985,"y":-0.6437630000000354}]} strokeWidth="0mm" isFilled hasStroke={false} />
<fabricationnotepath route={[{"x":-1.3999972000001435,"y":-1.2999973999999384},{"x":-1.249984799999993,"y":-1.2999973999999384},{"x":-1.249984799999993,"y":1.299997400000052},{"x":-1.3999972000001435,"y":1.299997400000052},{"x":-1.3999972000001435,"y":-1.2999973999999384}]} strokeWidth="0mm" isFilled hasStroke={false} />
<courtyardoutline outline={[{"x":-3.8385882000001175,"y":1.5499974000001657},{"x":3.838588200000004,"y":1.5499974000001657},{"x":3.838588200000004,"y":-1.549997400000052},{"x":-3.8385882000001175,"y":-1.549997400000052},{"x":-3.8385882000001175,"y":1.5499974000001657}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C263359.obj?uuid=2d6815f402d44d04bc2f16e0aa372649",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C263359.step?uuid=2d6815f402d44d04bc2f16e0aa372649",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: 0, y: 0, z: -0.1 },
      }}
      {...restProps}
    />
  )
}