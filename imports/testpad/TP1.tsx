import type { ChipProps } from "@tscircuit/props"

// Bare 1.0 mm round copper test pad (SWD probe point): no part, nothing to assemble (doNotPlace keeps it off the BOM/CPL).
export const TestPad1 = (props: ChipProps) => {
  const { name = "TP1", ...restProps } = props

  return (
    <chip
      name={name}
      doNotPlace
      noSchematicRepresentation
      pinLabels={{ pin1: ["pin1"] }}
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="0mm" pcbY="0mm" radius="0.5mm" shape="circle" />
<courtyardoutline outline={[{"x":-0.65,"y":0.65},{"x":0.65,"y":0.65},{"x":0.65,"y":-0.65},{"x":-0.65,"y":-0.65},{"x":-0.65,"y":0.65}]} />
      </footprint>}
      {...restProps}
    />
  )
}
