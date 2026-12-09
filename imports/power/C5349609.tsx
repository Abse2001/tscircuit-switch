// Source: JLCEDA/EasyEDA Official Library. Copyright and related rights belong to JLCEDA/EasyEDA.
// https://jlcpcb.com/partdetail/C5349609
import type { InductorProps } from "@tscircuit/props"

export const APH1040T2R2M = (props: Omit<InductorProps, "inductance">) => {
  return (
    <inductor
      inductance="2.2uH"
      supplierPartNumbers={{
  "jlcpcb": [
    "C5349609"
  ]
}}
      manufacturerPartNumber="APH1040T2R2M"
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="-4.949952mm" pcbY="0mm" width="3.499993mm" height="3.499993mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="4.949952mm" pcbY="0mm" width="3.499993mm" height="3.499993mm" shape="rect" />
<silkscreenpath route={[{"x":-5.500014400000055,"y":5.000015400000166},{"x":5.500014399999941,"y":4.999990000000025}]} />
<silkscreenpath route={[{"x":-5.500014400000055,"y":-5.000015400000052},{"x":5.500014399999941,"y":-4.999989999999912}]} />
<silkscreenpath route={[{"x":-5.500014400000055,"y":-5.000015400000052},{"x":-5.500014400000055,"y":-2.2811485999999377}]} />
<silkscreenpath route={[{"x":-5.500014400000055,"y":2.2811486000000514},{"x":-5.500014400000055,"y":5.000015400000166}]} />
<silkscreenpath route={[{"x":5.500014399999941,"y":-4.999989999999912},{"x":5.500014399999941,"y":-2.2811485999999377}]} />
<silkscreenpath route={[{"x":5.500014399999941,"y":2.2811486000000514},{"x":5.500014399999941,"y":4.999990000000025}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="6.0038mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-6.949948499999891,"y":5.249990000000025},{"x":6.949948499999891,"y":5.249990000000025},{"x":6.949948499999891,"y":-5.249989999999912},{"x":-6.949948499999891,"y":-5.249989999999912},{"x":-6.949948499999891,"y":5.249990000000025}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C5349609.obj?uuid=ace82c4a2fd2489881d6a760dfc5f25c",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C5349609.step?uuid=ace82c4a2fd2489881d6a760dfc5f25c",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: 0, y: 0.00004999999999988347, z: -0.01 },
      }}
      {...props}
    />
  )
}