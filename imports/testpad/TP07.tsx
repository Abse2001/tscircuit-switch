import type { ChipProps } from "@tscircuit/props"

// Bare 0.7 mm round copper test pad (SWD probe point): no part, nothing to assemble (doNotPlace keeps it off the BOM/CPL).
export const TestPad07 = (props: ChipProps) => {
  const { name = "TP07", ...restProps } = props

  return (
    <chip
      name={name}
      doNotPlace
      noSchematicRepresentation
      pinLabels={{ pin1: ["pin1"] }}
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="0mm" pcbY="0mm" radius="0.35mm" shape="circle" />
<courtyardoutline outline={[{"x":-0.5,"y":0.5},{"x":0.5,"y":0.5},{"x":0.5,"y":-0.5},{"x":-0.5,"y":-0.5},{"x":-0.5,"y":0.5}]} />
      </footprint>}
      {...restProps}
    />
  )
}
