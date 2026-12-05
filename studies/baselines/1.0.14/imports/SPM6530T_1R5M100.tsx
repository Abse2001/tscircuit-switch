// @ts-nocheck
// Source: JLCEDA/EasyEDA Official Library. Copyright and related rights belong to JLCEDA/EasyEDA.
// https://lceda.cn/ | https://easyeda.com | https://jlcpcb.com/partdetail/C76854
// Converted component for this board; full raw supplier payload is not redistributed.
import type { InductorProps } from "@tscircuit/props"

export const SPM6530T_1R5M100 = (props: Omit<InductorProps, "inductance">) => {
  return (
    <inductor
      inductance="1.5uH"
      supplierPartNumbers={{
  "jlcpcb": [
    "C76854"
  ]
}}
      manufacturerPartNumber="SPM6530T-1R5M100"
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="-2.800096mm" pcbY="0mm" width="1.999996mm" height="3.3999932mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="2.800096mm" pcbY="0mm" width="1.999996mm" height="3.3999932mm" shape="rect" />
<silkscreenpath route={[{"x":3.6999925999999874,"y":-1.9311365999999879},{"x":3.6999925999999874,"y":-3.3999931999999973}]} />
<silkscreenpath route={[{"x":3.6999925999999874,"y":3.3999932000000115},{"x":3.6999925999999874,"y":1.931136600000002}]} />
<silkscreenpath route={[{"x":-3.699992600000016,"y":-1.9311365999999879},{"x":-3.699992600000016,"y":-3.3999931999999973}]} />
<silkscreenpath route={[{"x":-3.699992600000016,"y":3.3999932000000115},{"x":-3.699992600000016,"y":1.931136600000002}]} />
<silkscreenpath route={[{"x":-3.699992600000016,"y":3.3999932000000115},{"x":3.6999925999999874,"y":3.3999932000000115}]} />
<silkscreenpath route={[{"x":-2.793999999999997,"y":3.3020000000000067},{"x":-2.793999999999997,"y":2.5400000000000063}]} />
<silkscreenpath route={[{"x":-2.793999999999997,"y":2.5400000000000063},{"x":-3.5559999999999974,"y":2.5400000000000063}]} />
<silkscreenpath route={[{"x":3.700500599999998,"y":-3.3999931999999973},{"x":-3.6994846000000052,"y":-3.3999931999999973}]} />
<silkscreencircle pcbX="0.000254mm" pcbY="0mm" radius="1.143mm" />
<silkscreentext text="{NAME}" pcbX="-0.012446mm" pcbY="4.4036mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-4.050094000000016,"y":3.499980800000017},{"x":4.050094000000001,"y":3.499980800000017},{"x":4.050094000000001,"y":-3.500006199999987},{"x":-4.050094000000016,"y":-3.500006199999987},{"x":-4.050094000000016,"y":3.499980800000017}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C76854.obj?uuid=1ede4f3721854ca7bc9f3b830ebf6363",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C76854.step?uuid=1ede4f3721854ca7bc9f3b830ebf6363",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: 0.000012700000013410317, y: 0.000012699999984988608, z: 0 },
      }}
      {...props}
    />
  )
}