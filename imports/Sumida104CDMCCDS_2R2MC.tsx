// Source: JLCEDA/EasyEDA Official Library. Copyright and related rights belong to JLCEDA/EasyEDA.
// https://lceda.cn/ | https://easyeda.com | https://jlcpcb.com/partdetail/C2639076
// Development boost study; raw supplier payload is not redistributed.
import type { InductorProps } from "@tscircuit/props"

export const A_104CDMCCDS_2R2MC = (props: Omit<InductorProps, "inductance">) => {
  return (
    <inductor
      inductance="2.2uH"
      supplierPartNumbers={{
  "jlcpcb": [
    "C2639076"
  ]
}}
      manufacturerPartNumber="104CDMCCDS-2R2MC"
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="-5.2000531mm" pcbY="0mm" width="3.499993mm" height="4.0999918mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="5.2000531mm" pcbY="0mm" width="3.499993mm" height="4.0999918mm" shape="rect" />
<silkscreenpath route={[{"x":5.749963100000059,"y":-5.000015400000052},{"x":-5.749988499999972,"y":-4.999989999999912}]} />
<silkscreenpath route={[{"x":-5.749988499999972,"y":5.000015400000166},{"x":5.749963100000059,"y":4.999990000000025}]} />
<silkscreenpath route={[{"x":5.749963100000059,"y":4.999990000000025},{"x":5.749963100000059,"y":2.2811486000000514}]} />
<silkscreenpath route={[{"x":5.749963100000059,"y":-2.2811485999999377},{"x":5.749963100000059,"y":-5.000015400000052}]} />
<silkscreenpath route={[{"x":-5.749988499999972,"y":5.000015400000166},{"x":-5.749988499999972,"y":2.2811486000000514}]} />
<silkscreenpath route={[{"x":-5.749988499999972,"y":-2.2811485999999377},{"x":-5.749988499999972,"y":-4.999989999999912}]} />
<silkscreentext text="{NAME}" pcbX="-0.0127127mm" pcbY="6.0292mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-7.200049599999943,"y":5.249990000000025},{"x":7.200049600000057,"y":5.249990000000025},{"x":7.200049600000057,"y":-5.249989999999912},{"x":-7.200049599999943,"y":-5.249989999999912},{"x":-7.200049599999943,"y":5.249990000000025}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C2639076.obj?uuid=962e52e1600d4d30ad4a9539b7c7ca52",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C2639076.step?uuid=962e52e1600d4d30ad4a9539b7c7ca52",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: 0, y: 0, z: -0.1 },
      }}
      {...props}
    />
  )
}