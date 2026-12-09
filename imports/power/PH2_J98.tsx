// Source: JLCEDA/EasyEDA Official Library. Copyright and related rights belong to JLCEDA/EasyEDA.
// https://jlcpcb.com/partdetail/C53055418
// Battery connector variant: the two solder tabs carry no port (mechanical pads), so the part has exactly two pins.
import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["pin1"],
  pin2: ["pin2"],
} as const

export const PH2_0mm_2P_WT_J98 = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      supplierPartNumbers={{
  "jlcpcb": [
    "C53055418"
  ]
}}
      manufacturerPartNumber="PH2.0mm-2P-WT"
      footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.999998mm" pcbY="2.850007mm" width="0.999998mm" height="3.499993mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.999998mm" pcbY="2.850007mm" width="0.999998mm" height="3.499993mm" shape="rect" />
<smtpad pcbX="3.350006mm" pcbY="-2.850007mm" width="1.499997mm" height="3.499993mm" shape="rect" />
<smtpad pcbX="-3.350006mm" pcbY="-2.850007mm" width="1.499997mm" height="3.499993mm" shape="rect" />
<silkscreenpath route={[{"x":-1.7311370000001034,"y":1.70002199999999},{"x":-2.6499820000000227,"y":1.70002199999999},{"x":-2.6499820000000227,"y":3.150031800000079},{"x":-3.99999200000002,"y":3.150031800000079},{"x":-3.99999200000002,"y":-0.8688578000000007}]} />
<silkscreenpath route={[{"x":3.9999919999999065,"y":-0.8688578000000007},{"x":3.9999919999999065,"y":3.150031800000079},{"x":2.950006799999983,"y":3.150031800000079},{"x":2.950006799999983,"y":1.70002199999999},{"x":1.7311369999999897,"y":1.70002199999999}]} />
<silkscreenpath route={[{"x":0.2688590000000204,"y":1.70002199999999},{"x":-0.2688590000000204,"y":1.70002199999999}]} />
<silkscreenpath route={[{"x":-2.368829400000095,"y":-4.449978399999964},{"x":2.368880200000035,"y":-4.449978399999964}]} />
<silkscreencircle pcbX="-2.599944mm" pcbY="4.300093mm" radius="0.299974mm" />
<silkscreentext text="{NAME}" pcbX="0.0127mm" pcbY="5.602607mm" anchorAlignment="center" fontSize="1mm" />
<fabricationnotepath route={[{"x":-1.1999722000000475,"y":-1.8999707999998918},{"x":-1.69997120000005,"y":-3.6999671999999464},{"x":-0.4999736000000894,"y":-3.6999671999999464},{"x":-1.1999722000000475,"y":-1.8999707999998918}]} strokeWidth="0mm" isFilled hasStroke={false} />
<courtyardoutline outline={[{"x":-4.3500044999999545,"y":4.850003499999957},{"x":4.350004499999841,"y":4.850003499999957},{"x":4.350004499999841,"y":-4.850003499999843},{"x":-4.3500044999999545,"y":-4.850003499999843},{"x":-4.3500044999999545,"y":4.850003499999957}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C53055418.obj?uuid=5939c7dd6af44b46b1ca1752ff47e684",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C53055418.step?uuid=5939c7dd6af44b46b1ca1752ff47e684",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: -0.000025399999913133797, y: -1.8500380999999833, z: -2.85 },
      }}
      {...props}
    />
  )
}