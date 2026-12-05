// @ts-nocheck
import type { InductorProps } from "@tscircuit/props"

export const SRN3015_2R2M = (props: Omit<InductorProps, "inductance">) => {
  return (
    <inductor
      inductance="2.2uH"
      supplierPartNumbers={{
  "jlcpcb": [
    "C2041716"
  ]
}}
      manufacturerPartNumber="SRN3015-2R2M"
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="-0.999998mm" pcbY="0mm" width="1.499997mm" height="3.1999936mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="0.999998mm" pcbY="0mm" width="1.499997mm" height="3.1999936mm" shape="rect" />
<silkscreenpath route={[{"x":-1.4999969999998939,"y":-1.7999964000000546},{"x":1.4999970000001213,"y":-1.7999964000000546}]} />
<silkscreenpath route={[{"x":-1.4999969999998939,"y":1.7999964000000546},{"x":1.4999970000001213,"y":1.7999964000000546}]} />
<silkscreentext text="{NAME}" pcbX="-0.009398mm" pcbY="2.8034mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-2.0119979999999487,"y":2.0534000000000106},{"x":1.9932020000001103,"y":2.0534000000000106},{"x":1.9932020000001103,"y":-2.0534000000000106},{"x":-2.0119979999999487,"y":-2.0534000000000106},{"x":-2.0119979999999487,"y":2.0534000000000106}]} />
      </footprint>}
      
      {...props}
    />
  )
}