import type { ChipProps } from "@tscircuit/props"

// Bare 2.5 mm round copper solder pad (battery lead): no part, nothing to assemble (doNotPlace keeps it off the BOM/CPL).
export const SolderPad25 = (props: ChipProps) => {
  const { name = "SP25", ...restProps } = props

  return (
    <chip
      name={name}
      doNotPlace
      noSchematicRepresentation
      pinLabels={{ pin1: ["pin1"] }}
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="0mm" pcbY="0mm" radius="1.25mm" shape="circle" />
<courtyardoutline outline={[{"x":-1.4,"y":1.4},{"x":1.4,"y":1.4},{"x":1.4,"y":-1.4},{"x":-1.4,"y":-1.4},{"x":-1.4,"y":1.4}]} />
      </footprint>}
      {...restProps}
    />
  )
}
