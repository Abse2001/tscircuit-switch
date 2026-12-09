import type { ChipProps } from "@tscircuit/props"

// Bare 1.5 mm round copper test pad (motor or wire solder point): no part, nothing to assemble (doNotPlace keeps it off the BOM/CPL).
export const TestPad15 = (props: ChipProps) => {
  const { name = "TP15", ...restProps } = props

  return (
    <chip
      name={name}
      doNotPlace
      noSchematicRepresentation
      pinLabels={{ pin1: ["pin1"] }}
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="0mm" pcbY="0mm" radius="0.75mm" shape="circle" />
<courtyardoutline outline={[{"x":-0.9,"y":0.9},{"x":0.9,"y":0.9},{"x":0.9,"y":-0.9},{"x":-0.9,"y":-0.9},{"x":-0.9,"y":0.9}]} />
      </footprint>}
      {...restProps}
    />
  )
}
