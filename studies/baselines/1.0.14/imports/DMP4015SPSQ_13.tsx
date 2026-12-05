// @ts-nocheck
// Source: JLCEDA/EasyEDA Official Library. Copyright and related rights belong to JLCEDA/EasyEDA.
// https://lceda.cn/ | https://easyeda.com | https://jlcpcb.com/partdetail/C384564
// Converted component for this board; full raw supplier payload is not redistributed.
import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["S3"],
  pin2: ["S2"],
  pin3: ["S1"],
  pin4: ["G"],
  pin5: ["D1"],
  pin6: ["D2"],
  pin7: ["D3"],
  pin8: ["D4"]
} as const

export const DMP4015SPSQ_13 = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      supplierPartNumbers={{
  "jlcpcb": [
    "C384564"
  ]
}}
      manufacturerPartNumber="DMP4015SPSQ-13"
      footprint={<footprint>
        <smtpad portHints={["pin5"]} pcbX="1.90627mm" pcbY="2.850007mm" width="0.6999986mm" height="1.27mm" shape="rect" />
<smtpad portHints={["pin6"]} pcbX="0.63627mm" pcbY="2.850007mm" width="0.6999986mm" height="1.27mm" shape="rect" />
<smtpad portHints={["pin7"]} pcbX="-0.63373mm" pcbY="2.850007mm" width="0.6999986mm" height="1.27mm" shape="rect" />
<smtpad portHints={["pin8"]} pcbX="-1.90627mm" pcbY="2.850007mm" width="0.6999986mm" height="1.27mm" shape="rect" />
<smtpad portHints={["pin4"]} pcbX="1.90627mm" pcbY="-2.850007mm" width="0.6999986mm" height="1.27mm" shape="rect" />
<smtpad portHints={["pin3"]} pcbX="0.63627mm" pcbY="-2.850007mm" width="0.6999986mm" height="1.27mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="-0.63373mm" pcbY="-2.850007mm" width="0.6999986mm" height="1.27mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-1.90373mm" pcbY="-2.850007mm" width="0.6999986mm" height="1.27mm" shape="rect" />
<smtpad portHints={["pin8"]} points={[{x: "-2.2100032mm", y: "2.6398728mm"}, {x: "-2.2100032mm", y: "2.039874mm"}, {x: "-2.7999944mm", y: "2.039874mm"}, {x: "-2.7999944mm", y: "1.3398754mm"}, {x: "-2.2100032mm", y: "1.3398754mm"}, {x: "-2.2100032mm", y: "-0.460121mm"}, {x: "-2.7999944mm", y: "-0.460121mm"}, {x: "-2.7999944mm", y: "-1.0601198mm"}, {x: "-2.2100032mm", y: "-1.0601198mm"}, {x: "-2.2100032mm", y: "-1.2601194mm"}, {x: "2.2100032mm", y: "-1.2601194mm"}, {x: "2.2100032mm", y: "-1.0601198mm"}, {x: "2.7999944mm", y: "-1.0601198mm"}, {x: "2.7999944mm", y: "-0.460121mm"}, {x: "2.2100032mm", y: "-0.460121mm"}, {x: "2.2100032mm", y: "1.3398754mm"}, {x: "2.7999944mm", y: "1.3398754mm"}, {x: "2.7999944mm", y: "2.039874mm"}, {x: "2.2100032mm", y: "2.039874mm"}, {x: "2.2100032mm", y: "2.6398728mm"}]} shape="polygon" />
<silkscreenpath route={[{"x":-2.5399999999999636,"y":-1.2999973999999384},{"x":-2.5399999999999636,"y":-2.9209999999998217},{"x":-2.4848819999999705,"y":-2.9209999999998217}]} />
<silkscreenpath route={[{"x":2.4874220000001515,"y":-2.9209999999998217},{"x":2.5400000000000773,"y":-2.9209999999998217},{"x":2.5400000000000773,"y":-1.2999973999999384}]} />
<silkscreenpath route={[{"x":-2.5399999999999636,"y":3.0480000000001155},{"x":-2.5399999999999636,"y":2.2500082000001385}]} />
<silkscreenpath route={[{"x":2.5400000000000773,"y":2.2500082000001385},{"x":2.5400000000000773,"y":3.0480000000001155},{"x":2.4874220000001515,"y":3.0480000000001155}]} />
<silkscreenpath route={[{"x":-2.5399999999999636,"y":1.1099800000000641},{"x":-2.5399999999999636,"y":-0.22773639999991246}]} />
<silkscreenpath route={[{"x":2.5400000000000773,"y":-0.22773639999991246},{"x":2.5400000000000773,"y":1.1099800000000641}]} />
<silkscreenpath route={[{"x":-2.487421999999924,"y":3.0480000000001155},{"x":-2.5399999999999636,"y":3.0480000000001155}]} />
<silkscreenpath route={[{"x":-1.2148819999999887,"y":3.0480000000001155},{"x":-1.325117999999975,"y":3.0480000000001155}]} />
<silkscreenpath route={[{"x":0.055118000000106804,"y":3.0480000000001155},{"x":-0.05257799999992585,"y":3.0480000000001155}]} />
<silkscreenpath route={[{"x":1.3251180000000886,"y":3.0480000000001155},{"x":1.217422000000056,"y":3.0480000000001155}]} />
<silkscreenpath route={[{"x":1.217422000000056,"y":-2.9209999999998217},{"x":1.3251180000000886,"y":-2.9209999999998217}]} />
<silkscreenpath route={[{"x":-0.05257799999992585,"y":-2.9209999999998217},{"x":0.055118000000106804,"y":-2.9209999999998217}]} />
<silkscreenpath route={[{"x":-1.3225779999999077,"y":-2.9209999999998217},{"x":-1.2148819999999887,"y":-2.9209999999998217}]} />
<silkscreencircle pcbX="-2.667mm" pcbY="-3.556127mm" radius="0.11176mm" />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="4.494913mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-3.049994399999946,"y":3.7350070000001097},{"x":3.0499944000000596,"y":3.7350070000001097},{"x":3.0499944000000596,"y":-3.735006999999996},{"x":-3.049994399999946,"y":-3.735006999999996},{"x":-3.049994399999946,"y":3.7350070000001097}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C384564.obj?uuid=6539157c6e024f308709d16d4be2e920",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C384564.step?uuid=6539157c6e024f308709d16d4be2e920",
        pcbRotationOffset: 180,
        modelOriginPosition: { x: -0.000012699999842880061, y: 0, z: -0.283 },
      }}
      {...props}
    />
  )
}