// @ts-nocheck
import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["FB"],
  pin2: ["COMP"],
  pin3: ["PGND"],
  pin4: ["SW2"],
  pin5: ["VOUT"],
  pin6: ["EN"],
  pin7: ["VIN"],
  pin8: ["BST"],
  pin9: ["SW1"],
  pin10: ["AGND"],
  pin11: ["VCC"]
} as const

const pinAttributes = {
  pin3: {requiresGround: true},
  pin7: {requiresPower: true},
  pin10: {requiresGround: true},
  pin11: {},
  pin2: {},
  pin6: {},
  pin8: {},
  pin9: {},
  pin1: {},
  pin5: {},
  pin4: {}
} satisfies NonNullable<ChipProps["pinAttributes"]>

export const TPS61288LRQQR = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      pinAttributes={pinAttributes}
      supplierPartNumbers={{
  "jlcpcb": [
    "C7498841"
  ]
}}
      manufacturerPartNumber="TPS61288LRQQR"
      footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="-1.4250035mm" pcbY="0.3750056mm" width="0.5500116mm" height="0.2500122mm" shape="rect" />
<smtpad portHints={["pin6"]} pcbX="1.4249781mm" pcbY="0.375031mm" width="0.5500116mm" height="0.2500122mm" shape="rect" />
<smtpad portHints={["pin8"]} pcbX="0.7499985mm" pcbY="1.175004mm" width="0.2500122mm" height="0.5500116mm" shape="rect" />
<smtpad portHints={["pin10"]} pcbX="-0.2499995mm" pcbY="1.175004mm" width="0.2500122mm" height="0.5500116mm" shape="rect" />
<smtpad portHints={["pin9"]} pcbX="0.2499995mm" pcbY="1.175004mm" width="0.2500122mm" height="0.5500116mm" shape="rect" />
<smtpad portHints={["pin11"]} pcbX="-0.7499985mm" pcbY="1.175004mm" width="0.2500122mm" height="0.5500116mm" shape="rect" />
<smtpad portHints={["pin1"]} points={[{x: "-1.7000093mm", y: "0.7499858mm"}, {x: "-1.1300079mm", y: "0.7499858mm"}, {x: "-1.1300079mm", y: "1.4499844mm"}, {x: "-1.3550011mm", y: "1.4499844mm"}, {x: "-1.3550011mm", y: "0.999998mm"}, {x: "-1.7000093mm", y: "0.999998mm"}]} shape="polygon" />
<smtpad portHints={["pin7"]} points={[{x: "1.7000093mm", y: "0.7500112mm"}, {x: "1.1300079mm", y: "0.7500112mm"}, {x: "1.1300079mm", y: "1.4500098mm"}, {x: "1.3550011mm", y: "1.4500098mm"}, {x: "1.3550011mm", y: "1.0000234mm"}, {x: "1.7000093mm", y: "1.0000234mm"}]} shape="polygon" />
<smtpad portHints={["pin3"]} points={[{x: "-1.7000093mm", y: "-0mm"}, {x: "-0.4499991mm", y: "-0mm"}, {x: "-0.4499991mm", y: "-1.4500098mm"}, {x: "-0.8499983mm", y: "-1.4500098mm"}, {x: "-0.8499983mm", y: "-0.3999992mm"}, {x: "-1.7000093mm", y: "-0.3999992mm"}]} shape="polygon" />
<smtpad portHints={["pin5"]} points={[{x: "1.6999839mm", y: "-0mm"}, {x: "0.4499737mm", y: "-0mm"}, {x: "0.4499737mm", y: "-1.4500098mm"}, {x: "0.8499475mm", y: "-1.4500098mm"}, {x: "0.8499475mm", y: "-0.3999738mm"}, {x: "1.6999839mm", y: "-0.3999738mm"}]} shape="polygon" />
<smtpad portHints={["pin4"]} pcbX="-0.0000127mm" pcbY="-0.2500122mm" width="0.3999992mm" height="0.999998mm" shape="rect" />
<silkscreenpath route={[{"x":-1.5499969000001101,"y":1.180134800000019},{"x":-1.5499969000001101,"y":1.299997400000052}]} />
<silkscreenpath route={[{"x":-1.0301351000000523,"y":-1.2999974000001657},{"x":-1.5499969000001101,"y":-1.2999974000001657},{"x":-1.5499969000001101,"y":-0.5801360000001523}]} />
<silkscreenpath route={[{"x":0.2698368999997456,"y":-1.2999974000001657},{"x":-0.26986230000011346,"y":-1.2999974000001657}]} />
<silkscreenpath route={[{"x":1.5499968999999965,"y":-0.5801106000001255},{"x":1.5499968999999965,"y":-1.2999974000001657},{"x":1.030084299999885,"y":-1.2999974000001657}]} />
<silkscreenpath route={[{"x":1.5351378999998815,"y":1.299997400000052},{"x":1.5499968999999965,"y":1.299997400000052},{"x":1.5499968999999965,"y":1.1801601999998184}]} />
<silkscreenpath route={[{"x":-1.5499969000001101,"y":1.299997400000052},{"x":-1.5351379000001089,"y":1.299997400000052}]} />
<silkscreencircle pcbX="-2.1000085mm" pcbY="0.8999982mm" radius="0.0999998mm" />
<silkscreentext text="{NAME}" pcbX="-0.2540127mm" pcbY="2.4478mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-2.459812700000157,"y":1.697799999999802},{"x":1.9517872999998644,"y":1.697799999999802},{"x":1.9517872999998644,"y":-1.697800000000143},{"x":-2.459812700000157,"y":-1.697800000000143},{"x":-2.459812700000157,"y":1.697799999999802}]} />
      </footprint>}
      
      {...props}
    />
  )
}