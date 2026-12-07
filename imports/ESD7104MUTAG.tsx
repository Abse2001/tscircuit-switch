import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["pin1"],
  pin2: ["pin2"],
  pin3: ["pin3"],
  pin4: ["pin4"],
  pin5: ["pin5"],
  pin6: ["NC1"],
  pin7: ["NC2"],
  pin8: ["pin8"],
  pin9: ["NC3"],
  pin10: ["NC4"]
} as const

const pinAttributes = {} as const

export const ESD7104MUTAG = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      pinAttributes={pinAttributes}
      symbol={
        <symbol>
          <schematicpath points={[{"x":0.16,"y":-0.26},{"x":0.08,"y":-0.3},{"x":-0.08,"y":-0.3},{"x":-0.16,"y":-0.34}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.76,"y":0.44},{"x":0.68,"y":0.4},{"x":0.52,"y":0.4},{"x":0.44,"y":0.36}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.36,"y":0.44},{"x":0.28,"y":0.4},{"x":0.12,"y":0.4},{"x":0.04,"y":0.36}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.04,"y":0.44},{"x":-0.12,"y":0.4},{"x":-0.28,"y":0.4},{"x":-0.36,"y":0.36}]} strokeColor="#880000" />
          <schematicrect schX={0} schY={0} width={1.6} height={1} strokeWidth={0.02} color="#880000" />
          <schematicpath points={[{"x":0,"y":-0.36},{"x":0.2,"y":-0.36},{"x":0.2,"y":-0.5}]} strokeColor="#880000" />
          <port name="pin8" pinNumber={8} aliases={["8"]} direction="down" schX={0.2} schY={-0.7} schStemLength={0.2} />
          <port name="pin10" pinNumber={10} aliases={["NC4"]} direction="down" schX={0.6} schY={-0.7} schStemLength={0.2} />
          <port name="pin9" pinNumber={9} aliases={["NC3"]} direction="down" schX={0.4} schY={-0.7} schStemLength={0.2} />
          <port name="pin7" pinNumber={7} aliases={["NC2"]} direction="down" schX={-0.4} schY={-0.7} schStemLength={0.2} />
          <port name="pin6" pinNumber={6} aliases={["NC1"]} direction="down" schX={-0.6} schY={-0.7} schStemLength={0.2} />
          <schematicpath points={[{"x":0,"y":0},{"x":0,"y":-0.4}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.2,"y":0.2},{"x":-0.2,"y":0}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.2,"y":0.2},{"x":0.2,"y":0}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.6,"y":0.2},{"x":-0.6,"y":0},{"x":0.6,"y":0},{"x":0.6,"y":0.2}]} strokeColor="#880000" />
          <schematicpath svgPath="M -0.12 -0.1 L 0 -0.3 L 0.14 -0.1 Z" strokeColor="#880000" isFilled fillColor="#880000" />
          <port name="pin3" pinNumber={3} aliases={["3"]} direction="down" schX={0} schY={-0.7} schStemLength={0.3} />
          <schematicpath svgPath="M 0.72 0.2 L 0.6 0.4 L 0.46 0.2 Z" strokeColor="#880000" isFilled fillColor="#880000" />
          <port name="pin5" pinNumber={5} aliases={["5"]} direction="up" schX={0.6} schY={0.7} schStemLength={0.3} />
          <schematicpath svgPath="M 0.32 0.2 L 0.2 0.4 L 0.06 0.2 Z" strokeColor="#880000" isFilled fillColor="#880000" />
          <port name="pin4" pinNumber={4} aliases={["4"]} direction="up" schX={0.2} schY={0.7} schStemLength={0.3} />
          <schematicpath svgPath="M -0.08 0.2 L -0.2 0.4 L -0.34 0.2 Z" strokeColor="#880000" isFilled fillColor="#880000" />
          <port name="pin2" pinNumber={2} aliases={["2"]} direction="up" schX={-0.2} schY={0.7} schStemLength={0.3} />
          <schematicpath svgPath="M -0.48 0.2 L -0.6 0.4 L -0.74 0.2 Z" strokeColor="#880000" isFilled fillColor="#880000" />
          <schematicpath points={[{"x":-0.44,"y":0.44},{"x":-0.52,"y":0.4},{"x":-0.68,"y":0.4},{"x":-0.76,"y":0.36}]} strokeColor="#880000" />
          <port name="pin1" pinNumber={1} aliases={["1"]} direction="up" schX={-0.6} schY={0.7} schStemLength={0.3} />
          <schematictext schX={0} schY={0.922} text="{NAME}" fontSize={0.2} anchor="bottom_center" />
        </symbol>
      }
      supplierPartNumbers={{
  "jlcpcb": [
    "C2987068"
  ]
}}
      manufacturerPartNumber="ESD7104MUTAG"
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="-0.999998mm" pcbY="-0.380365mm" width="0.2199894mm" height="0.5207mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="-0.499999mm" pcbY="-0.380365mm" width="0.2199894mm" height="0.5207mm" shape="rect" />
<smtpad portHints={["pin3"]} pcbX="0mm" pcbY="-0.380365mm" width="0.3999992mm" height="0.5207mm" shape="rect" />
<smtpad portHints={["pin4"]} pcbX="0.499999mm" pcbY="-0.380365mm" width="0.2199894mm" height="0.5207mm" shape="rect" />
<smtpad portHints={["pin5"]} pcbX="0.999998mm" pcbY="-0.380365mm" width="0.2199894mm" height="0.5207mm" shape="rect" />
<smtpad portHints={["pin6"]} pcbX="0.999998mm" pcbY="0.380365mm" width="0.2199894mm" height="0.5207mm" shape="rect" />
<smtpad portHints={["pin7"]} pcbX="0.499999mm" pcbY="0.380365mm" width="0.2199894mm" height="0.5207mm" shape="rect" />
<smtpad portHints={["pin8"]} pcbX="0mm" pcbY="0.380365mm" width="0.3999992mm" height="0.5207mm" shape="rect" />
<smtpad portHints={["pin9"]} pcbX="-0.499999mm" pcbY="0.380365mm" width="0.2199894mm" height="0.5207mm" shape="rect" />
<smtpad portHints={["pin10"]} pcbX="-0.999998mm" pcbY="0.380365mm" width="0.2199894mm" height="0.5207mm" shape="rect" />
<silkscreenpath route={[{"x":-1.523898399999993,"y":-1.2697713999999962},{"x":-1.5738856000000112,"y":-1.2697713999999962}]} />
<silkscreenpath route={[{"x":-1.3968983999999836,"y":-0.888771399999996},{"x":-1.3968983999999836,"y":1.0162286000000051},{"x":1.3971015999999992,"y":1.0162286000000051},{"x":1.3971015999999992,"y":-1.0157714000000055},{"x":-1.3968983999999836,"y":-1.0157714000000055},{"x":-1.3968983999999836,"y":-0.6347714000000053}]} />
<silkscreentext text="{NAME}" pcbX="-0.075692mm" pcbY="2.003935mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-1.4998831999999993,"y":0.8907150000000001},{"x":1.500111799999999,"y":0.8907150000000001},{"x":1.500111799999999,"y":-0.8907150000000144},{"x":-1.4998831999999993,"y":-0.8907150000000144},{"x":-1.4998831999999993,"y":0.8907150000000001}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C2987068.obj?uuid=c621c5ebf1564e4cb1736da0647d163e",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C2987068.step?uuid=c621c5ebf1564e4cb1736da0647d163e",
        pcbRotationOffset: 90,
        modelOriginPosition: { x: -0.00022859999998559033, y: 0.00011430000000700602, z: 0 },
      }}
      {...props}
    />
  )
}