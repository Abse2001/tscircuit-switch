export const HandheldCarrierReconstructed = () => (<board autorouter="default" allowBlindAndBuriedVias={false} pcbStyle={{viaPadDiameter:0.45,viaHoleDiameter:0.3}} minViaHoleDiameter="0.3mm" minViaPadDiameter="0.45mm" minTraceWidth="0.1mm" minTraceToPadEdgeClearance="0.12mm" minPadEdgeToPadEdgeClearance="0.15mm" minViaHoleEdgeToViaHoleEdgeClearance="0.24mm" minPlatedHoleDrillEdgeToDrillEdgeClearance="0.45mm" minViaEdgeToPadEdgeClearance="0.15mm" width="236mm" height="96mm" outline={[{ x: -118, y: -48 }, { x: -118, y: 48 }, { x: 118, y: 48 }, { x: 118, y: -48 }, { x: -34, y: -48 }, { x: -34, y: -46 }, { x: -34.004815, y: -45.901983 }, { x: -34.019215, y: -45.80491 }, { x: -34.04306, y: -45.709715 }, { x: -34.07612, y: -45.617317 }, { x: -34.118079, y: -45.528603 }, { x: -34.16853, y: -45.44443 }, { x: -34.22699, y: -45.365607 }, { x: -34.292893, y: -45.292893 }, { x: -34.365607, y: -45.22699 }, { x: -34.44443, y: -45.16853 }, { x: -34.528603, y: -45.118079 }, { x: -34.617317, y: -45.07612 }, { x: -34.709715, y: -45.04306 }, { x: -34.80491, y: -45.019215 }, { x: -34.901983, y: -45.004815 }, { x: -35, y: -45 }, { x: -45, y: -45 }, { x: -45.098017, y: -45.004815 }, { x: -45.19509, y: -45.019215 }, { x: -45.290285, y: -45.04306 }, { x: -45.382683, y: -45.07612 }, { x: -45.471397, y: -45.118079 }, { x: -45.55557, y: -45.16853 }, { x: -45.634393, y: -45.22699 }, { x: -45.707107, y: -45.292893 }, { x: -45.77301, y: -45.365607 }, { x: -45.83147, y: -45.44443 }, { x: -45.881921, y: -45.528603 }, { x: -45.92388, y: -45.617317 }, { x: -45.95694, y: -45.709715 }, { x: -45.980785, y: -45.80491 }, { x: -45.995185, y: -45.901983 }, { x: -46, y: -46 }, { x: -46, y: -48 }]} thickness="1.6mm" layers={4} material="fr4">
    <chip name="J80" pcbX={-9.999999999999998} pcbY={39.5249989} pcbRotation="180deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C5151728.obj?uuid=6608a32dbfcf4d81b3e1999a52b55b89&cachebust_origin="} positionOffset={{ x: -1.7763568394002505e-15, y: -0.5249988999999999, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0.000025400000026820635, y: 2.6874850500000775, z: -3.3550033999999997 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["TMDS_DATA2_POS", "pin1", "1", "imported_pcb_port_1"], "pin2": ["TMDS_DATA2_Shield", "pin2", "2", "imported_pcb_port_2"], "pin3": ["TMDS_DATA2_NEG", "pin3", "3", "imported_pcb_port_3"], "pin4": ["TMDS_DATA1_POS", "pin4", "4", "imported_pcb_port_4"], "pin5": ["TMDS_DATA1_Shield", "pin5", "5", "imported_pcb_port_5"], "pin6": ["TMDS_DATA1_NEG", "pin6", "6", "imported_pcb_port_6"], "pin7": ["TMDS_DATA0_POS", "pin7", "7", "imported_pcb_port_7"], "pin8": ["TMDS_DATA0_Shield", "pin8", "8", "imported_pcb_port_8"], "pin9": ["TMDS_DATA0_NEG", "pin9", "9", "imported_pcb_port_9"], "pin10": ["TMDS_Clock_POS", "pin10", "10", "imported_pcb_port_10"], "pin11": ["TMDS_Clock_Shield", "pin11", "11", "imported_pcb_port_11"], "pin12": ["TMDS_Clock_NEG", "pin12", "12", "imported_pcb_port_12"], "pin13": ["CEC", "pin13", "13", "imported_pcb_port_13"], "pin14": ["Reserved", "pin14", "14", "imported_pcb_port_14"], "pin15": ["SCL", "pin15", "15", "imported_pcb_port_15"], "pin16": ["SDA", "pin16", "16", "imported_pcb_port_16"], "pin17": ["DDC", "CEC_GND", "pin17", "17", "imported_pcb_port_17"], "pin18": ["V5", "pin18", "18", "imported_pcb_port_18"], "pin19": ["Hot_plug_Detect", "pin19", "19", "imported_pcb_port_19"], "pin20": ["EH1", "pin20", "20", "imported_pcb_port_20"], "pin21": ["EH2", "pin21", "21", "imported_pcb_port_21"], "pin22": ["EH3", "pin22", "22", "imported_pcb_port_22"], "pin23": ["EH4", "pin23", "23", "imported_pcb_port_23"] }} footprint={<footprint>
            <platedhole portHints={["imported_pcb_port_20", "unnamed_platedhole1", "pin20"]} pcbX="-7.249922mm" pcbY="2.47994805mm" coveredWithSolderMask={false} outerHeight="3.1999936mm" outerWidth="1.3999972mm" holeHeight="2.5999948mm" holeWidth="0.7999984mm" shape="pill" pcbRotation="180deg"/>
    <platedhole portHints={["imported_pcb_port_21", "unnamed_platedhole2", "pin21"]} pcbX="-7.249922mm" pcbY="-3.47990795mm" coveredWithSolderMask={false} outerHeight="2.1999956mm" outerWidth="1.3999972mm" holeHeight="1.5999968mm" holeWidth="0.7999984mm" shape="pill" pcbRotation="180deg"/>
    <platedhole portHints={["imported_pcb_port_22", "unnamed_platedhole3", "pin22"]} pcbX="7.249922mm" pcbY="-3.47990795mm" coveredWithSolderMask={false} outerHeight="2.1999956mm" outerWidth="1.3999972mm" holeHeight="1.5999968mm" holeWidth="0.7999984mm" shape="pill" pcbRotation="180deg"/>
    <platedhole portHints={["imported_pcb_port_23", "unnamed_platedhole4", "pin23"]} pcbX="7.249922mm" pcbY="2.47994805mm" coveredWithSolderMask={false} outerHeight="3.1999936mm" outerWidth="1.3999972mm" holeHeight="2.5999948mm" holeWidth="0.7999984mm" shape="pill" pcbRotation="180deg"/>
    <smtpad portHints={["imported_pcb_port_1", "pin1"]} pcbX="4.500118mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_2", "pin2"]} pcbX="3.999992mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_3", "pin3"]} pcbX="3.499866mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_4", "pin4"]} pcbX="2.999994mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_5", "pin5"]} pcbX="2.499868mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_6", "pin6"]} pcbX="1.999996mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_7", "pin7"]} pcbX="1.49987mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_8", "pin8"]} pcbX="0.999998mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_9", "pin9"]} pcbX="0.499872mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_10", "pin10"]} pcbX="0mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_11", "pin11"]} pcbX="-0.500126mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_12", "pin12"]} pcbX="-0.999998mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_13", "pin13"]} pcbX="-1.500124mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_14", "pin14"]} pcbX="-1.999996mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_15", "pin15"]} pcbX="-2.500122mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_16", "pin16"]} pcbX="-2.999994mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_17", "pin17"]} pcbX="-3.50012mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_18", "pin18"]} pcbX="-3.999992mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_19", "pin19"]} pcbX="-4.500118mm" pcbY="3.25490205mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="2.6500074mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 3.88414260000002, "y": -3.096469550000066 }, { "x": 1.854174599999853, "y": -3.096469550000066 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 4.024096600000009, "y": -4.3065255500000745 }, { "x": 1.7640045999999092, "y": -4.3065255500000745 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.1061445999998814, "y": -6.982923550000024 }, { "x": 1.4561565999999875, "y": -1.2399835500000478 }, { "x": 4.339310599999978, "y": -1.2511595500001391 }, { "x": 4.834356600000094, "y": -6.9862255500001 }, { "x": 4.325594600000047, "y": -6.982415550000056 }, { "x": 3.815308599999982, "y": -2.442165550000041 }, { "x": 3.7401245999999464, "y": -1.7639855500000436 }, { "x": 1.990318600000025, "y": -1.774653550000167 }, { "x": 1.5163546000000014, "y": -6.552901550000129 }, { "x": 1.486382599999958, "y": -6.982923550000024 }, { "x": 1.1061445999998814, "y": -6.982923550000024 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.225903600000036, "y": -4.3065255500000745 }, { "x": -4.485995600000023, "y": -4.3065255500000745 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -5.1438556000001645, "y": -6.982923550000024 }, { "x": -4.7938436000000575, "y": -1.2399835500000478 }, { "x": -1.910689600000067, "y": -1.2511595500001391 }, { "x": -1.415643600000065, "y": -6.9862255500001 }, { "x": -1.9244055999999983, "y": -6.982415550000056 }, { "x": -2.434691600000063, "y": -2.442165550000041 }, { "x": -2.509875599999985, "y": -1.7639855500000436 }, { "x": -4.25968160000002, "y": -1.774653550000167 }, { "x": -4.733645600000044, "y": -6.552901550000129 }, { "x": -4.763617599999974, "y": -6.982923550000024 }, { "x": -5.1438556000001645, "y": -6.982923550000024 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.365857600000025, "y": -3.096469550000066 }, { "x": -4.395825599999965, "y": -3.096469550000066 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -6.318885000000136, "y": 3.5200018499998436 }, { "x": -4.881143400000041, "y": 3.5200018499998436 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 7.499984999999928, "y": -8.079974950000079 }, { "x": -7.500035799999976, "y": -8.079974950000079 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 4.881168800000069, "y": 3.5200018499998436 }, { "x": 6.318834200000083, "y": 3.5200018499998436 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -7.500035799999976, "y": -2.1831617500000817 }, { "x": -7.500035799999976, "y": 0.6831520499999755 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -7.500035799999976, "y": -8.079974950000079 }, { "x": -7.500035799999977, "y": -4.776857350000128 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 7.499984999999924, "y": -2.1831617500000817 }, { "x": 7.499984999999924, "y": 0.6831520499999755 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 7.499984999999928, "y": -8.079974950000079 }, { "x": 7.499984999999928, "y": -4.776857350000128 }]} strokeWidth={0.1}/>
    <silkscreenrect pcbX={-3.250056999999999} pcbY={0.26265504999999933} width={2.500122} height={1.249934} layer="top" strokeWidth={0.254} filled={false}/>
    <silkscreenrect pcbX={2.749931000000002} pcbY={0.26265504999999933} width={2.500122} height={1.249934} layer="top" strokeWidth={0.254} filled={false}/>
    <fabricationnotepath route={[{ "x": -5.999988000000029, "y": -7.6125133500001 }, { "x": -5.999988000000029, "y": -0.11250295000014887 }, { "x": -4.999990000000024, "y": -0.11250295000014887 }, { "x": -4.999990000000024, "y": -7.6125133500001 }, { "x": -5.999988000000029, "y": -7.6125133500001 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 5.999988000000032, "y": -7.6125133500001 }, { "x": 5.999988000000032, "y": -0.11250295000014887 }, { "x": 4.999989999999913, "y": -0.11250295000014887 }, { "x": 4.999989999999913, "y": -7.6125133500001 }, { "x": 5.999988000000032, "y": -7.6125133500001 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -4.999990000000024, "y": -0.11250295000014887 }, { "x": 4.999989999999913, "y": -0.11250295000014887 }, { "x": 4.999989999999913, "y": -1.1125009500000402 }, { "x": -4.9999900000000235, "y": -1.1125009500000402 }, { "x": -4.999990000000024, "y": -0.11250295000014887 }]} strokeWidth={0}/>
    <silkscreentext pcbX={0} pcbY={5.573416049999999} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="180deg" layer="top" text="J80"/>
    <courtyardoutline outline={[{ "x": -8.199920600000041, "y": 4.829905749999952 }, { "x": 8.199920600000041, "y": 4.829905749999952 }, { "x": 8.199920600000045, "y": -8.337467950000146 }, { "x": -8.199920600000041, "y": -8.337467950000146 }, { "x": -8.199920600000041, "y": 4.829905749999952 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"HDMI-A-19F-S-D"} supplierPartNumbers={{ "jlcpcb": ["C5151728"] }} pinAttributes={{ "pin14": { "doNotConnect": true } }}/>
    <chip name="J90" pcbX={20} pcbY={42.624999100000004} pcbRotation="180deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C165948.obj?uuid=617b05f9bba7410b96c001093d8189e4&cachebust_origin="} positionOffset={{ x: 0, y: -0.42499910000000085, z: 0 }} rotationOffset={{ x: 0, y: 0, z: -180 }} modelOriginPosition={{ x: 0, y: -2.7500289000000517, z: 0.000010999999999872223 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["EH2", "pin1", "1", "imported_pcb_port_24"], "pin2": ["EH1", "pin2", "2", "imported_pcb_port_25"], "pin3": ["EH4", "pin3", "3", "imported_pcb_port_26"], "pin4": ["EH3", "pin4", "4", "imported_pcb_port_27"], "pin5": ["SBU2", "B8", "pin5", "5", "imported_pcb_port_28"], "pin6": ["CC1", "A5", "pin6", "6", "imported_pcb_port_29"], "pin7": ["DN2", "B7", "pin7", "7", "imported_pcb_port_30"], "pin8": ["DP1", "A6", "pin8", "8", "imported_pcb_port_31"], "pin9": ["DN1", "A7", "pin9", "9", "imported_pcb_port_32"], "pin10": ["DP2", "B6", "pin10", "10", "imported_pcb_port_33"], "pin11": ["SBU1", "A8", "pin11", "11", "imported_pcb_port_34"], "pin12": ["CC2", "B5", "pin12", "12", "imported_pcb_port_35"], "pin13": ["GND1", "A1B12", "pin13", "13", "imported_pcb_port_36"], "pin14": ["GND2", "B1A12", "pin14", "14", "imported_pcb_port_37"], "pin15": ["VBUS1", "B4A9", "pin15", "15", "imported_pcb_port_38"], "pin16": ["VBUS2", "A4B9", "pin16", "16", "imported_pcb_port_39"] }} footprint={<footprint>
            <hole pcbX="-2.899918mm" pcbY="1.3305663mm" diameter="0.5999988mm"/>
    <hole pcbX="2.899918mm" pcbY="1.3305663mm" diameter="0.5999988mm"/>
    <platedhole portHints={["imported_pcb_port_25", "unnamed_platedhole5", "pin2"]} pcbX="4.325112mm" pcbY="-2.3491317mm" coveredWithSolderMask={false} outerHeight="1.7999964mm" outerWidth="1.1999976mm" holeHeight="1.1999976mm" holeWidth="0.7999984mm" shape="pill" pcbRotation="0deg"/>
    <platedhole portHints={["imported_pcb_port_24", "unnamed_platedhole6", "pin1"]} pcbX="4.325112mm" pcbY="1.8306923mm" coveredWithSolderMask={false} outerHeight="1.999996mm" outerWidth="1.1999976mm" holeHeight="1.499997mm" holeWidth="0.7999984mm" shape="pill" pcbRotation="0deg"/>
    <platedhole portHints={["imported_pcb_port_27", "unnamed_platedhole7", "pin4"]} pcbX="-4.325112mm" pcbY="1.8306923mm" coveredWithSolderMask={false} outerHeight="1.999996mm" outerWidth="1.1999976mm" holeHeight="1.499997mm" holeWidth="0.7999984mm" shape="pill" pcbRotation="0deg"/>
    <platedhole portHints={["imported_pcb_port_26", "unnamed_platedhole8", "pin3"]} pcbX="-4.325112mm" pcbY="-2.3491317mm" coveredWithSolderMask={false} outerHeight="1.7999964mm" outerWidth="1.1999976mm" holeHeight="1.1999976mm" holeWidth="0.7999984mm" shape="pill" pcbRotation="0deg"/>
    <smtpad portHints={["imported_pcb_port_28", "pin5"]} pcbX="-1.75006mm" pcbY="2.5990423mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.2999974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_29", "pin6"]} pcbX="-1.249934mm" pcbY="2.5990423mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.2999974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_30", "pin7"]} pcbX="-0.750062mm" pcbY="2.5990423mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.2999974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_31", "pin8"]} pcbX="-0.249936mm" pcbY="2.5990423mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.2999974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_32", "pin9"]} pcbX="0.249936mm" pcbY="2.5990423mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.2999974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_33", "pin10"]} pcbX="0.750062mm" pcbY="2.5990423mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.2999974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_34", "pin11"]} pcbX="1.24968mm" pcbY="2.5990423mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.2999974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_35", "pin12"]} pcbX="1.75006mm" pcbY="2.5990423mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.2999974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_36", "pin13"]} layer="top" coveredWithSolderMask={false} shape="polygon" points={[{ "x": -2.8999688, "y": 1.949107099999999 }, { "x": -2.8999688, "y": 3.2491299 }, { "x": -2.8999688, "y": 3.2491299 }, { "x": -3.1999682000000007, "y": 3.2491299 }, { "x": -3.1999682000000007, "y": 3.2491299 }, { "x": -3.1999682000000007, "y": 3.2489775000000023 }, { "x": -3.1999682000000007, "y": 3.2489775000000023 }, { "x": -3.4999421999999996, "y": 3.2489775000000023 }, { "x": -3.4999421999999996, "y": 3.2489775000000023 }, { "x": -3.4999421999999996, "y": 1.9489547000000016 }, { "x": -3.4999421999999996, "y": 1.9489547000000016 }, { "x": -3.1999427999999988, "y": 1.9489547000000016 }, { "x": -3.1999427999999988, "y": 1.9489547000000016 }, { "x": -3.1999427999999988, "y": 1.949107099999999 }, { "x": -3.1999427999999988, "y": 1.949107099999999 }, { "x": -2.8999688, "y": 1.949107099999999 }]}/>
    <smtpad portHints={["imported_pcb_port_37", "pin14"]} layer="top" coveredWithSolderMask={false} shape="polygon" points={[{ "x": 2.899994200000002, "y": 3.2491299 }, { "x": 2.899994200000002, "y": 1.949157900000003 }, { "x": 2.899994200000002, "y": 1.949157900000003 }, { "x": 3.199993599999999, "y": 1.949157900000003 }, { "x": 3.199993599999999, "y": 1.949157900000003 }, { "x": 3.200019000000001, "y": 1.949157900000003 }, { "x": 3.200019000000001, "y": 1.949157900000003 }, { "x": 3.500018400000002, "y": 1.949157900000003 }, { "x": 3.500018400000002, "y": 1.949157900000003 }, { "x": 3.500018400000002, "y": 3.2491299 }, { "x": 3.500018400000002, "y": 3.2491299 }, { "x": 3.200019000000001, "y": 3.2491299 }, { "x": 3.200019000000001, "y": 3.2491299 }, { "x": 3.199993599999999, "y": 3.2491299 }, { "x": 3.199993599999999, "y": 3.2491299 }, { "x": 2.899994200000002, "y": 3.2491299 }]}/>
    <smtpad portHints={["imported_pcb_port_38", "pin15"]} layer="top" coveredWithSolderMask={false} shape="polygon" points={[{ "x": 2.7001723999999996, "y": 1.949157900000003 }, { "x": 2.7001723999999996, "y": 3.2491299 }, { "x": 2.7001723999999996, "y": 3.2491299 }, { "x": 2.4001730000000023, "y": 3.2491299 }, { "x": 2.4001730000000023, "y": 3.2491299 }, { "x": 2.4001476000000004, "y": 3.2491299 }, { "x": 2.4001476000000004, "y": 3.2491299 }, { "x": 2.1001481999999996, "y": 3.2491299 }, { "x": 2.1001481999999996, "y": 3.2491299 }, { "x": 2.1001481999999996, "y": 1.949157900000003 }, { "x": 2.1001481999999996, "y": 1.949157900000003 }, { "x": 2.4001476000000004, "y": 1.949157900000003 }, { "x": 2.4001476000000004, "y": 1.949157900000003 }, { "x": 2.400172999999999, "y": 1.949157900000003 }, { "x": 2.400172999999999, "y": 1.949157900000003 }, { "x": 2.7001723999999996, "y": 1.949157900000003 }]}/>
    <smtpad portHints={["imported_pcb_port_39", "pin16"]} layer="top" coveredWithSolderMask={false} shape="polygon" points={[{ "x": -2.0999704, "y": 1.9490054999999984 }, { "x": -2.0999704, "y": 3.2489775000000023 }, { "x": -2.0999704, "y": 3.2489775000000023 }, { "x": -2.3999951999999993, "y": 3.2489775000000023 }, { "x": -2.3999951999999993, "y": 3.2489775000000023 }, { "x": -2.3999951999999993, "y": 3.248952100000004 }, { "x": -2.3999951999999993, "y": 3.248952100000004 }, { "x": -2.6999438, "y": 3.248952100000004 }, { "x": -2.6999438, "y": 3.248952100000004 }, { "x": -2.6999438, "y": 1.9489801 }, { "x": -2.6999438, "y": 1.9489801 }, { "x": -2.3999190000000006, "y": 1.9489801 }, { "x": -2.3999190000000006, "y": 1.9489801 }, { "x": -2.3999190000000006, "y": 1.9490054999999984 }, { "x": -2.3999190000000006, "y": 1.9490054999999984 }, { "x": -2.0999704, "y": 1.9490054999999984 }]}/>
    <silkscreenpath route={[{ "x": -4.468977600000013, "y": -1.2507594999999938 }, { "x": -4.4689776000000165, "y": 0.612152699999875 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 4.471009600000118, "y": -4.969141700000058 }, { "x": -4.468977600000013, "y": -4.969141700000058 }, { "x": -4.468977600000013, "y": -3.4878391000000093 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 4.471009600000118, "y": -1.2511151000000282 }, { "x": 4.471009600000118, "y": 0.6125083000000231 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 4.471009600000118, "y": -4.969141700000058 }, { "x": 4.471009600000118, "y": -3.4874835000002022 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.0027940000000015175} pcbY={4.253600300000002} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="180deg" layer="top" text="J90"/>
    <courtyardoutline outline={[{ "x": -5.17511079999997, "y": 3.4991298999999216 }, { "x": 5.175110799999972, "y": 3.4991298999999216 }, { "x": 5.175110799999972, "y": -5.175021899999969 }, { "x": -5.175110799999967, "y": -5.175021899999969 }, { "x": -5.17511079999997, "y": 3.4991298999999216 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"TYPE-C-31-M-12"} supplierPartNumbers={{ "jlcpcb": ["C165948"] }} pinAttributes={{ "pin5": { "doNotConnect": true }, "pin7": { "doNotConnect": true }, "pin8": { "doNotConnect": true }, "pin9": { "doNotConnect": true }, "pin10": { "doNotConnect": true }, "pin11": { "doNotConnect": true } }}/>
    <chip name="J30" pcbX={-72.5} pcbY={-18} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_40"], "pin2": ["pin2", "2", "imported_pcb_port_41"], "pin3": ["pin3", "3", "imported_pcb_port_42"], "pin4": ["pin4", "4", "imported_pcb_port_43"], "pin5": ["pin5", "5", "imported_pcb_port_44"], "pin6": ["pin6", "6", "imported_pcb_port_45"], "pin7": ["pin7", "7", "imported_pcb_port_46"], "pin8": ["pin8", "8", "imported_pcb_port_47"], "pin9": ["pin9", "9", "imported_pcb_port_48"], "pin10": ["pin10", "10", "imported_pcb_port_49"], "pin11": ["pin11", "11", "imported_pcb_port_50"], "pin12": ["pin12", "12", "imported_pcb_port_51"], "pin13": ["pin13", "13", "imported_pcb_port_52"], "pin14": ["pin14", "14", "imported_pcb_port_53"], "pin15": ["pin15", "15", "imported_pcb_port_54"], "pin16": ["pin16", "16", "imported_pcb_port_55"], "pin17": ["pin17", "17", "imported_pcb_port_56"], "pin18": ["pin18", "18", "imported_pcb_port_57"], "pin19": ["pin19", "19", "imported_pcb_port_58"], "pin20": ["pin20", "20", "imported_pcb_port_59"], "pin21": ["pin21", "21", "imported_pcb_port_60"], "pin22": ["pin22", "22", "imported_pcb_port_61"], "pin23": ["pin23", "23", "imported_pcb_port_62"], "pin24": ["pin24", "24", "imported_pcb_port_63"], "pin25": ["pin25", "25", "imported_pcb_port_64"], "pin26": ["pin26", "26", "imported_pcb_port_65"], "pin27": ["pin27", "27", "imported_pcb_port_66"], "pin28": ["pin28", "28", "imported_pcb_port_67"], "pin29": ["pin29", "29", "imported_pcb_port_68"], "pin30": ["pin30", "30", "imported_pcb_port_69"], "pin31": ["pin31", "31", "imported_pcb_port_70"], "pin32": ["pin32", "32", "imported_pcb_port_71"], "pin33": ["pin33", "33", "imported_pcb_port_72"], "pin34": ["pin34", "34", "imported_pcb_port_73"], "pin35": ["pin35", "35", "imported_pcb_port_74"], "pin36": ["pin36", "36", "imported_pcb_port_75"], "pin37": ["pin37", "37", "imported_pcb_port_76"], "pin38": ["pin38", "38", "imported_pcb_port_77"], "pin39": ["pin39", "39", "imported_pcb_port_78"], "pin40": ["pin40", "40", "imported_pcb_port_79"], "pin41": ["pin41", "41", "imported_pcb_port_80"], "pin42": ["pin42", "42", "imported_pcb_port_81"], "pin43": ["pin43", "43", "imported_pcb_port_82"], "pin44": ["pin44", "44", "imported_pcb_port_83"], "pin45": ["pin45", "45", "imported_pcb_port_84"], "pin46": ["pin46", "46", "imported_pcb_port_85"], "pin47": ["pin47", "47", "imported_pcb_port_86"], "pin48": ["pin48", "48", "imported_pcb_port_87"], "pin49": ["pin49", "49", "imported_pcb_port_88"], "pin50": ["pin50", "50", "imported_pcb_port_89"], "pin51": ["pin51", "51", "imported_pcb_port_90"], "pin52": ["pin52", "52", "imported_pcb_port_91"], "pin53": ["pin53", "53", "imported_pcb_port_92"], "pin54": ["pin54", "54", "imported_pcb_port_93"], "pin55": ["pin55", "55", "imported_pcb_port_94"], "pin56": ["pin56", "56", "imported_pcb_port_95"], "pin57": ["pin57", "57", "imported_pcb_port_96"], "pin58": ["pin58", "58", "imported_pcb_port_97"], "pin67": ["pin67", "67", "imported_pcb_port_98"], "pin68": ["pin68", "68", "imported_pcb_port_99"], "pin69": ["pin69", "69", "imported_pcb_port_100"], "pin70": ["pin70", "70", "imported_pcb_port_101"], "pin71": ["pin71", "71", "imported_pcb_port_102"], "pin72": ["pin72", "72", "imported_pcb_port_103"], "pin73": ["pin73", "73", "imported_pcb_port_104"], "pin74": ["pin74", "74", "imported_pcb_port_105"], "pin75": ["pin75", "75", "imported_pcb_port_106"] }} footprint={<footprint>
            <hole pcbX="9.8749866mm" pcbY="-1.500124mm" diameter="1.5999968mm"/>
    <hole pcbX="-10.1249734mm" pcbY="-1.500124mm" diameter="1.1000232mm"/>
    <smtpad portHints={["imported_pcb_port_40", "pin1"]} pcbX="-9.3749114mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_41", "pin2"]} pcbX="-9.1249754mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_42", "pin3"]} pcbX="-8.8750394mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_43", "pin4"]} pcbX="-8.6248494mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_44", "pin5"]} pcbX="-8.3749134mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_45", "pin6"]} pcbX="-8.1249774mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_46", "pin7"]} pcbX="-7.8750414mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_47", "pin8"]} pcbX="-7.6248514mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_48", "pin9"]} pcbX="-7.3749154mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_49", "pin10"]} pcbX="-7.1249794mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_50", "pin11"]} pcbX="-6.8750434mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_51", "pin12"]} pcbX="-6.6248534mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_52", "pin13"]} pcbX="-6.3749174mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_53", "pin14"]} pcbX="-6.1249814mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_54", "pin15"]} pcbX="-5.8750454mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_55", "pin16"]} pcbX="-5.6248554mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_56", "pin17"]} pcbX="-5.3749194mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_57", "pin18"]} pcbX="-5.1249834mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_58", "pin19"]} pcbX="-4.8750474mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_59", "pin20"]} pcbX="-4.6248574mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_60", "pin21"]} pcbX="-4.3749214mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_61", "pin22"]} pcbX="-4.1249854mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_62", "pin23"]} pcbX="-3.8750494mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_63", "pin24"]} pcbX="-3.6248594mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_64", "pin25"]} pcbX="-3.3749234mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_65", "pin26"]} pcbX="-3.1249874mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_66", "pin27"]} pcbX="-2.8750514mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_67", "pin28"]} pcbX="-2.6248614mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_68", "pin29"]} pcbX="-2.3749254mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_69", "pin30"]} pcbX="-2.1249894mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_70", "pin31"]} pcbX="-1.8750534mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_71", "pin32"]} pcbX="-1.6248634mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_72", "pin33"]} pcbX="-1.3749274mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_73", "pin34"]} pcbX="-1.1249914mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_74", "pin35"]} pcbX="-0.8750554mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_75", "pin36"]} pcbX="-0.6248654mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_76", "pin37"]} pcbX="-0.3749294mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_77", "pin38"]} pcbX="-0.1249934mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_78", "pin39"]} pcbX="0.1249426mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_79", "pin40"]} pcbX="0.3751326mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_80", "pin41"]} pcbX="0.6250686mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_81", "pin42"]} pcbX="0.8750046mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_82", "pin43"]} pcbX="1.1249406mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_83", "pin44"]} pcbX="1.3751306mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_84", "pin45"]} pcbX="1.6250666mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_85", "pin46"]} pcbX="1.8750026mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_86", "pin47"]} pcbX="2.1249386mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_87", "pin48"]} pcbX="2.3751286mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_88", "pin49"]} pcbX="2.6250646mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_89", "pin50"]} pcbX="2.8750006mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_90", "pin51"]} pcbX="3.1249366mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_91", "pin52"]} pcbX="3.3751266mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_92", "pin53"]} pcbX="3.6250626mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_93", "pin54"]} pcbX="3.8749986mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_94", "pin55"]} pcbX="4.1249346mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_95", "pin56"]} pcbX="4.3751246mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_96", "pin57"]} pcbX="4.6250606mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_97", "pin58"]} pcbX="4.8749966mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_98", "pin67"]} pcbX="7.1249286mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_99", "pin68"]} pcbX="7.3751186mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_100", "pin69"]} pcbX="7.6250546mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_101", "pin70"]} pcbX="7.8749906mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_102", "pin71"]} pcbX="8.1249266mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_103", "pin72"]} pcbX="8.3751166mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_104", "pin73"]} pcbX="8.6250526mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_105", "pin74"]} pcbX="8.8749886mm" pcbY="-3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_106", "pin75"]} pcbX="9.1249246mm" pcbY="3.774948mm" layer="top" coveredWithSolderMask={false} width="0.2999994mm" height="1.5500096mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 9.781006600000183, "y": 3.42899999999986 }, { "x": 10.797006600000032, "y": 3.42899999999986 }, { "x": 10.797006600000032, "y": 1.3938249999999925 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -11.046967999999993, "y": 1.3938249999999925 }, { "x": -11.046967999999993, "y": 3.42899999999986 }, { "x": -9.75613999999996, "y": 3.42899999999986 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 5.006187600000089, "y": 3.399967800000013 }, { "x": 6.743877800000064, "y": 3.399967800000013 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -9.506102399999918, "y": -3.302076199999874 }, { "x": -11.046967999999993, "y": -3.302076199999874 }, { "x": -11.046967999999993, "y": 1.3938249999999925 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 6.993915400000105, "y": -3.302076199999874 }, { "x": 5.2561743999999635, "y": -3.302076199999874 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 10.797031999999945, "y": -1.864461600000027 }, { "x": 10.797031999999945, "y": -3.302076199999874 }, { "x": 9.256166399999984, "y": -3.302076199999874 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 10.797031999999945, "y": 1.3938249999999925 }, { "x": 10.797031999999945, "y": -1.1357610000000022 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -9.268967999999973, "y": 2.4129491999999573 }, { "x": -9.77696800000001, "y": 1.904949199999919 }, { "x": -8.760967999999934, "y": 1.904949199999919 }, { "x": -9.268967999999973, "y": 2.4129491999999573 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.0863853999999975} pcbY={5.5493939999999995} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="J30"/>
    <courtyardoutline outline={[{ "x": -11.334585400000037, "y": 4.799394000000007 }, { "x": 11.16181460000007, "y": 4.799394000000007 }, { "x": 11.16181460000007, "y": -4.793806000000018 }, { "x": -11.334585400000037, "y": -4.793806000000018 }, { "x": -11.334585400000037, "y": 4.799394000000007 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"APCI0146-P001A"} supplierPartNumbers={{ "jlcpcb": ["C841645"] }} pinAttributes={{ "pin5": { "doNotConnect": true }, "pin6": { "doNotConnect": true }, "pin7": { "doNotConnect": true }, "pin8": { "doNotConnect": true }, "pin10": { "doNotConnect": true }, "pin11": { "doNotConnect": true }, "pin13": { "doNotConnect": true }, "pin17": { "doNotConnect": true }, "pin19": { "doNotConnect": true }, "pin20": { "doNotConnect": true }, "pin22": { "doNotConnect": true }, "pin23": { "doNotConnect": true }, "pin24": { "doNotConnect": true }, "pin25": { "doNotConnect": true }, "pin26": { "doNotConnect": true }, "pin28": { "doNotConnect": true }, "pin29": { "doNotConnect": true }, "pin30": { "doNotConnect": true }, "pin31": { "doNotConnect": true }, "pin32": { "doNotConnect": true }, "pin34": { "doNotConnect": true }, "pin35": { "doNotConnect": true }, "pin36": { "doNotConnect": true }, "pin37": { "doNotConnect": true }, "pin38": { "doNotConnect": true }, "pin40": { "doNotConnect": true }, "pin42": { "doNotConnect": true }, "pin44": { "doNotConnect": true }, "pin46": { "doNotConnect": true }, "pin48": { "doNotConnect": true }, "pin54": { "doNotConnect": true }, "pin56": { "doNotConnect": true }, "pin58": { "doNotConnect": true }, "pin67": { "doNotConnect": true }, "pin68": { "doNotConnect": true } }}/>
    <chip name="J140" pcbX={-75} pcbY={38} pcbRotation="180deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C7529389.obj?uuid=f69b923474864351bcbfbb345335a481&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0.000038099999983387534, y: 1.7659731000001102, z: -1.9000012000000002 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["DAT2", "pin1", "1", "imported_pcb_port_107"], "pin2": ["CD2", "DAT3", "pin2", "2", "imported_pcb_port_108"], "pin3": ["CMD", "pin3", "3", "imported_pcb_port_109"], "pin4": ["VDD", "pin4", "4", "imported_pcb_port_110"], "pin5": ["CLK", "pin5", "5", "imported_pcb_port_111"], "pin6": ["VSS", "pin6", "6", "imported_pcb_port_112"], "pin7": ["DAT0", "pin7", "7", "imported_pcb_port_113"], "pin8": ["DAT1", "pin8", "8", "imported_pcb_port_114"], "pin9": ["CD1", "pin9", "9", "imported_pcb_port_115"], "pin10": ["GND4", "pin10", "10", "imported_pcb_port_116"], "pin11": ["GND3", "pin11", "11", "imported_pcb_port_117"], "pin12": ["GND2", "pin12", "12", "imported_pcb_port_118"], "pin13": ["GND1", "pin13", "13", "imported_pcb_port_119"] }} footprint={<footprint>
            <hole pcbX="3.050032mm" pcbY="-5.2999513mm" diameter="0.999998mm"/>
    <hole pcbX="-4.93014mm" pcbY="-5.2999513mm" diameter="0.999998mm"/>
    <smtpad portHints={["imported_pcb_port_119", "pin13"]} pcbX="6.849872mm" pcbY="4.7000287mm" layer="top" coveredWithSolderMask={false} width="1.5999968mm" height="1.3999972mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_118", "pin12"]} pcbX="7.750048mm" pcbY="-4.8999013mm" layer="top" coveredWithSolderMask={false} width="1.1999976mm" height="2.1999956mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_117", "pin11"]} pcbX="-7.750048mm" pcbY="-4.8999013mm" layer="top" coveredWithSolderMask={false} width="1.1999976mm" height="2.1999956mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_116", "pin10"]} pcbX="-7.747mm" pcbY="4.7000287mm" layer="top" coveredWithSolderMask={false} width="1.1999976mm" height="1.3999972mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_115", "pin9"]} pcbX="-6.550152mm" pcbY="5.1999007mm" layer="top" coveredWithSolderMask={false} width="0.6999986mm" height="1.5999968mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_114", "pin8"]} pcbX="-5.450078mm" pcbY="5.1999007mm" layer="top" coveredWithSolderMask={false} width="0.6999986mm" height="1.5999968mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_113", "pin7"]} pcbX="-4.350004mm" pcbY="5.1999007mm" layer="top" coveredWithSolderMask={false} width="0.6999986mm" height="1.5999968mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_112", "pin6"]} pcbX="-3.250184mm" pcbY="5.1999007mm" layer="top" coveredWithSolderMask={false} width="0.6999986mm" height="1.5999968mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_111", "pin5"]} pcbX="-2.15011mm" pcbY="5.1999007mm" layer="top" coveredWithSolderMask={false} width="0.6999986mm" height="1.5999968mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_110", "pin4"]} pcbX="-1.050036mm" pcbY="5.1999007mm" layer="top" coveredWithSolderMask={false} width="0.6999986mm" height="1.5999968mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_109", "pin3"]} pcbX="0.050038mm" pcbY="5.1999007mm" layer="top" coveredWithSolderMask={false} width="0.6999986mm" height="1.5999968mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_108", "pin2"]} pcbX="1.149858mm" pcbY="5.1999007mm" layer="top" coveredWithSolderMask={false} width="0.6999986mm" height="1.5999968mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_107", "pin1"]} pcbX="2.249932mm" pcbY="5.1999007mm" layer="top" coveredWithSolderMask={false} width="0.6999986mm" height="1.5999968mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 5.825236000000018, "y": 5.45402769999987 }, { "x": 2.8310840000000326, "y": 5.45402769999987 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 8.127923800000076, "y": -3.5688397000000123 }, { "x": 8.127923800000076, "y": 5.45402769999987 }, { "x": 7.874558800000045, "y": 5.45402769999987 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -8.12807620000001, "y": -6.231115300000056 }, { "x": -8.12807620000001, "y": -9.531972300000007 }, { "x": 8.127923800000076, "y": -9.531972300000007 }, { "x": 8.127923800000076, "y": -6.231115300000056 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -8.12807620000001, "y": 2.9687900999999783 }, { "x": -8.12807620000001, "y": -3.5688397000000123 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.015748000000002094} pcbY={7.008128700000004} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="180deg" layer="top" text="J140"/>
    <courtyardoutline outline={[{ "x": -8.600046799999973, "y": 6.249899099999993 }, { "x": 8.600046799999973, "y": 6.249899099999997 }, { "x": 8.600046799999973, "y": -8.8509607000002 }, { "x": -8.600046799999973, "y": -8.8509607000002 }, { "x": -8.600046799999973, "y": 6.249899099999993 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"TF-CARD H1.8"} supplierPartNumbers={{ "jlcpcb": ["C7529389"] }} pinAttributes={{ "pin4": { "requiresPower": true }, "pin6": { "requiresGround": true }, "pin10": { "requiresGround": true }, "pin11": { "requiresGround": true }, "pin12": { "requiresGround": true }, "pin13": { "requiresGround": true } }}/>
    <chip name="J70" pcbX={-88} pcbY={-30} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C495537.obj?uuid=8e2208379af446bdb2b8a6441e558cfd&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0.3500063500000351, z: -0.05 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["SPEAKER_POS", "pin1", "1", "imported_pcb_port_120"], "pin2": ["SPEAKER_NEG", "pin2", "2", "imported_pcb_port_121"], "pin3": ["HOLD_DOWN_1", "pin3", "3", "imported_pcb_port_122"], "pin4": ["HOLD_DOWN_2", "pin4", "4", "imported_pcb_port_123"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_120", "pin1"]} pcbX="0.499999mm" pcbY="1.17507385mm" layer="top" coveredWithSolderMask={false} width="0.5999988mm" height="1.499997mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_121", "pin2"]} pcbX="-0.499999mm" pcbY="1.17507385mm" layer="top" coveredWithSolderMask={false} width="0.5999988mm" height="1.499997mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_123", "pin4"]} pcbX="1.799971mm" pcbY="-1.02482015mm" layer="top" coveredWithSolderMask={false} width="1.1999976mm" height="1.7999964mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_122", "pin3"]} pcbX="-1.799971mm" pcbY="-1.02507415mm" layer="top" coveredWithSolderMask={false} width="1.1999976mm" height="1.7999964mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.9687814000001254, "y": -1.7750599499998998 }, { "x": 0.9688321999999516, "y": -1.7750599499998998 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.0312653999999384, "y": 1.2750736499999675 }, { "x": 2.099995799999988, "y": 1.2750736499999675 }, { "x": 2.099995799999988, "y": 0.10634345000016765 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0310114000000112, "y": 1.2750736499999675 }, { "x": -2.1999955999999656, "y": 1.2750736499999675 }, { "x": -2.1999955999999656, "y": 0.10619105000012041 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": 0.19999960000006922, "y": -1.3249211499999092 }, { "x": 0.7999730000000227, "y": -1.3248449499999424 }, { "x": 0.49999899999988884, "y": -0.4249229499999956 }, { "x": 0.19999960000006922, "y": -1.3249211499999092 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.008509000000003653} pcbY={2.935549850000001} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="J70"/>
    <courtyardoutline outline={[{ "x": -2.649969800000008, "y": 2.1750723500000504 }, { "x": 2.6499697999998943, "y": 2.1750723500000504 }, { "x": 2.6499697999998943, "y": -2.1750723500000504 }, { "x": -2.649969800000008, "y": -2.1750723500000504 }, { "x": -2.649969800000008, "y": 2.1750723500000504 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"BM02B-SRSS-TBT(LF)(SN)"} supplierPartNumbers={{ "jlcpcb": ["C495537"] }} pinAttributes={{ "pin3": { "doNotConnect": true }, "pin4": { "doNotConnect": true } }}/>
    <chip name="J71" pcbX={88} pcbY={-30} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C495537.obj?uuid=8e2208379af446bdb2b8a6441e558cfd&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0.3500063500000351, z: -0.05 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["SPEAKER_POS", "pin1", "1", "imported_pcb_port_124"], "pin2": ["SPEAKER_NEG", "pin2", "2", "imported_pcb_port_125"], "pin3": ["HOLD_DOWN_1", "pin3", "3", "imported_pcb_port_126"], "pin4": ["HOLD_DOWN_2", "pin4", "4", "imported_pcb_port_127"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_124", "pin1"]} pcbX="0.499999mm" pcbY="1.17507385mm" layer="top" coveredWithSolderMask={false} width="0.5999988mm" height="1.499997mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_125", "pin2"]} pcbX="-0.499999mm" pcbY="1.17507385mm" layer="top" coveredWithSolderMask={false} width="0.5999988mm" height="1.499997mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_127", "pin4"]} pcbX="1.799971mm" pcbY="-1.02482015mm" layer="top" coveredWithSolderMask={false} width="1.1999976mm" height="1.7999964mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_126", "pin3"]} pcbX="-1.799971mm" pcbY="-1.02507415mm" layer="top" coveredWithSolderMask={false} width="1.1999976mm" height="1.7999964mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.9687814000001254, "y": -1.7750599499998998 }, { "x": 0.9688321999999516, "y": -1.7750599499998998 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.0312653999999384, "y": 1.2750736499999675 }, { "x": 2.099995799999988, "y": 1.2750736499999675 }, { "x": 2.099995799999988, "y": 0.10634345000016765 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0310114000000112, "y": 1.2750736499999675 }, { "x": -2.1999955999999656, "y": 1.2750736499999675 }, { "x": -2.1999955999999656, "y": 0.10619105000012041 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": 0.19999960000006922, "y": -1.3249211499999092 }, { "x": 0.7999730000000227, "y": -1.3248449499999424 }, { "x": 0.49999899999988884, "y": -0.4249229499999956 }, { "x": 0.19999960000006922, "y": -1.3249211499999092 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.008509000000003653} pcbY={2.935549850000001} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="J71"/>
    <courtyardoutline outline={[{ "x": -2.649969800000008, "y": 2.1750723500000504 }, { "x": 2.6499697999998943, "y": 2.1750723500000504 }, { "x": 2.6499697999998943, "y": -2.1750723500000504 }, { "x": -2.649969800000008, "y": -2.1750723500000504 }, { "x": -2.649969800000008, "y": 2.1750723500000504 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"BM02B-SRSS-TBT(LF)(SN)"} supplierPartNumbers={{ "jlcpcb": ["C495537"] }} pinAttributes={{ "pin3": { "doNotConnect": true }, "pin4": { "doNotConnect": true } }}/>
    <chip name="SW600" pcbX={-100} pcbY={-5.5} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_128"], "pin2": ["pin2", "2", "imported_pcb_port_129"], "pin3": ["pin3", "3", "imported_pcb_port_130"], "pin4": ["pin4", "4", "imported_pcb_port_131"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_128", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_129", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_130", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_131", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.318} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW600"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW601" pcbX={-100} pcbY={-24.5} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_132"], "pin2": ["pin2", "2", "imported_pcb_port_133"], "pin3": ["pin3", "3", "imported_pcb_port_134"], "pin4": ["pin4", "4", "imported_pcb_port_135"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_132", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_133", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_134", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_135", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.317999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW601"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW602" pcbX={-109.5} pcbY={-15} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_136"], "pin2": ["pin2", "2", "imported_pcb_port_137"], "pin3": ["pin3", "3", "imported_pcb_port_138"], "pin4": ["pin4", "4", "imported_pcb_port_139"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_136", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_137", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_138", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_139", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.318} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW602"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW603" pcbX={-90.5} pcbY={-15} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_140"], "pin2": ["pin2", "2", "imported_pcb_port_141"], "pin3": ["pin3", "3", "imported_pcb_port_142"], "pin4": ["pin4", "4", "imported_pcb_port_143"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_140", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_141", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_142", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_143", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.318} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW603"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW604" pcbX={109.5} pcbY={19} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_144"], "pin2": ["pin2", "2", "imported_pcb_port_145"], "pin3": ["pin3", "3", "imported_pcb_port_146"], "pin4": ["pin4", "4", "imported_pcb_port_147"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_144", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_145", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_146", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_147", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.317999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW604"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW605" pcbX={100} pcbY={9.5} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_148"], "pin2": ["pin2", "2", "imported_pcb_port_149"], "pin3": ["pin3", "3", "imported_pcb_port_150"], "pin4": ["pin4", "4", "imported_pcb_port_151"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_148", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_149", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_150", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_151", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.318} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW605"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW606" pcbX={100} pcbY={28.5} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_152"], "pin2": ["pin2", "2", "imported_pcb_port_153"], "pin3": ["pin3", "3", "imported_pcb_port_154"], "pin4": ["pin4", "4", "imported_pcb_port_155"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_152", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_153", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_154", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_155", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.317999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW606"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW607" pcbX={90.5} pcbY={19} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_156"], "pin2": ["pin2", "2", "imported_pcb_port_157"], "pin3": ["pin3", "3", "imported_pcb_port_158"], "pin4": ["pin4", "4", "imported_pcb_port_159"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_156", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_157", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_158", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_159", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.317999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW607"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW608" pcbX={-106} pcbY={42} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_160"], "pin2": ["pin2", "2", "imported_pcb_port_161"], "pin3": ["pin3", "3", "imported_pcb_port_162"], "pin4": ["pin4", "4", "imported_pcb_port_163"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_160", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_161", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_162", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_163", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.317999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW608"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW609" pcbX={106} pcbY={42} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_164"], "pin2": ["pin2", "2", "imported_pcb_port_165"], "pin3": ["pin3", "3", "imported_pcb_port_166"], "pin4": ["pin4", "4", "imported_pcb_port_167"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_164", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_165", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_166", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_167", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.317999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW609"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW610" pcbX={-94} pcbY={42} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_168"], "pin2": ["pin2", "2", "imported_pcb_port_169"], "pin3": ["pin3", "3", "imported_pcb_port_170"], "pin4": ["pin4", "4", "imported_pcb_port_171"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_168", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_169", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_170", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_171", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.317999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW610"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW611" pcbX={94} pcbY={42} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_172"], "pin2": ["pin2", "2", "imported_pcb_port_173"], "pin3": ["pin3", "3", "imported_pcb_port_174"], "pin4": ["pin4", "4", "imported_pcb_port_175"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_172", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_173", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_174", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_175", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.317999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW611"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW614" pcbX={88} pcbY={34} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_176"], "pin2": ["pin2", "2", "imported_pcb_port_177"], "pin3": ["pin3", "3", "imported_pcb_port_178"], "pin4": ["pin4", "4", "imported_pcb_port_179"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_176", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_177", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_178", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_179", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.317999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW614"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW615" pcbX={-88} pcbY={34} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_180"], "pin2": ["pin2", "2", "imported_pcb_port_181"], "pin3": ["pin3", "3", "imported_pcb_port_182"], "pin4": ["pin4", "4", "imported_pcb_port_183"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_180", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_181", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_182", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_183", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.317999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW615"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW616" pcbX={104} pcbY={-36} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_184"], "pin2": ["pin2", "2", "imported_pcb_port_185"], "pin3": ["pin3", "3", "imported_pcb_port_186"], "pin4": ["pin4", "4", "imported_pcb_port_187"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_184", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_185", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_186", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_187", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.317999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW616"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW617" pcbX={-104} pcbY={-36} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C97437.obj?uuid=a7386cbd08f34307a4b0cf66f02f09ca&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_188"], "pin2": ["pin2", "2", "imported_pcb_port_189"], "pin3": ["pin3", "3", "imported_pcb_port_190"], "pin4": ["pin4", "4", "imported_pcb_port_191"] }} internallyConnectedPins={[[1, 3], [2, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_188", "pin1"]} pcbX="-2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_189", "pin2"]} pcbX="-2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_190", "pin3"]} pcbX="2.999994mm" pcbY="2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_191", "pin4"]} pcbX="2.999994mm" pcbY="-2.54mm" layer="top" coveredWithSolderMask={false} width="0.999998mm" height="1.0999978mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 3.499866000000111 }, { "x": 3.7998399999999037, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": -3.5001199999999244 }, { "x": -3.8003479999998717, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.1378184000000147, "y": 3.499866000000111 }, { "x": -1.1378184000000147, "y": 3.3285430000000815 }, { "x": -2.269718600000033, "y": 2.1966428000000633 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.7066747999999734, "y": 1.7596866000001228 }, { "x": -3.8003479999998717, "y": 0.6660133999999971 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.8003479999998717, "y": -0.7000239999999849 }, { "x": -3.8003479999998717, "y": -0.7232903999999962 }, { "x": -2.7639517999999725, "y": -1.759686600000009 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.269718600000033, "y": -2.2539197999999487 }, { "x": -1.0235183999999435, "y": -3.5001199999999244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.9997439999999642, "y": -3.5001199999999244 }, { "x": 2.2694646000001057, "y": -2.2303993999998966 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.740177400000107, "y": -1.759686600000009 }, { "x": 3.7094668000000866, "y": -0.7903972000000294 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.7998399999999037, "y": 0.7000239999999849 }, { "x": 3.7995860000000903, "y": 0.7000239999999849 }, { "x": 2.739923400000066, "y": 1.7596866000001228 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.2694646000001057, "y": 2.230145400000083 }, { "x": 0.9997439999999642, "y": 3.499866000000111 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={2.794} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-0.0002539999999982001} pcbY={0} radius={0.762} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.8100000000000023} pcbY={4.064} radius={0.254} layer="top" strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.1999955999999656, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.899994200000151 }, { "x": 2.1999956000000793, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.699994599999968 }, { "x": -2.1999955999999656, "y": 2.899994200000151 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.2999953999999434, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.399995200000035 }, { "x": 2.099995799999988, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.5999947999998767 }, { "x": -2.2999953999999434, "y": -2.399995200000035 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1500124000000369, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 2.799968999999919 }, { "x": 0.14998700000001008, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 0.7999730000000227 }, { "x": -0.1500124000000369, "y": 2.799968999999919 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -0.1429511999999704, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -0.5392165999999179 }, { "x": 0.1570481999999629, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -2.5392126000000417 }, { "x": -0.1429511999999704, "y": -0.5392165999999179 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }, { "x": 0.9999980000001187, "y": 0 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": 0.7999984000000495, "y": -0.19999960000006922 }, { "x": -0.09999979999986408, "y": 0.6999986000000717 }, { "x": 0.09999979999997777, "y": 0.8999981999999136 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.12725399999999354} pcbY={5.317999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW617"/>
    <courtyardoutline outline={[{ "x": -3.9999798000000055, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": 3.7499930000000177 }, { "x": 4.000005200000032, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": -3.749992999999904 }, { "x": -3.9999798000000055, "y": 3.7499930000000177 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRRAAE010"} supplierPartNumbers={{ "jlcpcb": ["C97437"] }}/>
    <chip name="SW618" pcbX={46} pcbY={45.5} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C963349.obj?uuid=d1ba1a65d84b4871ac1456490a2ad18b&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.3459987999999612, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_192"], "pin2": ["pin2", "2", "imported_pcb_port_193"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_192", "pin1"]} pcbX="-1.700022mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="1.6999966mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_193", "pin2"]} pcbX="1.700022mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="1.6999966mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.4500117999998565, "y": 1.949983399999951 }, { "x": -0.4499864000000571, "y": 1.949983399999951 }, { "x": -0.8499855999999681, "y": 1.5459963999999218 }, { "x": -0.8499855999999681, "y": 1.3800074000000677 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.449579999999969, "y": 1.950719999999933 }, { "x": 0.8510015999999041, "y": 1.5459963999999218 }, { "x": 0.8508999999999105, "y": 1.379220000000032 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.4999970000000076, "y": -1.2500356000001602 }, { "x": 1.4999970000000076, "y": -1.2500102000000197 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.4999970000000076, "y": 1.2499594000000798 }, { "x": 1.4999970000000076, "y": 1.2499594000000798 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.4999970000000076, "y": 1.081125600000064 }, { "x": 1.4999970000000076, "y": 1.2499594000000798 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.4999970000000076, "y": 1.2499594000000798 }, { "x": -1.4999970000000076, "y": 1.081125600000064 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.4999970000000076, "y": -1.081150999999977 }, { "x": -1.4999970000000076, "y": -1.2500102000000197 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.4999970000000076, "y": -1.2500102000000197 }, { "x": 1.4999970000000076, "y": -1.081150999999977 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -0.8499856000000818, "y": 1.4999970000000076 }, { "x": 0, "y": 1.949983399999951 }, { "x": 0.8500110000001087, "y": 1.4999970000000076 }, { "x": -0.8499856000000818, "y": 1.4999970000000076 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={2.9557999999999964} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW618"/>
    <courtyardoutline outline={[{ "x": -2.3500212000000147, "y": 2.1959955999999465 }, { "x": 2.3500212000000147, "y": 2.1959955999999465 }, { "x": 2.3500212000000147, "y": -1.5039980000000241 }, { "x": -2.3500212000000147, "y": -1.5039980000000241 }, { "x": -2.3500212000000147, "y": 2.1959955999999465 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"B3U-3000P"} supplierPartNumbers={{ "jlcpcb": ["C963349"] }}/>
    <chip name="SW619" pcbX={58} pcbY={45.5} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C963349.obj?uuid=d1ba1a65d84b4871ac1456490a2ad18b&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.3459987999999612, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_194"], "pin2": ["pin2", "2", "imported_pcb_port_195"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_194", "pin1"]} pcbX="-1.700022mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="1.6999966mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_195", "pin2"]} pcbX="1.700022mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="1.6999966mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.4500117999998565, "y": 1.949983399999951 }, { "x": -0.4499864000000571, "y": 1.949983399999951 }, { "x": -0.8499855999999681, "y": 1.5459963999999218 }, { "x": -0.8499855999999681, "y": 1.3800074000000677 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.449579999999969, "y": 1.950719999999933 }, { "x": 0.8510015999999041, "y": 1.5459963999999218 }, { "x": 0.8508999999999105, "y": 1.379220000000032 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.4999970000000076, "y": -1.2500356000001602 }, { "x": 1.4999970000000076, "y": -1.2500102000000197 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.4999970000000076, "y": 1.2499594000000798 }, { "x": 1.4999970000000076, "y": 1.2499594000000798 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.4999970000000076, "y": 1.081125600000064 }, { "x": 1.4999970000000076, "y": 1.2499594000000798 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.4999970000000076, "y": 1.2499594000000798 }, { "x": -1.4999970000000076, "y": 1.081125600000064 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.4999970000000076, "y": -1.081150999999977 }, { "x": -1.4999970000000076, "y": -1.2500102000000197 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.4999970000000076, "y": -1.2500102000000197 }, { "x": 1.4999970000000076, "y": -1.081150999999977 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -0.8499856000000818, "y": 1.4999970000000076 }, { "x": 0, "y": 1.949983399999951 }, { "x": 0.8500110000001087, "y": 1.4999970000000076 }, { "x": -0.8499856000000818, "y": 1.4999970000000076 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={2.9557999999999964} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW619"/>
    <courtyardoutline outline={[{ "x": -2.3500212000000147, "y": 2.1959955999999465 }, { "x": 2.3500212000000147, "y": 2.1959955999999465 }, { "x": 2.3500212000000147, "y": -1.5039980000000241 }, { "x": -2.3500212000000147, "y": -1.5039980000000241 }, { "x": -2.3500212000000147, "y": 2.1959955999999465 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"B3U-3000P"} supplierPartNumbers={{ "jlcpcb": ["C963349"] }}/>
    <chip name="SW97" pcbX={74} pcbY={45.5} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C963349.obj?uuid=d1ba1a65d84b4871ac1456490a2ad18b&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.3459987999999612, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_196"], "pin2": ["pin2", "2", "imported_pcb_port_197"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_196", "pin1"]} pcbX="-1.700022mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="1.6999966mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_197", "pin2"]} pcbX="1.700022mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="1.6999966mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.4500117999998565, "y": 1.949983399999951 }, { "x": -0.4499864000000571, "y": 1.949983399999951 }, { "x": -0.8499855999999681, "y": 1.5459963999999218 }, { "x": -0.8499855999999681, "y": 1.3800074000000677 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.449579999999969, "y": 1.950719999999933 }, { "x": 0.8510015999999041, "y": 1.5459963999999218 }, { "x": 0.8508999999999105, "y": 1.379220000000032 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.4999970000000076, "y": -1.2500356000001602 }, { "x": 1.4999970000000076, "y": -1.2500102000000197 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.4999970000000076, "y": 1.2499594000000798 }, { "x": 1.4999970000000076, "y": 1.2499594000000798 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.4999970000000076, "y": 1.081125600000064 }, { "x": 1.4999970000000076, "y": 1.2499594000000798 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.4999970000000076, "y": 1.2499594000000798 }, { "x": -1.4999970000000076, "y": 1.081125600000064 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.4999970000000076, "y": -1.081150999999977 }, { "x": -1.4999970000000076, "y": -1.2500102000000197 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.4999970000000076, "y": -1.2500102000000197 }, { "x": 1.4999970000000076, "y": -1.081150999999977 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -0.8499856000000818, "y": 1.4999970000000076 }, { "x": 0, "y": 1.949983399999951 }, { "x": 0.8500110000001087, "y": 1.4999970000000076 }, { "x": -0.8499856000000818, "y": 1.4999970000000076 }]} strokeWidth={0}/>
    <silkscreentext pcbX={-0.01269999999999527} pcbY={2.9557999999999964} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW97"/>
    <courtyardoutline outline={[{ "x": -2.3500212000000147, "y": 2.1959955999999465 }, { "x": 2.3500212000000147, "y": 2.1959955999999465 }, { "x": 2.3500212000000147, "y": -1.5039980000000241 }, { "x": -2.3500212000000147, "y": -1.5039980000000241 }, { "x": -2.3500212000000147, "y": 2.1959955999999465 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"B3U-3000P"} supplierPartNumbers={{ "jlcpcb": ["C963349"] }}/>
    <chip name="U60" pcbX={0} pcbY={-18} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C2040.obj?uuid=76b360a9d4c54384a4e47d7e5af156df&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0.000012699999956566899, y: -0.0001269999999067295, z: -0.02 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["IOVDD6", "pin1", "1", "imported_pcb_port_198"], "pin2": ["GPIO0", "pin2", "2", "imported_pcb_port_199"], "pin3": ["GPIO1", "pin3", "3", "imported_pcb_port_200"], "pin4": ["GPIO2", "pin4", "4", "imported_pcb_port_201"], "pin5": ["GPIO3", "pin5", "5", "imported_pcb_port_202"], "pin6": ["GPIO4", "pin6", "6", "imported_pcb_port_203"], "pin7": ["GPIO5", "pin7", "7", "imported_pcb_port_204"], "pin8": ["GPIO6", "pin8", "8", "imported_pcb_port_205"], "pin9": ["GPIO7", "pin9", "9", "imported_pcb_port_206"], "pin10": ["IOVDD5", "pin10", "10", "imported_pcb_port_207"], "pin11": ["GPIO8", "pin11", "11", "imported_pcb_port_208"], "pin12": ["GPIO9", "pin12", "12", "imported_pcb_port_209"], "pin13": ["GPIO10", "pin13", "13", "imported_pcb_port_210"], "pin14": ["GPIO11", "pin14", "14", "imported_pcb_port_211"], "pin15": ["GPIO12", "pin15", "15", "imported_pcb_port_212"], "pin16": ["GPIO13", "pin16", "16", "imported_pcb_port_213"], "pin17": ["GPIO14", "pin17", "17", "imported_pcb_port_214"], "pin18": ["GPIO15", "pin18", "18", "imported_pcb_port_215"], "pin19": ["TESTEN", "pin19", "19", "imported_pcb_port_216"], "pin20": ["XIN", "pin20", "20", "imported_pcb_port_217"], "pin21": ["XOUT", "pin21", "21", "imported_pcb_port_218"], "pin22": ["IOVDD4", "pin22", "22", "imported_pcb_port_219"], "pin23": ["DVDD2", "pin23", "23", "imported_pcb_port_220"], "pin24": ["SWCLK", "pin24", "24", "imported_pcb_port_221"], "pin25": ["SWD", "pin25", "25", "imported_pcb_port_222"], "pin26": ["RUN", "pin26", "26", "imported_pcb_port_223"], "pin27": ["GPIO16", "pin27", "27", "imported_pcb_port_224"], "pin28": ["GPIO17", "pin28", "28", "imported_pcb_port_225"], "pin29": ["GPIO18", "pin29", "29", "imported_pcb_port_226"], "pin30": ["GPIO19", "pin30", "30", "imported_pcb_port_227"], "pin31": ["GPIO20", "pin31", "31", "imported_pcb_port_228"], "pin32": ["GPIO21", "pin32", "32", "imported_pcb_port_229"], "pin33": ["IOVDD3", "pin33", "33", "imported_pcb_port_230"], "pin34": ["GPIO22", "pin34", "34", "imported_pcb_port_231"], "pin35": ["GPIO23", "pin35", "35", "imported_pcb_port_232"], "pin36": ["GPIO24", "pin36", "36", "imported_pcb_port_233"], "pin37": ["GPIO25", "pin37", "37", "imported_pcb_port_234"], "pin38": ["GPIO26_ADC0", "pin38", "38", "imported_pcb_port_235"], "pin39": ["GPIO27_ADC1", "pin39", "39", "imported_pcb_port_236"], "pin40": ["GPIO28_ADC2", "pin40", "40", "imported_pcb_port_237"], "pin41": ["GPIO29_ADC3", "pin41", "41", "imported_pcb_port_238"], "pin42": ["IOVDD2", "pin42", "42", "imported_pcb_port_239"], "pin43": ["ADC_AVDD", "pin43", "43", "imported_pcb_port_240"], "pin44": ["VREG_IN", "pin44", "44", "imported_pcb_port_241"], "pin45": ["VREG_VOUT", "pin45", "45", "imported_pcb_port_242"], "pin46": ["USB_DM", "pin46", "46", "imported_pcb_port_243"], "pin47": ["USB_DP", "pin47", "47", "imported_pcb_port_244"], "pin48": ["USB_VDD", "pin48", "48", "imported_pcb_port_245"], "pin49": ["IOVDD1", "pin49", "49", "imported_pcb_port_246"], "pin50": ["DVDD1", "pin50", "50", "imported_pcb_port_247"], "pin51": ["QSPI_SD3", "pin51", "51", "imported_pcb_port_248"], "pin52": ["QSPI_SCLK", "pin52", "52", "imported_pcb_port_249"], "pin53": ["QSPI_SD0", "pin53", "53", "imported_pcb_port_250"], "pin54": ["QSPI_SD2", "pin54", "54", "imported_pcb_port_251"], "pin55": ["QSPI_SD1", "pin55", "55", "imported_pcb_port_252"], "pin56": ["QSPI_SS", "pin56", "56", "imported_pcb_port_253"], "pin57": ["GND", "pin57", "57", "imported_pcb_port_254"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_254", "pin57"]} pcbX="0mm" pcbY="0.000127mm" layer="top" coveredWithSolderMask={false} width="3.0999938mm" height="3.0999938mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_253", "pin56"]} pcbX="-2.599944mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_252", "pin55"]} pcbX="-2.200148mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_251", "pin54"]} pcbX="-1.800098mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_250", "pin53"]} pcbX="-1.400048mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_249", "pin52"]} pcbX="-0.999998mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_248", "pin51"]} pcbX="-0.599948mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_247", "pin50"]} pcbX="-0.200152mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_246", "pin49"]} pcbX="0.199898mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_245", "pin48"]} pcbX="0.599948mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_244", "pin47"]} pcbX="0.999998mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_243", "pin46"]} pcbX="1.400048mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_242", "pin45"]} pcbX="1.799844mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_241", "pin44"]} pcbX="2.199894mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_240", "pin43"]} pcbX="2.599944mm" pcbY="3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_239", "pin42"]} pcbX="3.424936mm" pcbY="2.600071mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_238", "pin41"]} pcbX="3.424936mm" pcbY="2.200021mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_237", "pin40"]} pcbX="3.424936mm" pcbY="1.799971mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_236", "pin39"]} pcbX="3.424936mm" pcbY="1.399921mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_235", "pin38"]} pcbX="3.424936mm" pcbY="1.000125mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_234", "pin37"]} pcbX="3.424936mm" pcbY="0.600075mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_233", "pin36"]} pcbX="3.424936mm" pcbY="0.200025mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_232", "pin35"]} pcbX="3.424936mm" pcbY="-0.200025mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_231", "pin34"]} pcbX="3.424936mm" pcbY="-0.600075mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_230", "pin33"]} pcbX="3.424936mm" pcbY="-0.999871mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_229", "pin32"]} pcbX="3.424936mm" pcbY="-1.399921mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_228", "pin31"]} pcbX="3.424936mm" pcbY="-1.799971mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_227", "pin30"]} pcbX="3.424936mm" pcbY="-2.200021mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_226", "pin29"]} pcbX="3.424936mm" pcbY="-2.600071mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_225", "pin28"]} pcbX="2.599944mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_224", "pin27"]} pcbX="2.199894mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_223", "pin26"]} pcbX="1.799844mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_222", "pin25"]} pcbX="1.400048mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_221", "pin24"]} pcbX="0.999998mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_220", "pin23"]} pcbX="0.599948mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_219", "pin22"]} pcbX="0.199898mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_218", "pin21"]} pcbX="-0.200152mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_217", "pin20"]} pcbX="-0.599948mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_216", "pin19"]} pcbX="-0.999998mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_215", "pin18"]} pcbX="-1.400048mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_214", "pin17"]} pcbX="-1.800098mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_213", "pin16"]} pcbX="-2.200148mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_212", "pin15"]} pcbX="-2.599944mm" pcbY="-3.425063mm" layer="top" coveredWithSolderMask={false} width="0.1999996mm" height="0.850011mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_211", "pin14"]} pcbX="-3.424936mm" pcbY="-2.600071mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_210", "pin13"]} pcbX="-3.424936mm" pcbY="-2.200021mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_209", "pin12"]} pcbX="-3.424936mm" pcbY="-1.799971mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_208", "pin11"]} pcbX="-3.424936mm" pcbY="-1.399921mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_207", "pin10"]} pcbX="-3.424936mm" pcbY="-0.999871mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_206", "pin9"]} pcbX="-3.424936mm" pcbY="-0.600075mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_205", "pin8"]} pcbX="-3.424936mm" pcbY="-0.200025mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_204", "pin7"]} pcbX="-3.424936mm" pcbY="0.200025mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_203", "pin6"]} pcbX="-3.424936mm" pcbY="0.600075mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_202", "pin5"]} pcbX="-3.424936mm" pcbY="1.000125mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_201", "pin4"]} pcbX="-3.424936mm" pcbY="1.399921mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_200", "pin3"]} pcbX="-3.424936mm" pcbY="1.799971mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_199", "pin2"]} pcbX="-3.424936mm" pcbY="2.200021mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_198", "pin1"]} pcbX="-3.424936mm" pcbY="2.600071mm" layer="top" coveredWithSolderMask={false} width="0.850011mm" height="0.1999996mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -3.2409891999999445, "y": 3.500018399999931 }, { "x": -3.2409891999999445, "y": 3.403168199999868 }, { "x": -3.5000691999999844, "y": 3.144062800000029 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.5000691999999844, "y": 2.931185400000004 }, { "x": -2.9311854000001176, "y": 3.500018399999931 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.5000691999999844, "y": 2.931185400000004 }, { "x": -3.5000691999999844, "y": 3.500018399999931 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.9311854000001176, "y": -3.499916799999937 }, { "x": -3.40004399999998, "y": -3.499916799999937 }, { "x": -3.5000691999999844, "y": -3.499916799999937 }, { "x": -3.5000691999999844, "y": -2.9310838000000103 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.499942199999964, "y": -2.9310838000000103 }, { "x": 3.499942199999964, "y": -3.499916799999937 }, { "x": 2.931083800000124, "y": -3.499916799999937 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.931083800000124, "y": 3.500018399999931 }, { "x": 3.499942199999964, "y": 3.500018399999931 }, { "x": 3.499942199999964, "y": 2.931185400000004 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.5000691999999844, "y": 3.500018399999931 }, { "x": -2.9311854000001176, "y": 3.500018399999931 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.2409891999999445, "y": 3.5001453999999512 }, { "x": -3.2409891999999445, "y": 3.4032952000000023 }, { "x": -3.5000691999999844, "y": 3.144215200000076 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.5000691999999844, "y": 2.9313124000000244 }, { "x": -2.9311854000001176, "y": 3.5001453999999512 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.5000691999999844, "y": 2.9313124000000244 }, { "x": -3.5000691999999844, "y": 3.5001453999999512 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.9311854000001176, "y": -3.4997898000000305 }, { "x": -3.40004399999998, "y": -3.4997898000000305 }, { "x": -3.5000691999999844, "y": -3.4997898000000305 }, { "x": -3.5000691999999844, "y": -2.93095679999999 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.499916800000051, "y": -2.93095679999999 }, { "x": 3.499916800000051, "y": -3.4997898000000305 }, { "x": 2.931083800000124, "y": -3.4997898000000305 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.931083800000124, "y": 3.5001453999999512 }, { "x": 3.499916800000051, "y": 3.5001453999999512 }, { "x": 3.499916800000051, "y": 2.9313124000000244 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.5000691999999844, "y": 3.5001453999999512 }, { "x": -2.9311854000001176, "y": 3.5001453999999512 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.999992} pcbY={3.700272} radius={0.127} layer="top" strokeWidth={0.1}/>
    <silkscreencircle pcbX={-3.999992} pcbY={3.700144999999999} radius={0.127} layer="top" strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.140208} pcbY={4.8590219999999995} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="U60"/>
    <courtyardoutline outline={[{ "x": -4.0999415, "y": 4.10006850000002 }, { "x": 4.0999415, "y": 4.10006850000002 }, { "x": 4.0999415, "y": -4.10006850000002 }, { "x": -4.0999415, "y": -4.10006850000002 }, { "x": -4.0999415, "y": 4.10006850000002 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"RP2040"} supplierPartNumbers={{ "jlcpcb": ["C2040"] }} pinAttributes={{ "pin1": { "requiresPower": true }, "pin57": { "requiresGround": true } }}/>
    <capacitor name="C600" pcbX={-5.3} pcbY={-15.4} pcbRotation="180deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1525.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_256", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_255", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.49753519999990203 }, { "x": -0.22138640000002852, "y": 0.49753519999990203 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.34724340000002485 }, { "x": -0.8738108000000011, "y": 0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.4996433999999681 }, { "x": -0.721385400000031, "y": -0.4996433999999681 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.4975097999999889 }, { "x": 0.22138639999991483, "y": -0.4975097999999889 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.49961800000005496 }, { "x": 0.7213853999999174, "y": 0.49961800000005496 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.34726880000005167 }, { "x": 0.8738108000000011, "y": -0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.4996433999998544 }, { "x": 0.829148473452733, "y": 0.4550064734527268 }, { "x": 0.8737853999998606, "y": 0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.3451606000000993 }, { "x": 0.829148473452733, "y": -0.4529236734526876 }, { "x": 0.7213853999999174, "y": -0.49756059999992885 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.4996433999997407 }, { "x": -0.829148473452733, "y": -0.45500647345261314 }, { "x": -0.8737853999999743, "y": -0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000993 }, { "x": -0.829148473452733, "y": 0.45292367345280127 }, { "x": -0.721385400000031, "y": 0.49756060000004254 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.0127000000000006} pcbY={1.508000000000001} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="180deg" layer="top" text="C600"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} capacitance={1e-7} manufacturerPartNumber={"CL05B104KO5NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C601" pcbX={-5.3} pcbY={-19} pcbRotation="180deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1525.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_258", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_257", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.49753519999990203 }, { "x": -0.22138640000002852, "y": 0.49753519999990203 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.34724340000002485 }, { "x": -0.8738108000000011, "y": 0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.4996433999999681 }, { "x": -0.721385400000031, "y": -0.4996433999999681 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.4975097999999889 }, { "x": 0.22138639999991483, "y": -0.4975097999999889 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.49961800000005496 }, { "x": 0.7213853999999174, "y": 0.49961800000005496 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.34726880000005167 }, { "x": 0.8738108000000011, "y": -0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.4996433999998544 }, { "x": 0.829148473452733, "y": 0.4550064734527268 }, { "x": 0.8737853999998606, "y": 0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.3451606000000993 }, { "x": 0.829148473452733, "y": -0.4529236734526876 }, { "x": 0.7213853999999174, "y": -0.49756059999992885 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.4996433999997407 }, { "x": -0.829148473452733, "y": -0.45500647345261314 }, { "x": -0.8737853999999743, "y": -0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000993 }, { "x": -0.829148473452733, "y": 0.45292367345280127 }, { "x": -0.721385400000031, "y": 0.49756060000004254 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.0127000000000006} pcbY={1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="180deg" layer="top" text="C601"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} capacitance={1e-7} manufacturerPartNumber={"CL05B104KO5NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C602" pcbX={-0.4} pcbY={-23.4} pcbRotation="270deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1525.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_260", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_259", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.49753519999990203 }, { "x": -0.22138640000002852, "y": 0.4975351999999021 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.3472434000000249 }, { "x": -0.8738108000000011, "y": 0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.49964339999996804 }, { "x": -0.721385400000031, "y": -0.49964339999996804 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.49750979999998884 }, { "x": 0.22138639999991483, "y": -0.49750979999998896 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.49961800000005496 }, { "x": 0.7213853999999174, "y": 0.499618000000055 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.34726880000005167 }, { "x": 0.8738108000000011, "y": -0.34516060000009924 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.49964339999985447 }, { "x": 0.829148473452733, "y": 0.4550064734527268 }, { "x": 0.8737853999998606, "y": 0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.34516060000009924 }, { "x": 0.829148473452733, "y": -0.4529236734526875 }, { "x": 0.7213853999999174, "y": -0.4975605999999288 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.49964339999974067 }, { "x": -0.829148473452733, "y": -0.4550064734526132 }, { "x": -0.8737853999999743, "y": -0.3472434000000249 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000993 }, { "x": -0.829148473452733, "y": 0.4529236734528013 }, { "x": -0.721385400000031, "y": 0.49756060000004254 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012699999999998823} pcbY={-1.5080000000000002} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="270deg" layer="top" text="C602"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999769 }, { "x": 0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": 0.5200019999999769 }]} layer="top"/>
          </footprint>} capacitance={1e-7} manufacturerPartNumber={"CL05B104KO5NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C603" pcbX={5.5} pcbY={-19} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1525.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_262", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_261", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.49753519999990203 }, { "x": -0.22138640000002852, "y": 0.49753519999990203 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.34724340000002485 }, { "x": -0.8738108000000011, "y": 0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.4996433999999681 }, { "x": -0.721385400000031, "y": -0.4996433999999681 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.4975097999999889 }, { "x": 0.22138639999991483, "y": -0.4975097999999889 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.49961800000005496 }, { "x": 0.7213853999999174, "y": 0.49961800000005496 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.34726880000005167 }, { "x": 0.8738108000000011, "y": -0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.4996433999998544 }, { "x": 0.829148473452733, "y": 0.4550064734527268 }, { "x": 0.8737853999998606, "y": 0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.3451606000000993 }, { "x": 0.829148473452733, "y": -0.4529236734526876 }, { "x": 0.7213853999999174, "y": -0.49756059999992885 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.4996433999997407 }, { "x": -0.829148473452733, "y": -0.45500647345261314 }, { "x": -0.8737853999999743, "y": -0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000993 }, { "x": -0.829148473452733, "y": 0.45292367345280127 }, { "x": -0.721385400000031, "y": 0.49756060000004254 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012699999999999712} pcbY={1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C603"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} capacitance={1e-7} manufacturerPartNumber={"CL05B104KO5NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C604" pcbX={5.5} pcbY={-16.3} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1525.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_264", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_263", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.49753519999990203 }, { "x": -0.22138640000002852, "y": 0.49753519999990203 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.34724340000002485 }, { "x": -0.8738108000000011, "y": 0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.4996433999999681 }, { "x": -0.721385400000031, "y": -0.4996433999999681 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.4975097999999889 }, { "x": 0.22138639999991483, "y": -0.4975097999999889 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.49961800000005496 }, { "x": 0.7213853999999174, "y": 0.49961800000005496 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.34726880000005167 }, { "x": 0.8738108000000011, "y": -0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.4996433999998544 }, { "x": 0.829148473452733, "y": 0.4550064734527268 }, { "x": 0.8737853999998606, "y": 0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.3451606000000993 }, { "x": 0.829148473452733, "y": -0.4529236734526876 }, { "x": 0.7213853999999174, "y": -0.49756059999992885 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.4996433999997407 }, { "x": -0.829148473452733, "y": -0.45500647345261314 }, { "x": -0.8737853999999743, "y": -0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000993 }, { "x": -0.829148473452733, "y": 0.45292367345280127 }, { "x": -0.721385400000031, "y": 0.49756060000004254 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012699999999999712} pcbY={-1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C604"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} capacitance={1e-7} manufacturerPartNumber={"CL05B104KO5NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C605" pcbX={-0.8} pcbY={-12.7} pcbRotation="90deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1525.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_266", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_265", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.4975351999999019 }, { "x": -0.22138640000002852, "y": 0.4975351999999019 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.34724340000002485 }, { "x": -0.8738108000000011, "y": 0.3451606000000992 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.4996433999999681 }, { "x": -0.721385400000031, "y": -0.4996433999999681 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.4975097999999889 }, { "x": 0.22138639999991483, "y": -0.4975097999999889 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.4996180000000551 }, { "x": 0.7213853999999174, "y": 0.4996180000000551 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.3472688000000518 }, { "x": 0.8738108000000011, "y": -0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.4996433999998545 }, { "x": 0.829148473452733, "y": 0.45500647345272693 }, { "x": 0.8737853999998606, "y": 0.34724340000002496 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.3451606000000993 }, { "x": 0.829148473452733, "y": -0.4529236734526876 }, { "x": 0.7213853999999174, "y": -0.49756059999992885 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.4996433999997407 }, { "x": -0.829148473452733, "y": -0.45500647345261314 }, { "x": -0.8737853999999743, "y": -0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000992 }, { "x": -0.829148473452733, "y": 0.45292367345280116 }, { "x": -0.721385400000031, "y": 0.49756060000004243 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.0127000000000006} pcbY={1.5079999999999996} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="90deg" layer="top" text="C605"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999769 }, { "x": 0.9201154999999517, "y": 0.5200019999999766 }, { "x": 0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": 0.5200019999999769 }]} layer="top"/>
          </footprint>} capacitance={1e-7} manufacturerPartNumber={"CL05B104KO5NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C606" pcbX={5.5} pcbY={-14.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1525.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_268", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_267", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.49753519999990203 }, { "x": -0.22138640000002852, "y": 0.49753519999990203 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.34724340000002485 }, { "x": -0.8738108000000011, "y": 0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.4996433999999681 }, { "x": -0.721385400000031, "y": -0.4996433999999681 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.4975097999999889 }, { "x": 0.22138639999991483, "y": -0.4975097999999889 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.49961800000005496 }, { "x": 0.7213853999999174, "y": 0.49961800000005496 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.34726880000005167 }, { "x": 0.8738108000000011, "y": -0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.4996433999998544 }, { "x": 0.829148473452733, "y": 0.4550064734527268 }, { "x": 0.8737853999998606, "y": 0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.3451606000000993 }, { "x": 0.829148473452733, "y": -0.4529236734526876 }, { "x": 0.7213853999999174, "y": -0.49756059999992885 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.4996433999997407 }, { "x": -0.829148473452733, "y": -0.45500647345261314 }, { "x": -0.8737853999999743, "y": -0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000993 }, { "x": -0.829148473452733, "y": 0.45292367345280127 }, { "x": -0.721385400000031, "y": 0.49756060000004254 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012699999999999712} pcbY={1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C606"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} capacitance={1e-7} manufacturerPartNumber={"CL05B104KO5NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C607" pcbX={0.8} pcbY={-12.7} pcbRotation="90deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1525.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_270", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_269", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.49753519999990203 }, { "x": -0.22138640000002852, "y": 0.49753519999990203 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.34724340000002496 }, { "x": -0.8738108000000011, "y": 0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.4996433999999682 }, { "x": -0.721385400000031, "y": -0.4996433999999682 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.4975097999999888 }, { "x": 0.22138639999991483, "y": -0.4975097999999888 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.49961800000005496 }, { "x": 0.7213853999999174, "y": 0.49961800000005496 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.34726880000005167 }, { "x": 0.8738108000000011, "y": -0.3451606000000992 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.4996433999998544 }, { "x": 0.829148473452733, "y": 0.4550064734527268 }, { "x": 0.8737853999998606, "y": 0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.3451606000000992 }, { "x": 0.829148473452733, "y": -0.45292367345268747 }, { "x": 0.7213853999999174, "y": -0.49756059999992874 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.49964339999974083 }, { "x": -0.829148473452733, "y": -0.45500647345261325 }, { "x": -0.8737853999999743, "y": -0.34724340000002496 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000993 }, { "x": -0.829148473452733, "y": 0.45292367345280127 }, { "x": -0.721385400000031, "y": 0.49756060000004254 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.0127000000000006} pcbY={-1.508} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="90deg" layer="top" text="C607"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": -0.5200019999999769 }, { "x": -0.9201154999999517, "y": -0.5200019999999766 }, { "x": -0.9201154999999517, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} capacitance={1e-7} manufacturerPartNumber={"CL05B104KO5NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C608" pcbX={1.5} pcbY={-23.4} pcbRotation="270deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1525.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_272", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_271", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.49753519999990203 }, { "x": -0.22138640000002852, "y": 0.49753519999990203 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.3472434000000246 }, { "x": -0.8738108000000011, "y": 0.3451606000000995 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.4996433999999681 }, { "x": -0.721385400000031, "y": -0.4996433999999681 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.4975097999999887 }, { "x": 0.22138639999991483, "y": -0.4975097999999887 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.4996180000000552 }, { "x": 0.7213853999999174, "y": 0.4996180000000552 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.34726880000005167 }, { "x": 0.8738108000000011, "y": -0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.49964339999985463 }, { "x": 0.829148473452733, "y": 0.4550064734527268 }, { "x": 0.8737853999998606, "y": 0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.3451606000000993 }, { "x": 0.829148473452733, "y": -0.4529236734526876 }, { "x": 0.7213853999999174, "y": -0.49756059999992863 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.4996433999997407 }, { "x": -0.829148473452733, "y": -0.4550064734526129 }, { "x": -0.8737853999999743, "y": -0.3472434000000246 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000995 }, { "x": -0.829148473452733, "y": 0.4529236734528015 }, { "x": -0.721385400000031, "y": 0.49756060000004254 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012699999999998823} pcbY={1.5080000000000002} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="270deg" layer="top" text="C608"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999765 }, { "x": 0.9201154999999517, "y": 0.520001999999977 }, { "x": 0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": -0.5200019999999766 }, { "x": -0.9201154999999517, "y": 0.5200019999999765 }]} layer="top"/>
          </footprint>} capacitance={1e-7} manufacturerPartNumber={"CL05B104KO5NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C609" pcbX={-2.4} pcbY={-12.7} pcbRotation="90deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1525.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_274", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_273", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.49753519999990203 }, { "x": -0.22138640000002852, "y": 0.49753519999990203 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.34724340000002485 }, { "x": -0.8738108000000011, "y": 0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.4996433999999681 }, { "x": -0.721385400000031, "y": -0.4996433999999681 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.4975097999999887 }, { "x": 0.22138639999991483, "y": -0.4975097999999887 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.49961800000005496 }, { "x": 0.7213853999999174, "y": 0.49961800000005496 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.34726880000005167 }, { "x": 0.8738108000000011, "y": -0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.4996433999998544 }, { "x": 0.829148473452733, "y": 0.4550064734527268 }, { "x": 0.8737853999998606, "y": 0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.3451606000000993 }, { "x": 0.829148473452733, "y": -0.45292367345268736 }, { "x": 0.7213853999999174, "y": -0.49756059999992863 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.4996433999997407 }, { "x": -0.829148473452733, "y": -0.45500647345261314 }, { "x": -0.8737853999999743, "y": -0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000993 }, { "x": -0.829148473452733, "y": 0.45292367345280127 }, { "x": -0.721385400000031, "y": 0.49756060000004254 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.0127000000000006} pcbY={1.508} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="90deg" layer="top" text="C609"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": -0.5200019999999765 }, { "x": -0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} capacitance={1e-7} manufacturerPartNumber={"CL05B104KO5NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C610" pcbX={4} pcbY={-11.8} pcbRotation="90deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_276", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_275", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001191 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.3997706000000112 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001191 }, { "x": 1.299277109074751, "y": 0.6188693482574767 }, { "x": 1.3900149999998348, "y": 0.3997706000000112 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.0127000000000006} pcbY={-1.7111999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="90deg" layer="top" text="C610"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000141 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C611" pcbX={2.3} pcbY={-10.7} pcbRotation="90deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_278", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_277", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998381 }, { "x": -1.080160400000068, "y": -0.7095743999998381 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000596 }, { "x": -1.080160400000068, "y": 0.7101078000000596 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001184 }, { "x": 1.080236599999921, "y": 0.7096252000001184 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.39974520000009806 }, { "x": -1.3899134000000686, "y": 0.4003040000000053 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.3997706000000105 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001184 }, { "x": 1.299277109074751, "y": 0.6188693482574761 }, { "x": 1.3900149999998348, "y": 0.3997706000000105 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998381 }, { "x": -1.2991755087698493, "y": -0.6188185485625586 }, { "x": -1.3899134000000686, "y": -0.39974520000009806 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003855 }, { "x": -1.2991934705021322, "y": 0.619333988050357 }, { "x": -1.0801096000000143, "y": 0.7101078000000596 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.0127000000000006} pcbY={1.7111999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="90deg" layer="top" text="C611"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000134 }, { "x": 1.350023199999896, "y": 0.6999991000000134 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000141 }, { "x": -1.3500232000000096, "y": 0.6999991000000134 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <chip name="U62" pcbX={14} pcbY={-18} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C404027.obj?uuid=460193f9bf2d42e58cf3c2f675b07dc6&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 180 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.049083 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["IN", "pin1", "1", "imported_pcb_port_279"], "pin2": ["GND", "pin2", "2", "imported_pcb_port_280"], "pin3": ["EN", "pin3", "3", "imported_pcb_port_281"], "pin4": ["NC", "pin4", "4", "imported_pcb_port_282"], "pin5": ["OUT", "pin5", "5", "imported_pcb_port_283"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_283", "pin5"]} pcbX="-1.300099mm" pcbY="-0.94996mm" layer="top" coveredWithSolderMask={false} width="1.0999978mm" height="0.5999988mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_282", "pin4"]} pcbX="-1.300099mm" pcbY="0.94996mm" layer="top" coveredWithSolderMask={false} width="1.0999978mm" height="0.5999988mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_281", "pin3"]} pcbX="1.300099mm" pcbY="0.94996mm" layer="top" coveredWithSolderMask={false} width="1.0999978mm" height="0.5999988mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_280", "pin2"]} pcbX="1.300099mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.0999978mm" height="0.5999988mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_279", "pin1"]} pcbX="1.300099mm" pcbY="-0.94996mm" layer="top" coveredWithSolderMask={false} width="1.0999978mm" height="0.5999988mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.8999728000000005, "y": -1.404111999999941 }, { "x": 0.8999728000000005, "y": -1.5500604000000067 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8999728000000005, "y": -0.45412660000010874 }, { "x": 0.8999728000000005, "y": -0.4958079999998972 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8999728000000005, "y": 0.4958079999998972 }, { "x": 0.8999728000000005, "y": 0.45415200000002187 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8999728000000005, "y": 1.5499587999998994 }, { "x": 0.8999728000000005, "y": 1.404111999999941 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.9000489999999672, "y": -1.404111999999941 }, { "x": -0.9000489999999672, "y": -1.5500604000000067 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.9000489999999672, "y": 0.4958079999998972 }, { "x": -0.9000489999999672, "y": -0.4958334000000377 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.9000489999999672, "y": 1.5499587999998994 }, { "x": -0.9000489999999672, "y": 1.4040866000000278 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.9000489999999672, "y": 1.5499587999998994 }, { "x": 0.8999728000000005, "y": 1.5499587999998994 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.9000489999999672, "y": -1.5500604000000067 }, { "x": 0.8999728000000005, "y": -1.5500604000000067 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012318999999999747} pcbY={2.562353999999999} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="U62"/>
    <courtyardoutline outline={[{ "x": -2.1000978999999234, "y": 1.6999843999999484 }, { "x": 2.1000978999999234, "y": 1.6999843999999484 }, { "x": 2.1000978999999234, "y": -1.7000097999999753 }, { "x": -2.1000978999999234, "y": -1.7000097999999753 }, { "x": -2.1000978999999234, "y": 1.6999843999999484 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"TLV75533PDBVR"} supplierPartNumbers={{ "jlcpcb": ["C404027"] }} pinAttributes={{ "pin2": { "requiresGround": true }, "pin4": { "doNotConnect": true } }}/>
    <resistor name="R600" pcbX={7.6} pcbY={-15.4} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25100.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_285", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_284", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={-1.508000000000001} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R600"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={27} manufacturerPartNumber={"0402WGF270JTCE"} supplierPartNumbers={{ "jlcpcb": ["C25100"] }}/>
    <resistor name="R601" pcbX={7.6} pcbY={-13.8} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25100.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_287", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_286", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R601"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={27} manufacturerPartNumber={"0402WGF270JTCE"} supplierPartNumbers={{ "jlcpcb": ["C25100"] }}/>
    <resistor name="R602" pcbX={-2.8} pcbY={-23.2} pcbRotation="270deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_289", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_288", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.49860200000000576 }, { "x": -0.9442450000001372, "y": 0.49860200000011856 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-3.7079999999999984} pcbY={-4.700000000000001} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="270deg" layer="top" text="R602"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999763 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999772 }, { "x": -0.9656450000001087, "y": 0.5200019999999763 }]} layer="top"/>
          </footprint>} resistance={1000} manufacturerPartNumber={"0402WGF1001TCE"} supplierPartNumbers={{ "jlcpcb": ["C11702"] }}/>
    <resistor name="R603" pcbX={-3} pcbY={-25.6} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25744.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_291", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_290", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R603"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={10000} manufacturerPartNumber={"0402WGF1002TCE"} supplierPartNumbers={{ "jlcpcb": ["C25744"] }}/>
    <resistor name="R604" pcbX={-7} pcbY={-11} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25744.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_293", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_292", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={-1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R604"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={10000} manufacturerPartNumber={"0402WGF1002TCE"} supplierPartNumbers={{ "jlcpcb": ["C25744"] }}/>
    <resistor name="R605" pcbX={-3} pcbY={-8.8} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C11702.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_295", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_294", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.508} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R605"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={1000} manufacturerPartNumber={"0402WGF1001TCE"} supplierPartNumbers={{ "jlcpcb": ["C11702"] }}/>
    <resistor name="R606" pcbX={-7} pcbY={-8.8} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25744.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_297", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_296", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.508} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R606"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={10000} manufacturerPartNumber={"0402WGF1002TCE"} supplierPartNumbers={{ "jlcpcb": ["C25744"] }}/>
    <resistor name="R607" pcbX={-5} pcbY={-8.8} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25744.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_299", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_298", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.508} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R607"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={10000} manufacturerPartNumber={"0402WGF1002TCE"} supplierPartNumbers={{ "jlcpcb": ["C25744"] }}/>
    <capacitor name="C615" pcbX={17.5} pcbY={-19} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C23630.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_301", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_300", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012699999999998823} pcbY={-1.7112000000000016} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C615"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.0000022} manufacturerPartNumber={"CL10A225KO8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C23630"] }}/>
    <capacitor name="C616" pcbX={10.5} pcbY={-19} pcbRotation="180deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C23630.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_303", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_302", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.0127000000000006} pcbY={1.7112000000000016} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="180deg" layer="top" text="C616"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.0000022} manufacturerPartNumber={"CL10A225KO8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C23630"] }}/>
    <chip name="SW60" pcbX={12} pcbY={-28} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C139797.obj?uuid=00d848a7e8384bbd9286566957e8bb9c&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0.000012700000070253736, y: 0.00012700000002041634, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_304"], "pin2": ["pin2", "2", "imported_pcb_port_305"], "pin3": ["pin3", "3", "imported_pcb_port_306"], "pin4": ["pin4", "4", "imported_pcb_port_307"] }} internallyConnectedPins={[[1, 2], [3, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_304", "pin1"]} pcbX="-2.100072mm" pcbY="1.074928mm" layer="top" coveredWithSolderMask={false} width="1.0500106mm" height="0.6999986mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_305", "pin2"]} pcbX="2.100072mm" pcbY="1.074928mm" layer="top" coveredWithSolderMask={false} width="1.0500106mm" height="0.6999986mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_306", "pin3"]} pcbX="-2.100072mm" pcbY="-1.074928mm" layer="top" coveredWithSolderMask={false} width="1.0500106mm" height="0.6999986mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_307", "pin4"]} pcbX="2.100072mm" pcbY="-1.074928mm" layer="top" coveredWithSolderMask={false} width="1.0500106mm" height="0.6999986mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.5080000000000382, "y": 1.0160000000000764 }, { "x": 0.5079999999999245, "y": 1.0160000000000764 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.5080000000000382, "y": -1.0159999999999627 }, { "x": 0.5079999999999245, "y": -1.0159999999999627 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.199893999999972, "y": 0.5438140000001113 }, { "x": 2.199893999999972, "y": -0.5438139999999976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3664184000000432, "y": 1.5238729999999805 }, { "x": -1.366418400000157, "y": 1.5238729999999805 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.1998940000000857, "y": 0.5438140000001113 }, { "x": -2.1998940000000857, "y": -0.5438139999999976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3810995999999705, "y": -1.5499079999999594 }, { "x": 1.3810995999998568, "y": -1.5499079999999594 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.5079999999999245, "y": 1.0160000000000764 }, { "x": 0.7340812688995584, "y": 0.9905267587766957 }, { "x": 0.948825878943353, "y": 0.9153843697888533 }, { "x": 1.1414656386883735, "y": 0.794340786187604 }, { "x": 1.3023407861875285, "y": 0.633465638688449 }, { "x": 1.4233843697888915, "y": 0.4408258789435422 }, { "x": 1.4985267587766202, "y": 0.22608126889963387 }, { "x": 1.5239999999998872, "y": 0 }, { "x": 1.4985267587766202, "y": -0.22608126889952018 }, { "x": 1.4233843697888915, "y": -0.4408258789434285 }, { "x": 1.3023407861875285, "y": -0.6334656386883353 }, { "x": 1.1414656386883735, "y": -0.7943407861874903 }, { "x": 0.948825878943353, "y": -0.9153843697888533 }, { "x": 0.7340812688995584, "y": -0.990526758776582 }, { "x": 0.5079999999999245, "y": -1.0159999999999627 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.5080000000000382, "y": -1.0159999999999627 }, { "x": -0.7340812688996721, "y": -0.990526758776582 }, { "x": -0.948825878943353, "y": -0.9153843697888533 }, { "x": -1.1414656386884872, "y": -0.7943407861874903 }, { "x": -1.3023407861876422, "y": -0.6334656386883353 }, { "x": -1.4233843697888915, "y": -0.4408258789434285 }, { "x": -1.498526758776734, "y": -0.22608126889952018 }, { "x": -1.5240000000001146, "y": 0 }, { "x": -1.498526758776734, "y": 0.22608126889963387 }, { "x": -1.4233843697888915, "y": 0.4408258789435422 }, { "x": -1.3023407861876422, "y": 0.633465638688449 }, { "x": -1.1414656386884872, "y": 0.794340786187604 }, { "x": -0.948825878943353, "y": 0.9153843697888533 }, { "x": -0.7340812688996721, "y": 0.9905267587766957 }, { "x": -0.5080000000000382, "y": 1.0160000000000764 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.100072000000001, "y": 1.0749279999999999 }, { "x": 2.100072000000001, "y": 1.0749279999999999 }]} strokeWidth={0.05}/>
    <fabricationnotepath route={[{ "x": -2.100072000000001, "y": -1.0749279999999999 }, { "x": 2.100072000000001, "y": -1.0749279999999999 }]} strokeWidth={0.05}/>
    <fabricationnotetext pcbX={0} pcbY={1.1949280000000009} anchorAlignment="center" text="MARKED INTERNALLY CONNECTED" font="tscircuit2024" fontSize={0.12} pcbRotation="0deg"/>
    <fabricationnotetext pcbX={0} pcbY={-0.9549279999999989} anchorAlignment="center" text="MARKED INTERNALLY CONNECTED" font="tscircuit2024" fontSize={0.12} pcbRotation="0deg"/>
    <silkscreentext pcbX={0.0127000000000006} pcbY={2.6255999999999986} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW60"/>
    <courtyardoutline outline={[{ "x": -2.8750773000000436, "y": 1.849869799999965 }, { "x": 2.87507729999993, "y": 1.849869799999965 }, { "x": 2.87507729999993, "y": -1.8501238000000058 }, { "x": -2.8750773000000436, "y": -1.8501238000000058 }, { "x": -2.8750773000000436, "y": 1.849869799999965 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRPACE010"} supplierPartNumbers={{ "jlcpcb": ["C139797"] }} pinAttributes={{ "pin1": { "isPassive": true }, "pin2": { "isPassive": true }, "pin3": { "isPassive": true }, "pin4": { "isPassive": true } }}/>
    <chip name="SW61" pcbX={20} pcbY={-28} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C139797.obj?uuid=00d848a7e8384bbd9286566957e8bb9c&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0.000012700000070253736, y: 0.00012700000002041634, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_308"], "pin2": ["pin2", "2", "imported_pcb_port_309"], "pin3": ["pin3", "3", "imported_pcb_port_310"], "pin4": ["pin4", "4", "imported_pcb_port_311"] }} internallyConnectedPins={[[1, 2], [3, 4]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_308", "pin1"]} pcbX="-2.100072mm" pcbY="1.074928mm" layer="top" coveredWithSolderMask={false} width="1.0500106mm" height="0.6999986mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_309", "pin2"]} pcbX="2.100072mm" pcbY="1.074928mm" layer="top" coveredWithSolderMask={false} width="1.0500106mm" height="0.6999986mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_310", "pin3"]} pcbX="-2.100072mm" pcbY="-1.074928mm" layer="top" coveredWithSolderMask={false} width="1.0500106mm" height="0.6999986mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_311", "pin4"]} pcbX="2.100072mm" pcbY="-1.074928mm" layer="top" coveredWithSolderMask={false} width="1.0500106mm" height="0.6999986mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.5080000000000382, "y": 1.0160000000000764 }, { "x": 0.5079999999999245, "y": 1.0160000000000764 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.5080000000000382, "y": -1.0159999999999627 }, { "x": 0.5079999999999245, "y": -1.0159999999999627 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 2.199893999999972, "y": 0.5438140000001113 }, { "x": 2.199893999999972, "y": -0.5438139999999976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3664184000000432, "y": 1.5238729999999805 }, { "x": -1.366418400000157, "y": 1.5238729999999805 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.1998940000000857, "y": 0.5438140000001113 }, { "x": -2.1998940000000857, "y": -0.5438139999999976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3810995999999705, "y": -1.5499079999999594 }, { "x": 1.3810995999998568, "y": -1.5499079999999594 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.5079999999999245, "y": 1.0160000000000764 }, { "x": 0.7340812688995584, "y": 0.9905267587766957 }, { "x": 0.948825878943353, "y": 0.9153843697888533 }, { "x": 1.1414656386883735, "y": 0.794340786187604 }, { "x": 1.3023407861875285, "y": 0.633465638688449 }, { "x": 1.4233843697888915, "y": 0.4408258789435422 }, { "x": 1.4985267587766202, "y": 0.22608126889963387 }, { "x": 1.5239999999998872, "y": 0 }, { "x": 1.4985267587766202, "y": -0.22608126889952018 }, { "x": 1.4233843697888915, "y": -0.4408258789434285 }, { "x": 1.3023407861875285, "y": -0.6334656386883353 }, { "x": 1.1414656386883735, "y": -0.7943407861874903 }, { "x": 0.948825878943353, "y": -0.9153843697888533 }, { "x": 0.7340812688995584, "y": -0.990526758776582 }, { "x": 0.5079999999999245, "y": -1.0159999999999627 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.5080000000000382, "y": -1.0159999999999627 }, { "x": -0.7340812688996721, "y": -0.990526758776582 }, { "x": -0.948825878943353, "y": -0.9153843697888533 }, { "x": -1.1414656386884872, "y": -0.7943407861874903 }, { "x": -1.3023407861876422, "y": -0.6334656386883353 }, { "x": -1.4233843697888915, "y": -0.4408258789434285 }, { "x": -1.498526758776734, "y": -0.22608126889952018 }, { "x": -1.5240000000001146, "y": 0 }, { "x": -1.498526758776734, "y": 0.22608126889963387 }, { "x": -1.4233843697888915, "y": 0.4408258789435422 }, { "x": -1.3023407861876422, "y": 0.633465638688449 }, { "x": -1.1414656386884872, "y": 0.794340786187604 }, { "x": -0.948825878943353, "y": 0.9153843697888533 }, { "x": -0.7340812688996721, "y": 0.9905267587766957 }, { "x": -0.5080000000000382, "y": 1.0160000000000764 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -2.100072000000001, "y": 1.0749279999999999 }, { "x": 2.100072000000001, "y": 1.0749279999999999 }]} strokeWidth={0.05}/>
    <fabricationnotepath route={[{ "x": -2.100072000000001, "y": -1.0749279999999999 }, { "x": 2.100072000000001, "y": -1.0749279999999999 }]} strokeWidth={0.05}/>
    <fabricationnotetext pcbX={0} pcbY={1.1949280000000009} anchorAlignment="center" text="MARKED INTERNALLY CONNECTED" font="tscircuit2024" fontSize={0.12} pcbRotation="0deg"/>
    <fabricationnotetext pcbX={0} pcbY={-0.9549279999999989} anchorAlignment="center" text="MARKED INTERNALLY CONNECTED" font="tscircuit2024" fontSize={0.12} pcbRotation="0deg"/>
    <silkscreentext pcbX={0.012699999999998823} pcbY={2.6255999999999986} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="SW61"/>
    <courtyardoutline outline={[{ "x": -2.8750773000000436, "y": 1.849869799999965 }, { "x": 2.87507729999993, "y": 1.849869799999965 }, { "x": 2.87507729999993, "y": -1.8501238000000058 }, { "x": -2.8750773000000436, "y": -1.8501238000000058 }, { "x": -2.8750773000000436, "y": 1.849869799999965 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"SKRPACE010"} supplierPartNumbers={{ "jlcpcb": ["C139797"] }} pinAttributes={{ "pin1": { "isPassive": true }, "pin2": { "isPassive": true }, "pin3": { "isPassive": true }, "pin4": { "isPassive": true } }}/>
    <chip name="U70" pcbX={35} pcbY={-10} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C475497.obj?uuid=4d9f6c3430024506b87ce44b53201fc5&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0.0016988000000077719, y: -0.004019900000002075, z: 0.000917 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["BGND", "pin1", "1", "imported_pcb_port_312"], "pin2": ["VBUS", "pin2", "2", "imported_pcb_port_313"], "pin3": ["USB_DM", "pin3", "3", "imported_pcb_port_314"], "pin4": ["USB_DP", "pin4", "4", "imported_pcb_port_315"], "pin5": ["VDD", "pin5", "5", "imported_pcb_port_316"], "pin6": ["DGND", "pin6", "6", "imported_pcb_port_317"], "pin7": ["XTO", "pin7", "7", "imported_pcb_port_318"], "pin8": ["XTI", "pin8", "8", "imported_pcb_port_319"], "pin9": ["FL", "pin9", "9", "imported_pcb_port_320"], "pin10": ["FR", "pin10", "10", "imported_pcb_port_321"], "pin11": ["VCOM1", "pin11", "11", "imported_pcb_port_322"], "pin12": ["VCOM2", "pin12", "12", "imported_pcb_port_323"], "pin13": ["AGND", "pin13", "13", "imported_pcb_port_324"], "pin14": ["NC", "pin14", "14", "imported_pcb_port_325"], "pin15": ["VCCA", "pin15", "15", "imported_pcb_port_326"], "pin16": ["VIN", "pin16", "16", "imported_pcb_port_327"], "pin17": ["MBIAS", "pin17", "17", "imported_pcb_port_328"], "pin18": ["VOUTL", "pin18", "18", "imported_pcb_port_329"], "pin19": ["VCCL", "pin19", "19", "imported_pcb_port_330"], "pin20": ["HGND", "pin20", "20", "imported_pcb_port_331"], "pin21": ["VCCR", "pin21", "21", "imported_pcb_port_332"], "pin22": ["VOUTR", "pin22", "22", "imported_pcb_port_333"], "pin23": ["MAMP", "pin23", "23", "imported_pcb_port_334"], "pin24": ["POWER", "pin24", "24", "imported_pcb_port_335"], "pin25": ["PGND", "pin25", "25", "imported_pcb_port_336"], "pin26": ["VCCP", "pin26", "26", "imported_pcb_port_337"], "pin27": ["TEST1", "pin27", "27", "imported_pcb_port_338"], "pin28": ["TEST0", "pin28", "28", "imported_pcb_port_339"], "pin29": ["SSPND", "pin29", "29", "imported_pcb_port_340"], "pin30": ["MMUTE", "pin30", "30", "imported_pcb_port_341"], "pin31": ["REC", "pin31", "31", "imported_pcb_port_342"], "pin32": ["PLAY", "pin32", "32", "imported_pcb_port_343"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_343", "pin32"]} pcbX="-2.7999944mm" pcbY="4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_342", "pin31"]} pcbX="-1.999996mm" pcbY="4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_341", "pin30"]} pcbX="-1.1999976mm" pcbY="4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_340", "pin29"]} pcbX="-0.3999992mm" pcbY="4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_339", "pin28"]} pcbX="0.3999992mm" pcbY="4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_338", "pin27"]} pcbX="1.1999976mm" pcbY="4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_337", "pin26"]} pcbX="1.999996mm" pcbY="4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_336", "pin25"]} pcbX="2.7999944mm" pcbY="4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_335", "pin24"]} pcbX="4.3688mm" pcbY="2.7999944mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_334", "pin23"]} pcbX="4.3688mm" pcbY="1.999996mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_333", "pin22"]} pcbX="4.3688mm" pcbY="1.1999976mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_332", "pin21"]} pcbX="4.3688mm" pcbY="0.3999992mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_331", "pin20"]} pcbX="4.3688mm" pcbY="-0.3999992mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_330", "pin19"]} pcbX="4.3688mm" pcbY="-1.1999976mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_329", "pin18"]} pcbX="4.3688mm" pcbY="-1.999996mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_328", "pin17"]} pcbX="4.3688mm" pcbY="-2.7999944mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_327", "pin16"]} pcbX="2.7999944mm" pcbY="-4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_326", "pin15"]} pcbX="1.999996mm" pcbY="-4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_325", "pin14"]} pcbX="1.1999976mm" pcbY="-4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_324", "pin13"]} pcbX="0.3999992mm" pcbY="-4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_323", "pin12"]} pcbX="-0.3999992mm" pcbY="-4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_322", "pin11"]} pcbX="-1.1999976mm" pcbY="-4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_321", "pin10"]} pcbX="-1.999996mm" pcbY="-4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_320", "pin9"]} pcbX="-2.7999944mm" pcbY="-4.3815mm" layer="top" coveredWithSolderMask={false} width="0.4500118mm" height="1.6500094mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_319", "pin8"]} pcbX="-4.3688mm" pcbY="-2.7999944mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_318", "pin7"]} pcbX="-4.3688mm" pcbY="-1.999996mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_317", "pin6"]} pcbX="-4.3688mm" pcbY="-1.1999976mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_316", "pin5"]} pcbX="-4.3688mm" pcbY="-0.3999992mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_315", "pin4"]} pcbX="-4.3688mm" pcbY="0.3999992mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_314", "pin3"]} pcbX="-4.3688mm" pcbY="1.1999976mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_313", "pin2"]} pcbX="-4.3688mm" pcbY="1.999996mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <smtpad portHints={["imported_pcb_port_312", "pin1"]} pcbX="-4.3688mm" pcbY="2.7999944mm" layer="top" coveredWithSolderMask={false} width="1.6500094mm" height="0.4500118mm" radius="0.2250059mm" shape="pill"/>
    <silkscreenpath route={[{ "x": 2.949955999999986, "y": 2.9626559999999955 }, { "x": -2.9499560000000002, "y": 2.9626559999999955 }, { "x": -2.9499560000000002, "y": -2.937256000000005 }, { "x": 2.949955999999986, "y": -2.937256000000005 }, { "x": 2.949955999999986, "y": 2.9626559999999955 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9989800000000173, "y": 2.2123399999999975 }, { "x": -2.1378974491941563, "y": 2.401515014216116 }, { "x": -2.3609278108984597, "y": 2.328421228896687 }, { "x": -2.3609278108984455, "y": 2.093718771103269 }, { "x": -2.137897449194128, "y": 2.0206249857838543 }, { "x": -1.9989800000000173, "y": 2.209799999999987 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -5.514187600000014, "y": 2.8206699999999927 }, { "x": -5.664816929249724, "y": 2.9693983558838823 }, { "x": -5.814181623559577, "y": 2.8194000000000017 }, { "x": -5.664816929249724, "y": 2.669401644116121 }, { "x": -5.514187600000014, "y": 2.8181299999999965 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.41910000000000025} pcbY={5.9911} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="U70"/>
    <courtyardoutline outline={[{ "x": -5.443804700000001, "y": 5.456504699999996 }, { "x": 5.443804699999987, "y": 5.456504699999996 }, { "x": 5.443804699999987, "y": -5.456504699999996 }, { "x": -5.443804700000001, "y": -5.456504699999996 }, { "x": -5.443804700000001, "y": 5.456504699999996 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"PCM2912APJTR"} supplierPartNumbers={{ "jlcpcb": ["C475497"] }} pinAttributes={{ "pin1": { "requiresGround": true }, "pin2": { "requiresPower": true }, "pin14": { "doNotConnect": true } }}/>
    <chip name="U71" pcbX={42} pcbY={-29} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C7717.obj?uuid=44ed5406dd034a458721bd52114b4c83&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -0.000012699999842880061, y: 0.000012699999842880061, z: 0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["G1", "pin1", "1", "imported_pcb_port_344"], "pin2": ["OUTL_P", "pin2", "2", "imported_pcb_port_345"], "pin3": ["PVDD_L", "pin3", "3", "imported_pcb_port_346"], "pin4": ["PGND_L", "pin4", "4", "imported_pcb_port_347"], "pin5": ["OUTL_N", "pin5", "5", "imported_pcb_port_348"], "pin6": ["NC6", "pin6", "6", "imported_pcb_port_349"], "pin7": ["SDL_N", "pin7", "7", "imported_pcb_port_350"], "pin8": ["SDR_N", "pin8", "8", "imported_pcb_port_351"], "pin9": ["AVDD", "pin9", "9", "imported_pcb_port_352"], "pin10": ["NC10", "pin10", "10", "imported_pcb_port_353"], "pin11": ["OUTR_N", "pin11", "11", "imported_pcb_port_354"], "pin12": ["PGND_R", "pin12", "12", "imported_pcb_port_355"], "pin13": ["PVDD_R", "pin13", "13", "imported_pcb_port_356"], "pin14": ["OUTR_P", "pin14", "14", "imported_pcb_port_357"], "pin15": ["G0", "pin15", "15", "imported_pcb_port_358"], "pin16": ["INR_P", "pin16", "16", "imported_pcb_port_359"], "pin17": ["INR_N", "pin17", "17", "imported_pcb_port_360"], "pin18": ["AGND", "pin18", "18", "imported_pcb_port_361"], "pin19": ["INL_N", "pin19", "19", "imported_pcb_port_362"], "pin20": ["INL_P", "pin20", "20", "imported_pcb_port_363"], "pin21": ["EP_GND", "pin21", "21", "imported_pcb_port_364"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_344", "pin1"]} pcbX="-1.90754mm" pcbY="0.999998mm" layer="top" coveredWithSolderMask={false} width="0.6649974mm" height="0.2800096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_345", "pin2"]} pcbX="-1.90754mm" pcbY="0.499872mm" layer="top" coveredWithSolderMask={false} width="0.6649974mm" height="0.2800096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_346", "pin3"]} pcbX="-1.90754mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.6649974mm" height="0.2800096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_347", "pin4"]} pcbX="-1.90754mm" pcbY="-0.500126mm" layer="top" coveredWithSolderMask={false} width="0.6649974mm" height="0.2800096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_348", "pin5"]} pcbX="-1.90754mm" pcbY="-0.999998mm" layer="top" coveredWithSolderMask={false} width="0.6649974mm" height="0.2800096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_349", "pin6"]} pcbX="-0.999998mm" pcbY="-1.90754mm" layer="top" coveredWithSolderMask={false} width="0.2800096mm" height="0.6649974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_350", "pin7"]} pcbX="-0.499872mm" pcbY="-1.90754mm" layer="top" coveredWithSolderMask={false} width="0.2800096mm" height="0.6649974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_351", "pin8"]} pcbX="0mm" pcbY="-1.90754mm" layer="top" coveredWithSolderMask={false} width="0.2800096mm" height="0.6649974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_352", "pin9"]} pcbX="0.500126mm" pcbY="-1.90754mm" layer="top" coveredWithSolderMask={false} width="0.2800096mm" height="0.6649974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_353", "pin10"]} pcbX="0.999998mm" pcbY="-1.90754mm" layer="top" coveredWithSolderMask={false} width="0.2800096mm" height="0.6649974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_354", "pin11"]} pcbX="1.90754mm" pcbY="-0.999998mm" layer="top" coveredWithSolderMask={false} width="0.6649974mm" height="0.2800096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_355", "pin12"]} pcbX="1.90754mm" pcbY="-0.500126mm" layer="top" coveredWithSolderMask={false} width="0.6649974mm" height="0.2800096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_356", "pin13"]} pcbX="1.90754mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.6649974mm" height="0.2800096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_357", "pin14"]} pcbX="1.90754mm" pcbY="0.499872mm" layer="top" coveredWithSolderMask={false} width="0.6649974mm" height="0.2800096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_358", "pin15"]} pcbX="1.90754mm" pcbY="0.999998mm" layer="top" coveredWithSolderMask={false} width="0.6649974mm" height="0.2800096mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_359", "pin16"]} pcbX="0.999998mm" pcbY="1.90754mm" layer="top" coveredWithSolderMask={false} width="0.279908mm" height="0.6649974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_360", "pin17"]} pcbX="0.500126mm" pcbY="1.90754mm" layer="top" coveredWithSolderMask={false} width="0.279908mm" height="0.6649974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_361", "pin18"]} pcbX="0mm" pcbY="1.90754mm" layer="top" coveredWithSolderMask={false} width="0.279908mm" height="0.6649974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_362", "pin19"]} pcbX="-0.499872mm" pcbY="1.90754mm" layer="top" coveredWithSolderMask={false} width="0.279908mm" height="0.6649974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_363", "pin20"]} pcbX="-0.999998mm" pcbY="1.90754mm" layer="top" coveredWithSolderMask={false} width="0.279908mm" height="0.6649974mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_364", "pin21"]} pcbX="0mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="2.6999946mm" height="2.6999946mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 1.3305027999998629, "y": 2.0761959999999817 }, { "x": 2.0761959999999817, "y": 2.0761959999999817 }, { "x": 2.0761959999999817, "y": 1.3305027999999766 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3305027999998629, "y": -2.076195999999868 }, { "x": 2.0761959999999817, "y": -2.076195999999868 }, { "x": 2.0761959999999817, "y": -1.3305027999999766 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3305027999999766, "y": 2.0761959999999817 }, { "x": -2.0761960000000954, "y": 2.0761959999999817 }, { "x": -2.0761960000000954, "y": 1.3305027999999766 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3305027999999766, "y": -2.076195999999868 }, { "x": -2.0761960000000954, "y": -2.076195999999868 }, { "x": -2.0761960000000954, "y": -1.3305027999999766 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-2.4129999999999967} pcbY={1.9050000000000011} radius={0.07493} layer="top" strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.12700000000000244} pcbY={3.235199999999999} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="U71"/>
    <courtyardoutline outline={[{ "x": -2.4900387000001274, "y": 2.4900387000000137 }, { "x": 2.4900387000001274, "y": 2.4900387000000137 }, { "x": 2.4900387000001274, "y": -2.4900387000000137 }, { "x": -2.4900387000001274, "y": -2.4900387000000137 }, { "x": -2.4900387000001274, "y": 2.4900387000000137 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"TPA2012D2RTJR"} supplierPartNumbers={{ "jlcpcb": ["C7717"] }} pinAttributes={{ "pin3": { "requiresPower": true }, "pin4": { "requiresGround": true }, "pin6": { "doNotConnect": true }, "pin10": { "doNotConnect": true } }}/>
    <capacitor name="C700" pcbX={28} pcbY={-10.4} pcbRotation="180deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_366", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_365", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012699999999998823} pcbY={1.7111999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="180deg" layer="top" text="C700"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C701" pcbX={37} pcbY={-17.5} pcbRotation="270deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_368", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_367", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012699999999998823} pcbY={1.711199999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="270deg" layer="top" text="C701"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C702" pcbX={42} pcbY={-11.6} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_370", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_369", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={1.7111999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C702"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C703" pcbX={42} pcbY={-8.8} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_372", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_371", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={1.7111999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C703"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C704" pcbX={37} pcbY={-2.5} pcbRotation="90deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_374", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_373", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012699999999999712} pcbY={-1.711199999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="90deg" layer="top" text="C704"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C705" pcbX={28} pcbY={-7.8} pcbRotation="180deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_376", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_375", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000607 }, { "x": -1.080160400000068, "y": 0.7101078000000607 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001195 }, { "x": 1.080236599999921, "y": 0.7096252000001178 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000643 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000000986 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001178 }, { "x": 1.299277109074751, "y": 0.6188693482574754 }, { "x": 1.3900149999998348, "y": 0.39977060000000986 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003966 }, { "x": -1.2991934705021322, "y": 0.6193339880503581 }, { "x": -1.0801096000000143, "y": 0.7101078000000607 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012699999999998823} pcbY={1.7112000000000007} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="180deg" layer="top" text="C705"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000145 }, { "x": 1.350023199999896, "y": 0.6999991000000128 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000145 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C740" pcbX={39} pcbY={-24.5} pcbRotation="90deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_378", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_377", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012699999999998823} pcbY={1.711199999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="90deg" layer="top" text="C740"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C741" pcbX={41} pcbY={-24.5} pcbRotation="90deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_380", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_379", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012699999999998823} pcbY={1.711199999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="90deg" layer="top" text="C741"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C742" pcbX={43} pcbY={-24.5} pcbRotation="90deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_382", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_381", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012699999999998823} pcbY={1.711199999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="90deg" layer="top" text="C742"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C743" pcbX={45} pcbY={-24.5} pcbRotation="90deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_384", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_383", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012699999999998823} pcbY={-1.711199999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="90deg" layer="top" text="C743"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C744" pcbX={37.8} pcbY={-29} pcbRotation="180deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_386", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_385", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999387, "y": 0.7101078000000598 }, { "x": -1.080160400000075, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989126, "y": 0.7096252000001186 }, { "x": 1.080236599999914, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000757, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998277, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999974, "y": 0.7096252000001186 }, { "x": 1.299277109074744, "y": 0.6188693482574763 }, { "x": 1.3900149999998277, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000757, "y": 0.40022780000003877 }, { "x": -1.2991934705021393, "y": 0.6193339880503572 }, { "x": -1.0801096000000214, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000009481} pcbY={1.7112000000000016} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="180deg" layer="top" text="C744"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000167, "y": 0.6999991000000136 }, { "x": 1.3500231999998888, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000167, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C745" pcbX={46.2} pcbY={-29} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_388", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_387", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={1.7112000000000016} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C745"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C746" pcbX={42.5} pcbY={-32.8} pcbRotation="270deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1525.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_390", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_389", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.49753519999990203 }, { "x": -0.22138640000002852, "y": 0.49753519999990203 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.34724340000002485 }, { "x": -0.8738108000000011, "y": 0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.4996433999999681 }, { "x": -0.721385400000031, "y": -0.4996433999999681 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.4975097999999889 }, { "x": 0.22138639999991483, "y": -0.4975097999999889 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.49961800000005496 }, { "x": 0.7213853999999174, "y": 0.49961800000005496 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.34726880000005167 }, { "x": 0.8738108000000011, "y": -0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.4996433999998544 }, { "x": 0.829148473452733, "y": 0.4550064734527268 }, { "x": 0.8737853999998606, "y": 0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.3451606000000993 }, { "x": 0.829148473452733, "y": -0.4529236734526876 }, { "x": 0.7213853999999174, "y": -0.49756059999992885 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.4996433999997407 }, { "x": -0.829148473452733, "y": -0.45500647345261314 }, { "x": -0.8737853999999743, "y": -0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000993 }, { "x": -0.829148473452733, "y": 0.45292367345280127 }, { "x": -0.721385400000031, "y": 0.49756060000004254 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012700000000002376} pcbY={1.5080000000000027} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="270deg" layer="top" text="C746"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} capacitance={1e-7} manufacturerPartNumber={"CL05B104KO5NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C747" pcbX={46.5} pcbY={-33.3} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15850.obj?uuid=b87ab0c5465a48b3a1c9a6dac8d30bc5&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.65 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_392", "pin2"]} pcbX="0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_391", "pin1"]} pcbX="-0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": 0.9036049999999705 }, { "x": 0.4011929999999211, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.4011929999999211, "y": -0.9036049999999705 }, { "x": 1.8111977999999453, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635978000000023, "y": -0.7512050000000272 }, { "x": 1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": 0.9036049999999705 }, { "x": -0.40119300000003477, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.40119300000003477, "y": -0.9036049999999705 }, { "x": -1.811197800000059, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": -0.7512050000000272 }, { "x": -1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": -0.9036049999997431 }, { "x": 1.918960873452761, "y": -0.8589680734526155 }, { "x": 1.9635977999998886, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635977999998886, "y": 0.7512050000000272 }, { "x": 1.918960873452761, "y": 0.8589680734527292 }, { "x": 1.8111977999999453, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": -0.9036049999997431 }, { "x": -1.9189608734528747, "y": -0.8589680734526155 }, { "x": -1.9635978000000023, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": 0.7512050000000272 }, { "x": -1.9189608734528747, "y": 0.8589680734527292 }, { "x": -1.811197800000059, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012700000000002376} pcbY={1.9144000000000005} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C747"/>
    <courtyardoutline outline={[{ "x": -1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": 0.9250050000000556 }]} layer="top"/>
          </footprint>} capacitance={0.00001} manufacturerPartNumber={"CL21A106KAYNNNE"} supplierPartNumbers={{ "jlcpcb": ["C15850"] }}/>
    <resistor name="R740" pcbX={39.5} pcbY={-33.1} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25741.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_394", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_393", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={-1.5080000000000027} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R740"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={100000} manufacturerPartNumber={"0402WGF1003TCE"} supplierPartNumbers={{ "jlcpcb": ["C25741"] }}/>
    <capacitor name="C706" pcbX={32} pcbY={-18.9} pcbRotation="270deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C53308501.obj?uuid=b87ab0c5465a48b3a1c9a6dac8d30bc5&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.65 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_396", "pin2"]} pcbX="0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_395", "pin1"]} pcbX="-0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": 0.9036049999999776 }, { "x": 0.4011929999999211, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.4011929999999211, "y": -0.9036049999999669 }, { "x": 1.8111977999999453, "y": -0.9036049999999669 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635978000000023, "y": -0.7512050000000237 }, { "x": 1.9635978000000023, "y": 0.7512050000000343 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": 0.9036049999999705 }, { "x": -0.40119300000003477, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.40119300000003477, "y": -0.9036049999999669 }, { "x": -1.811197800000059, "y": -0.9036049999999669 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": -0.7512050000000237 }, { "x": -1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": -0.9036049999997395 }, { "x": 1.918960873452761, "y": -0.858968073452612 }, { "x": 1.9635977999998886, "y": -0.7512050000000237 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635977999998886, "y": 0.7512050000000343 }, { "x": 1.918960873452761, "y": 0.8589680734527363 }, { "x": 1.8111977999999453, "y": 0.9036049999998639 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": -0.9036049999997395 }, { "x": -1.9189608734528747, "y": -0.858968073452612 }, { "x": -1.9635978000000023, "y": -0.7512050000000237 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": 0.7512050000000272 }, { "x": -1.9189608734528747, "y": 0.8589680734527292 }, { "x": -1.811197800000059, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012699999999998823} pcbY={1.9144000000000005} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="270deg" layer="top" text="C706"/>
    <courtyardoutline outline={[{ "x": -1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": 0.9250050000000627 }, { "x": 1.9550003999999035, "y": -0.925005000000052 }, { "x": -1.9550003999999035, "y": -0.925005000000052 }, { "x": -1.9550003999999035, "y": 0.9250050000000556 }]} layer="top"/>
          </footprint>} capacitance={0.0000033} manufacturerPartNumber={"FCC0805B335K250FT"} supplierPartNumbers={{ "jlcpcb": ["C53308501"] }}/>
    <capacitor name="C707" pcbX={35} pcbY={-17.5} pcbRotation="270deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1525.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_398", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_397", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.49753519999990203 }, { "x": -0.22138640000002852, "y": 0.49753519999990203 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.34724340000002485 }, { "x": -0.8738108000000011, "y": 0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.4996433999999681 }, { "x": -0.721385400000031, "y": -0.4996433999999681 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.4975097999999889 }, { "x": 0.22138639999991483, "y": -0.4975097999999889 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.49961800000005496 }, { "x": 0.7213853999999174, "y": 0.49961800000005496 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.34726880000005167 }, { "x": 0.8738108000000011, "y": -0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.4996433999998544 }, { "x": 0.829148473452733, "y": 0.4550064734527268 }, { "x": 0.8737853999998606, "y": 0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.3451606000000993 }, { "x": 0.829148473452733, "y": -0.4529236734526876 }, { "x": 0.7213853999999174, "y": -0.49756059999992885 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.4996433999997407 }, { "x": -0.829148473452733, "y": -0.45500647345261314 }, { "x": -0.8737853999999743, "y": -0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000993 }, { "x": -0.829148473452733, "y": 0.45292367345280127 }, { "x": -0.721385400000031, "y": 0.49756060000004254 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012699999999998823} pcbY={1.5080000000000027} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="270deg" layer="top" text="C707"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} capacitance={1e-7} manufacturerPartNumber={"CL05B104KO5NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C708" pcbX={31} pcbY={-16.1} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1546.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_400", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_399", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.49753519999990203 }, { "x": -0.22138640000002852, "y": 0.49753519999990203 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.34724340000002485 }, { "x": -0.8738108000000011, "y": 0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.4996433999999681 }, { "x": -0.721385400000031, "y": -0.4996433999999681 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.4975097999999889 }, { "x": 0.22138639999991483, "y": -0.4975097999999889 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.49961800000005496 }, { "x": 0.7213853999999174, "y": 0.49961800000005496 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.34726880000005167 }, { "x": 0.8738108000000011, "y": -0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.4996433999998544 }, { "x": 0.829148473452733, "y": 0.4550064734527268 }, { "x": 0.8737853999998606, "y": 0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.3451606000000993 }, { "x": 0.829148473452733, "y": -0.4529236734526876 }, { "x": 0.7213853999999174, "y": -0.49756059999992885 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.4996433999997407 }, { "x": -0.829148473452733, "y": -0.45500647345261314 }, { "x": -0.8737853999999743, "y": -0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000993 }, { "x": -0.829148473452733, "y": 0.45292367345280127 }, { "x": -0.721385400000031, "y": 0.49756060000004254 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012699999999998823} pcbY={1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C708"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} capacitance={1e-10} manufacturerPartNumber={"0402CG101J500NT"} supplierPartNumbers={{ "jlcpcb": ["C1546"] }}/>
    <capacitor name="C709" pcbX={33.2} pcbY={-16.1} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1546.obj?uuid=32fe2cf9314f444ca2785a33c2db7189&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.25 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_402", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_401", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": 0.49753519999990203 }, { "x": -0.22138640000002852, "y": 0.49753519999990203 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8738108000000011, "y": -0.34724340000002485 }, { "x": -0.8738108000000011, "y": 0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.22138640000002852, "y": -0.4996433999999681 }, { "x": -0.721385400000031, "y": -0.4996433999999681 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": -0.4975097999999889 }, { "x": 0.22138639999991483, "y": -0.4975097999999889 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22138639999991483, "y": 0.49961800000005496 }, { "x": 0.7213853999999174, "y": 0.49961800000005496 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8738108000000011, "y": 0.34726880000005167 }, { "x": 0.8738108000000011, "y": -0.3451606000000993 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.7213853999999174, "y": 0.4996433999998544 }, { "x": 0.829148473452733, "y": 0.4550064734527268 }, { "x": 0.8737853999998606, "y": 0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8737853999998606, "y": -0.3451606000000993 }, { "x": 0.829148473452733, "y": -0.4529236734526876 }, { "x": 0.7213853999999174, "y": -0.49756059999992885 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.721385400000031, "y": -0.4996433999997407 }, { "x": -0.829148473452733, "y": -0.45500647345261314 }, { "x": -0.8737853999999743, "y": -0.34724340000002485 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.8737853999999743, "y": 0.3451606000000993 }, { "x": -0.829148473452733, "y": 0.45292367345280127 }, { "x": -0.721385400000031, "y": 0.49756060000004254 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012700000000002376} pcbY={1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C709"/>
    <courtyardoutline outline={[{ "x": -0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": 0.5200019999999768 }, { "x": 0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": -0.5200019999999768 }, { "x": -0.9201154999999517, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} capacitance={1e-10} manufacturerPartNumber={"0402CG101J500NT"} supplierPartNumbers={{ "jlcpcb": ["C1546"] }}/>
    <resistor name="R700" pcbX={27.8} pcbY={-4.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25105.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_404", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_403", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.508} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R700"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={33} manufacturerPartNumber={"0402WGF330JTCE"} supplierPartNumbers={{ "jlcpcb": ["C25105"] }}/>
    <resistor name="R701" pcbX={27.8} pcbY={-6} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25105.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_406", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_405", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.508} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R701"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={33} manufacturerPartNumber={"0402WGF330JTCE"} supplierPartNumbers={{ "jlcpcb": ["C25105"] }}/>
    <resistor name="R702" pcbX={24} pcbY={-0.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25867.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_408", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_407", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.508} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R702"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={1500} manufacturerPartNumber={"0402WGF1501TCE"} supplierPartNumbers={{ "jlcpcb": ["C25867"] }}/>
    <resistor name="R703" pcbX={28} pcbY={-12.6} pcbRotation="270deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C26083.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_410", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_409", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={-1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="270deg" layer="top" text="R703"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={1000000} manufacturerPartNumber={"0402WGF1004TCE"} supplierPartNumbers={{ "jlcpcb": ["C26083"] }}/>
    <resistor name="R704" pcbX={33.8} pcbY={-2.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25741.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_412", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_411", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.508} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R704"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={100000} manufacturerPartNumber={"0402WGF1003TCE"} supplierPartNumbers={{ "jlcpcb": ["C25741"] }}/>
    <chip name="Y70" pcbX={23.5} pcbY={-12.4} pcbRotation="270deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C596830.obj?uuid=7facee1f666f40b8a69c3f4540a62a32&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0.000012699999956566899, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["pin1", "pos", "left", "X1", "1", "imported_pcb_port_413"], "pin2": ["pin2", "neg", "right", "X2", "2", "imported_pcb_port_414"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_414", "pin2"]} pcbX="4.75mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="5.6mm" height="2.1mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_413", "pin1"]} pcbX="-4.75mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="5.6mm" height="2.1mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -5.850127999999927, "y": -2.3999952000000384 }, { "x": 5.849874000000112, "y": -2.400020599999948 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -5.850127999999928, "y": 2.3999698000000045 }, { "x": -5.850127999999928, "y": 0.8999727999999969 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -5.850127999999928, "y": 2.3999951999999176 }, { "x": 5.849874000000112, "y": 2.399995199999921 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -5.850102600000015, "y": -0.9000490000000845 }, { "x": -5.850102600000014, "y": -2.400046000000092 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 5.849848600000085, "y": 2.399969800000008 }, { "x": 5.849848600000085, "y": 0.8999728000000005 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 5.849848600000085, "y": -0.9000490000000809 }, { "x": 5.849848600000085, "y": -2.4000460000000885 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.008508999999998323} pcbY={3.387599999999999} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="270deg" layer="top" text="Y70"/>
    <courtyardoutline outline={[{ "x": -7.8, "y": 2.6999999999999993 }, { "x": 7.8000000000000025, "y": 2.6999999999999993 }, { "x": 7.799999999999999, "y": -2.700000000000003 }, { "x": -7.800000000000001, "y": -2.700000000000003 }, { "x": -7.8, "y": 2.6999999999999993 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"ABLS2-6.000MHZ-D4Y-T"} supplierPartNumbers={{ "jlcpcb": ["C596830"] }}/>
    <capacitor name="C710" pcbX={19.1} pcbY={-7.65} pcbRotation="180deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1653.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_416", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_415", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998648 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000607 }, { "x": -1.080160400000068, "y": 0.7101078000000607 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001195 }, { "x": 1.080236599999921, "y": 0.7096252000001195 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000643 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001163 }, { "x": 1.3900149999998348, "y": -0.400253199999951 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001195 }, { "x": 1.299277109074751, "y": 0.6188693482574772 }, { "x": 1.3900149999998348, "y": 0.39977060000001163 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012475 }, { "x": 1.2992681283295724, "y": -0.6192847283296024 }, { "x": 1.080185799999981, "y": -0.7100315999998648 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003966 }, { "x": -1.2991934705021322, "y": 0.6193339880503581 }, { "x": -1.0801096000000143, "y": 0.7101078000000607 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012699999999998823} pcbY={1.7112000000000007} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="180deg" layer="top" text="C710"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000145 }, { "x": 1.350023199999896, "y": 0.6999991000000145 }, { "x": 1.350023199999896, "y": -0.6999991000000128 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000145 }]} layer="top"/>
          </footprint>} capacitance={2.2e-11} manufacturerPartNumber={"CL10C220JB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1653"] }}/>
    <capacitor name="C711" pcbX={19.1} pcbY={-17.15} pcbRotation="180deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1653.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_418", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_417", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012699999999998823} pcbY={-1.7111999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="180deg" layer="top" text="C711"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={2.2e-11} manufacturerPartNumber={"CL10C220JB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1653"] }}/>
    <resistor name="R720" pcbX={44.5} pcbY={-14.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C22978.obj?uuid=6bd5cd867e9542ebae21caaf5d2d4c4d&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 90 }} modelOriginPosition={{ x: -0.004999999999999977, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_420", "pin2"]} pcbX="0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_419", "pin1"]} pcbX="-0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.42621199999996406, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": 0.6606031999999686 }, { "x": 0.42621199999996406, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.42621200000007775, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": 0.6606031999999686 }, { "x": -0.42621200000007775, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012700000000002376} pcbY={-1.6603999999999992} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R720"/>
    <courtyardoutline outline={[{ "x": -1.4066016999998965, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": 0.6820032000000538 }]} layer="top"/>
          </footprint>} resistance={3300} manufacturerPartNumber={"0603WAF3301T5E"} supplierPartNumbers={{ "jlcpcb": ["C22978"] }}/>
    <resistor name="R721" pcbX={45} pcbY={-9} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C22978.obj?uuid=6bd5cd867e9542ebae21caaf5d2d4c4d&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 90 }} modelOriginPosition={{ x: -0.004999999999999977, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_422", "pin2"]} pcbX="0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_421", "pin1"]} pcbX="-0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.42621199999996406, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": 0.6606031999999686 }, { "x": 0.42621199999996406, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.42621200000007775, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": 0.6606031999999686 }, { "x": -0.42621200000007775, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={1.6604} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R721"/>
    <courtyardoutline outline={[{ "x": -1.4066016999998965, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": 0.6820032000000538 }]} layer="top"/>
          </footprint>} resistance={3300} manufacturerPartNumber={"0603WAF3301T5E"} supplierPartNumbers={{ "jlcpcb": ["C22978"] }}/>
    <resistor name="R722" pcbX={56} pcbY={-7} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C22978.obj?uuid=6bd5cd867e9542ebae21caaf5d2d4c4d&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 90 }} modelOriginPosition={{ x: -0.004999999999999977, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_424", "pin2"]} pcbX="0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_423", "pin1"]} pcbX="-0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.42621199999996406, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": 0.6606031999999686 }, { "x": 0.42621199999996406, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.42621200000007775, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": 0.6606031999999686 }, { "x": -0.42621200000007775, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={1.6604} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R722"/>
    <courtyardoutline outline={[{ "x": -1.4066016999998965, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": 0.6820032000000538 }]} layer="top"/>
          </footprint>} resistance={3300} manufacturerPartNumber={"0603WAF3301T5E"} supplierPartNumbers={{ "jlcpcb": ["C22978"] }}/>
    <resistor name="R723" pcbX={56} pcbY={-18.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C22978.obj?uuid=6bd5cd867e9542ebae21caaf5d2d4c4d&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 90 }} modelOriginPosition={{ x: -0.004999999999999977, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_426", "pin2"]} pcbX="0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_425", "pin1"]} pcbX="-0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.42621199999996406, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": 0.6606031999999686 }, { "x": 0.42621199999996406, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.42621200000007775, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": 0.6606031999999686 }, { "x": -0.42621200000007775, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012700000000002376} pcbY={-1.6603999999999992} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R723"/>
    <courtyardoutline outline={[{ "x": -1.4066016999998965, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": 0.6820032000000538 }]} layer="top"/>
          </footprint>} resistance={3300} manufacturerPartNumber={"0603WAF3301T5E"} supplierPartNumbers={{ "jlcpcb": ["C22978"] }}/>
    <capacitor name="C722" pcbX={43} pcbY={-17.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C21122.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_428", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_427", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={1.7111999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C722"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={2.2e-8} manufacturerPartNumber={"CL10B223KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C21122"] }}/>
    <capacitor name="C723" pcbX={45} pcbY={-4.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C21122.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_430", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_429", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={1.7111999999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C723"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={2.2e-8} manufacturerPartNumber={"CL10B223KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C21122"] }}/>
    <resistor name="R724" pcbX={46.5} pcbY={-17.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25185.obj?uuid=6bd5cd867e9542ebae21caaf5d2d4c4d&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 90 }} modelOriginPosition={{ x: -0.004999999999999977, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_432", "pin2"]} pcbX="0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_431", "pin1"]} pcbX="-0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.42621199999996406, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": 0.6606031999999686 }, { "x": 0.42621199999996406, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.42621200000007775, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": 0.6606031999999686 }, { "x": -0.42621200000007775, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={1.6603999999999992} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R724"/>
    <courtyardoutline outline={[{ "x": -1.4066016999998965, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": 0.6820032000000538 }]} layer="top"/>
          </footprint>} resistance={16} manufacturerPartNumber={"0603WAF160JT5E"} supplierPartNumbers={{ "jlcpcb": ["C25185"] }}/>
    <resistor name="R725" pcbX={48.5} pcbY={-4.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25185.obj?uuid=6bd5cd867e9542ebae21caaf5d2d4c4d&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 90 }} modelOriginPosition={{ x: -0.004999999999999977, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_434", "pin2"]} pcbX="0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_433", "pin1"]} pcbX="-0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.42621199999996406, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": 0.6606031999999686 }, { "x": 0.42621199999996406, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.42621200000007775, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": 0.6606031999999686 }, { "x": -0.42621200000007775, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={1.6604} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R725"/>
    <courtyardoutline outline={[{ "x": -1.4066016999998965, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": 0.6820032000000538 }]} layer="top"/>
          </footprint>} resistance={16} manufacturerPartNumber={"0603WAF160JT5E"} supplierPartNumbers={{ "jlcpcb": ["C25185"] }}/>
    <resistor name="R730" pcbX={39.5} pcbY={-18.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C11702.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_436", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_435", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R730"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={1000} manufacturerPartNumber={"0402WGF1001TCE"} supplierPartNumbers={{ "jlcpcb": ["C11702"] }}/>
    <capacitor name="C730" pcbX={39.5} pcbY={-21.5} pcbRotation="90deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C21120.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_438", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_437", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012699999999998823} pcbY={1.711199999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="90deg" layer="top" text="C730"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={2.2e-7} manufacturerPartNumber={"CL10B224KA8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C21120"] }}/>
    <capacitor name="C731" pcbX={42.7} pcbY={-20.7} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C53308501.obj?uuid=b87ab0c5465a48b3a1c9a6dac8d30bc5&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.65 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_440", "pin2"]} pcbX="0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_439", "pin1"]} pcbX="-0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": 0.9036049999999705 }, { "x": 0.4011929999999211, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.4011929999999211, "y": -0.9036049999999705 }, { "x": 1.8111977999999453, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635978000000023, "y": -0.7512050000000272 }, { "x": 1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": 0.9036049999999705 }, { "x": -0.40119300000003477, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.40119300000003477, "y": -0.9036049999999705 }, { "x": -1.811197800000059, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": -0.7512050000000272 }, { "x": -1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": -0.9036049999997431 }, { "x": 1.918960873452761, "y": -0.8589680734526155 }, { "x": 1.9635977999998886, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635977999998886, "y": 0.7512050000000272 }, { "x": 1.918960873452761, "y": 0.8589680734527292 }, { "x": 1.8111977999999453, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": -0.9036049999997431 }, { "x": -1.9189608734528747, "y": -0.8589680734526155 }, { "x": -1.9635978000000023, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": 0.7512050000000272 }, { "x": -1.9189608734528747, "y": 0.8589680734527292 }, { "x": -1.811197800000059, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012700000000002376} pcbY={1.9144000000000005} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C731"/>
    <courtyardoutline outline={[{ "x": -1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": 0.9250050000000556 }]} layer="top"/>
          </footprint>} capacitance={0.0000033} manufacturerPartNumber={"FCC0805B335K250FT"} supplierPartNumbers={{ "jlcpcb": ["C53308501"] }}/>
    <chip name="U72" pcbX={54} pcbY={-13} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C183097.obj?uuid=5377177da492449fa1a3111d646cac17&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 90 }} modelOriginPosition={{ x: -0.000012700000013410317, y: 0, z: -0.069083 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["INR_POS", "pin1", "1", "imported_pcb_port_441"], "pin2": ["INR_NEG", "pin2", "2", "imported_pcb_port_442"], "pin3": ["OUTR", "pin3", "3", "imported_pcb_port_443"], "pin4": ["GND1", "pin4", "4", "imported_pcb_port_444"], "pin5": ["N_MUTE", "pin5", "5", "imported_pcb_port_445"], "pin6": ["VSS", "pin6", "6", "imported_pcb_port_446"], "pin7": ["CN", "pin7", "7", "imported_pcb_port_447"], "pin8": ["CP", "pin8", "8", "imported_pcb_port_448"], "pin9": ["VDD", "pin9", "9", "imported_pcb_port_449"], "pin10": ["GND2", "pin10", "10", "imported_pcb_port_450"], "pin11": ["UVP", "pin11", "11", "imported_pcb_port_451"], "pin12": ["OUTL", "pin12", "12", "imported_pcb_port_452"], "pin13": ["INL_NEG", "pin13", "13", "imported_pcb_port_453"], "pin14": ["INL_POS", "pin14", "14", "imported_pcb_port_454"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_441", "pin1"]} pcbX="-1.95mm" pcbY="-2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_442", "pin2"]} pcbX="-1.3mm" pcbY="-2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_443", "pin3"]} pcbX="-0.65mm" pcbY="-2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_444", "pin4"]} pcbX="0mm" pcbY="-2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_445", "pin5"]} pcbX="0.65mm" pcbY="-2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_446", "pin6"]} pcbX="1.3mm" pcbY="-2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_447", "pin7"]} pcbX="1.95mm" pcbY="-2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_448", "pin8"]} pcbX="1.95mm" pcbY="2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_449", "pin9"]} pcbX="1.3mm" pcbY="2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_450", "pin10"]} pcbX="0.65mm" pcbY="2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_451", "pin11"]} pcbX="0mm" pcbY="2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_452", "pin12"]} pcbX="-0.65mm" pcbY="2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_453", "pin13"]} pcbX="-1.3mm" pcbY="2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_454", "pin14"]} pcbX="-1.95mm" pcbY="2.9mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.5mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 2.4999949999999984, "y": 1.7432782000000202 }, { "x": 2.4999949999999984, "y": -1.7401539999999898 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.5146000000000015, "y": 0.6858000000000004 }, { "x": -2.5146000000000015, "y": 1.7432782000000202 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.5146000000000015, "y": -1.6001999999999867 }, { "x": -2.5146000000000015, "y": -0.6857999999999862 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.5146000000000015, "y": -1.7401539999999898 }, { "x": 2.4999949999999984, "y": -1.7401539999999898 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.5146000000000015, "y": 1.7432782000000202 }, { "x": 2.4999949999999984, "y": 1.7432782000000202 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -2.5146000000000015, "y": 0.6858000000000004 }, { "x": -2.302676160404161, "y": 0.6522345432183414 }, { "x": -2.111496906568547, "y": 0.554823832406484 }, { "x": -1.9597761937004918, "y": 0.40310310552706596 }, { "x": -1.862365500543973, "y": 0.2119238426956116 }, { "x": -1.8288000633334178, "y": 0 }, { "x": -1.862365500543973, "y": -0.2119238426955974 }, { "x": -1.9597761937004918, "y": -0.40310310552705175 }, { "x": -2.111496906568547, "y": -0.5548238324064698 }, { "x": -2.302676160404161, "y": -0.6522345432183272 }, { "x": -2.5146000000000015, "y": -0.6857999999999862 }]} strokeWidth={0.1}/>
    <silkscreencircle pcbX={-1.6299941999999987} pcbY={-1.1100054000000004} radius={0.199898} layer="top" strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={4.6576} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="U72"/>
    <courtyardoutline outline={[{ "x": -2.749994999999984, "y": 3.9000943000000063 }, { "x": 2.7499949999999984, "y": 3.9000943000000063 }, { "x": 2.7499949999999984, "y": -3.900094299999992 }, { "x": -2.749994999999984, "y": -3.900094299999992 }, { "x": -2.749994999999984, "y": 3.9000943000000063 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"TPA6138A2PWR"} supplierPartNumbers={{ "jlcpcb": ["C183097"] }} pinAttributes={{ "pin4": { "requiresGround": true }, "pin9": { "requiresPower": true }, "pin10": { "requiresGround": true }, "pin11": { "doNotConnect": true } }}/>
    <chip name="U73" pcbX={64} pcbY={-23.5} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C404027.obj?uuid=460193f9bf2d42e58cf3c2f675b07dc6&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 180 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.049083 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["IN", "pin1", "1", "imported_pcb_port_455"], "pin2": ["GND", "pin2", "2", "imported_pcb_port_456"], "pin3": ["EN", "pin3", "3", "imported_pcb_port_457"], "pin4": ["NC", "pin4", "4", "imported_pcb_port_458"], "pin5": ["OUT", "pin5", "5", "imported_pcb_port_459"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_459", "pin5"]} pcbX="-1.300099mm" pcbY="-0.94996mm" layer="top" coveredWithSolderMask={false} width="1.0999978mm" height="0.5999988mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_458", "pin4"]} pcbX="-1.300099mm" pcbY="0.94996mm" layer="top" coveredWithSolderMask={false} width="1.0999978mm" height="0.5999988mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_457", "pin3"]} pcbX="1.300099mm" pcbY="0.94996mm" layer="top" coveredWithSolderMask={false} width="1.0999978mm" height="0.5999988mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_456", "pin2"]} pcbX="1.300099mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.0999978mm" height="0.5999988mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_455", "pin1"]} pcbX="1.300099mm" pcbY="-0.94996mm" layer="top" coveredWithSolderMask={false} width="1.0999978mm" height="0.5999988mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.8999728000000005, "y": -1.404111999999941 }, { "x": 0.8999728000000005, "y": -1.5500604000000067 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8999728000000005, "y": -0.45412660000010874 }, { "x": 0.8999728000000005, "y": -0.4958079999998972 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8999728000000005, "y": 0.4958079999998972 }, { "x": 0.8999728000000005, "y": 0.45415200000002187 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.8999728000000005, "y": 1.5499587999998994 }, { "x": 0.8999728000000005, "y": 1.404111999999941 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.9000489999999672, "y": -1.404111999999941 }, { "x": -0.9000489999999672, "y": -1.5500604000000067 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.9000489999999672, "y": 0.4958079999998972 }, { "x": -0.9000489999999672, "y": -0.4958334000000377 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.9000489999999672, "y": 1.5499587999998994 }, { "x": -0.9000489999999672, "y": 1.4040866000000278 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.9000489999999672, "y": 1.5499587999998994 }, { "x": 0.8999728000000005, "y": 1.5499587999998994 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.9000489999999672, "y": -1.5500604000000067 }, { "x": 0.8999728000000005, "y": -1.5500604000000067 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012319000000005076} pcbY={2.562353999999999} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="U73"/>
    <courtyardoutline outline={[{ "x": -2.1000978999999234, "y": 1.6999843999999484 }, { "x": 2.1000978999999234, "y": 1.6999843999999484 }, { "x": 2.1000978999999234, "y": -1.7000097999999753 }, { "x": -2.1000978999999234, "y": -1.7000097999999753 }, { "x": -2.1000978999999234, "y": 1.6999843999999484 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"TLV75533PDBVR"} supplierPartNumbers={{ "jlcpcb": ["C404027"] }} pinAttributes={{ "pin2": { "requiresGround": true }, "pin4": { "doNotConnect": true } }}/>
    <capacitor name="C720" pcbX={47} pcbY={-12} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C326581.obj?uuid=b87ab0c5465a48b3a1c9a6dac8d30bc5&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.65 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_461", "pin2"]} pcbX="0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_460", "pin1"]} pcbX="-0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": 0.9036049999999705 }, { "x": 0.4011929999999211, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.4011929999999211, "y": -0.9036049999999705 }, { "x": 1.8111977999999453, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635978000000023, "y": -0.7512050000000272 }, { "x": 1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": 0.9036049999999705 }, { "x": -0.40119300000003477, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.40119300000003477, "y": -0.9036049999999705 }, { "x": -1.811197800000059, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": -0.7512050000000272 }, { "x": -1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": -0.9036049999997431 }, { "x": 1.918960873452761, "y": -0.8589680734526155 }, { "x": 1.9635977999998886, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635977999998886, "y": 0.7512050000000272 }, { "x": 1.918960873452761, "y": 0.8589680734527292 }, { "x": 1.8111977999999453, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": -0.9036049999997431 }, { "x": -1.9189608734528747, "y": -0.8589680734526155 }, { "x": -1.9635978000000023, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": 0.7512050000000272 }, { "x": -1.9189608734528747, "y": 0.8589680734527292 }, { "x": -1.811197800000059, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012700000000002376} pcbY={1.9144000000000005} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C720"/>
    <courtyardoutline outline={[{ "x": -1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": 0.9250050000000556 }]} layer="top"/>
          </footprint>} capacitance={0.0000022} manufacturerPartNumber={"CC0805KKX5R9BB225"} supplierPartNumbers={{ "jlcpcb": ["C326581"] }}/>
    <capacitor name="C721" pcbX={47} pcbY={-21.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C326581.obj?uuid=b87ab0c5465a48b3a1c9a6dac8d30bc5&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.65 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_463", "pin2"]} pcbX="0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_462", "pin1"]} pcbX="-0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": 0.9036049999999705 }, { "x": 0.4011929999999211, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.4011929999999211, "y": -0.9036049999999705 }, { "x": 1.8111977999999453, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635978000000023, "y": -0.7512050000000272 }, { "x": 1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": 0.9036049999999705 }, { "x": -0.40119300000003477, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.40119300000003477, "y": -0.9036049999999705 }, { "x": -1.811197800000059, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": -0.7512050000000272 }, { "x": -1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": -0.9036049999997431 }, { "x": 1.918960873452761, "y": -0.8589680734526155 }, { "x": 1.9635977999998886, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635977999998886, "y": 0.7512050000000272 }, { "x": 1.918960873452761, "y": 0.8589680734527292 }, { "x": 1.8111977999999453, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": -0.9036049999997431 }, { "x": -1.9189608734528747, "y": -0.8589680734526155 }, { "x": -1.9635978000000023, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": 0.7512050000000272 }, { "x": -1.9189608734528747, "y": 0.8589680734527292 }, { "x": -1.811197800000059, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012700000000002376} pcbY={1.9144000000000005} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C721"/>
    <courtyardoutline outline={[{ "x": -1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": 0.9250050000000556 }]} layer="top"/>
          </footprint>} capacitance={0.0000022} manufacturerPartNumber={"CC0805KKX5R9BB225"} supplierPartNumbers={{ "jlcpcb": ["C326581"] }}/>
    <resistor name="R750" pcbX={49} pcbY={-9.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25744.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_465", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_464", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.508} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R750"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={10000} manufacturerPartNumber={"0402WGF1002TCE"} supplierPartNumbers={{ "jlcpcb": ["C25744"] }}/>
    <resistor name="R751" pcbX={49} pcbY={-16} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25744.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_467", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_466", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R751"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={10000} manufacturerPartNumber={"0402WGF1002TCE"} supplierPartNumbers={{ "jlcpcb": ["C25744"] }}/>
    <resistor name="R752" pcbX={51} pcbY={-7.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25744.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_469", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_468", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.508} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R752"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={10000} manufacturerPartNumber={"0402WGF1002TCE"} supplierPartNumbers={{ "jlcpcb": ["C25744"] }}/>
    <resistor name="R753" pcbX={51} pcbY={-18.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25744.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_471", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_470", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={-1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R753"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={10000} manufacturerPartNumber={"0402WGF1002TCE"} supplierPartNumbers={{ "jlcpcb": ["C25744"] }}/>
    <resistor name="R754" pcbX={52} pcbY={-5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C22859.obj?uuid=6bd5cd867e9542ebae21caaf5d2d4c4d&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 90 }} modelOriginPosition={{ x: -0.004999999999999977, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_473", "pin2"]} pcbX="0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_472", "pin1"]} pcbX="-0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.42621199999996406, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": 0.6606031999999686 }, { "x": 0.42621199999996406, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.42621200000007775, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": 0.6606031999999686 }, { "x": -0.42621200000007775, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={1.6604} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R754"/>
    <courtyardoutline outline={[{ "x": -1.4066016999998965, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": 0.6820032000000538 }]} layer="top"/>
          </footprint>} resistance={10} manufacturerPartNumber={"0603WAF100JT5E"} supplierPartNumbers={{ "jlcpcb": ["C22859"] }}/>
    <resistor name="R755" pcbX={52} pcbY={-21.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C22859.obj?uuid=6bd5cd867e9542ebae21caaf5d2d4c4d&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 90 }} modelOriginPosition={{ x: -0.004999999999999977, y: 0, z: -0.01 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_475", "pin2"]} pcbX="0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_474", "pin1"]} pcbX="-0.753364mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8064754mm" height="0.8640064mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.42621199999996406, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": -0.6606031999999686 }, { "x": 1.3850873999999749, "y": 0.6606031999999686 }, { "x": 0.42621199999996406, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.42621200000007775, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": -0.6606031999999686 }, { "x": -1.3850874000000886, "y": 0.6606031999999686 }, { "x": -0.42621200000007775, "y": 0.6606031999999686 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={1.6603999999999992} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R755"/>
    <courtyardoutline outline={[{ "x": -1.4066016999998965, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": 0.6820032000000538 }, { "x": 1.4066016999997828, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": -0.6820032000000538 }, { "x": -1.4066016999998965, "y": 0.6820032000000538 }]} layer="top"/>
          </footprint>} resistance={10} manufacturerPartNumber={"0603WAF100JT5E"} supplierPartNumbers={{ "jlcpcb": ["C22859"] }}/>
    <resistor name="R756" pcbX={57} pcbY={-21} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25741.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_477", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_476", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R756"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={100000} manufacturerPartNumber={"0402WGF1003TCE"} supplierPartNumbers={{ "jlcpcb": ["C25741"] }}/>
    <capacitor name="C750" pcbX={58.5} pcbY={-13} pcbRotation="270deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C15849.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_479", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_478", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012699999999998823} pcbY={1.711199999999998} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="270deg" layer="top" text="C750"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={0.000001} manufacturerPartNumber={"CL10A105KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C751" pcbX={59.5} pcbY={-17} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C326581.obj?uuid=b87ab0c5465a48b3a1c9a6dac8d30bc5&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.65 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_481", "pin2"]} pcbX="0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_480", "pin1"]} pcbX="-0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": 0.9036049999999705 }, { "x": 0.4011929999999211, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.4011929999999211, "y": -0.9036049999999705 }, { "x": 1.8111977999999453, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635978000000023, "y": -0.7512050000000272 }, { "x": 1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": 0.9036049999999705 }, { "x": -0.40119300000003477, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.40119300000003477, "y": -0.9036049999999705 }, { "x": -1.811197800000059, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": -0.7512050000000272 }, { "x": -1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": -0.9036049999997431 }, { "x": 1.918960873452761, "y": -0.8589680734526155 }, { "x": 1.9635977999998886, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635977999998886, "y": 0.7512050000000272 }, { "x": 1.918960873452761, "y": 0.8589680734527292 }, { "x": 1.8111977999999453, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": -0.9036049999997431 }, { "x": -1.9189608734528747, "y": -0.8589680734526155 }, { "x": -1.9635978000000023, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": 0.7512050000000272 }, { "x": -1.9189608734528747, "y": 0.8589680734527292 }, { "x": -1.811197800000059, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012700000000002376} pcbY={1.9144000000000005} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C751"/>
    <courtyardoutline outline={[{ "x": -1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": 0.9250050000000556 }]} layer="top"/>
          </footprint>} capacitance={0.0000022} manufacturerPartNumber={"CC0805KKX5R9BB225"} supplierPartNumbers={{ "jlcpcb": ["C326581"] }}/>
    <capacitor name="C752" pcbX={59.5} pcbY={-9} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C326581.obj?uuid=b87ab0c5465a48b3a1c9a6dac8d30bc5&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.65 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_483", "pin2"]} pcbX="0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_482", "pin1"]} pcbX="-0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": 0.9036049999999705 }, { "x": 0.4011929999999211, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.4011929999999211, "y": -0.9036049999999705 }, { "x": 1.8111977999999453, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635978000000023, "y": -0.7512050000000272 }, { "x": 1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": 0.9036049999999705 }, { "x": -0.40119300000003477, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.40119300000003477, "y": -0.9036049999999705 }, { "x": -1.811197800000059, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": -0.7512050000000272 }, { "x": -1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": -0.9036049999997431 }, { "x": 1.918960873452761, "y": -0.8589680734526155 }, { "x": 1.9635977999998886, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635977999998886, "y": 0.7512050000000272 }, { "x": 1.918960873452761, "y": 0.8589680734527292 }, { "x": 1.8111977999999453, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": -0.9036049999997431 }, { "x": -1.9189608734528747, "y": -0.8589680734526155 }, { "x": -1.9635978000000023, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": 0.7512050000000272 }, { "x": -1.9189608734528747, "y": 0.8589680734527292 }, { "x": -1.811197800000059, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012700000000002376} pcbY={1.9144000000000005} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C752"/>
    <courtyardoutline outline={[{ "x": -1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": 0.9250050000000556 }]} layer="top"/>
          </footprint>} capacitance={0.0000022} manufacturerPartNumber={"CC0805KKX5R9BB225"} supplierPartNumbers={{ "jlcpcb": ["C326581"] }}/>
    <capacitor name="C753" pcbX={68.5} pcbY={-24.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C326581.obj?uuid=b87ab0c5465a48b3a1c9a6dac8d30bc5&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.65 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_485", "pin2"]} pcbX="0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_484", "pin1"]} pcbX="-0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": 0.9036049999999705 }, { "x": 0.4011929999999211, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.4011929999999211, "y": -0.9036049999999705 }, { "x": 1.8111977999999453, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635978000000023, "y": -0.7512050000000272 }, { "x": 1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": 0.9036049999999705 }, { "x": -0.40119300000003477, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.40119300000003477, "y": -0.9036049999999705 }, { "x": -1.811197800000059, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": -0.7512050000000272 }, { "x": -1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": -0.9036049999997431 }, { "x": 1.918960873452761, "y": -0.8589680734526155 }, { "x": 1.9635977999998886, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635977999998886, "y": 0.7512050000000272 }, { "x": 1.918960873452761, "y": 0.8589680734527292 }, { "x": 1.8111977999999453, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": -0.9036049999997431 }, { "x": -1.9189608734528747, "y": -0.8589680734526155 }, { "x": -1.9635978000000023, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": 0.7512050000000272 }, { "x": -1.9189608734528747, "y": 0.8589680734527292 }, { "x": -1.811197800000059, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.01269999999999527} pcbY={1.9144000000000005} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C753"/>
    <courtyardoutline outline={[{ "x": -1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": 0.9250050000000556 }]} layer="top"/>
          </footprint>} capacitance={0.0000022} manufacturerPartNumber={"CC0805KKX5R9BB225"} supplierPartNumbers={{ "jlcpcb": ["C326581"] }}/>
    <capacitor name="C754" pcbX={59.5} pcbY={-24.5} pcbRotation="180deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C326581.obj?uuid=b87ab0c5465a48b3a1c9a6dac8d30bc5&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: -0.65 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_487", "pin2"]} pcbX="0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_486", "pin1"]} pcbX="-0.999998mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.4100048mm" height="1.35001mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": 0.9036049999999705 }, { "x": 0.4011929999999211, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.4011929999999211, "y": -0.9036049999999705 }, { "x": 1.8111977999999453, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635978000000023, "y": -0.7512050000000272 }, { "x": 1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": 0.9036049999999705 }, { "x": -0.40119300000003477, "y": 0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.40119300000003477, "y": -0.9036049999999705 }, { "x": -1.811197800000059, "y": -0.9036049999999705 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": -0.7512050000000272 }, { "x": -1.9635978000000023, "y": 0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.8111977999999453, "y": -0.9036049999997431 }, { "x": 1.918960873452761, "y": -0.8589680734526155 }, { "x": 1.9635977999998886, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.9635977999998886, "y": 0.7512050000000272 }, { "x": 1.918960873452761, "y": 0.8589680734527292 }, { "x": 1.8111977999999453, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.811197800000059, "y": -0.9036049999997431 }, { "x": -1.9189608734528747, "y": -0.8589680734526155 }, { "x": -1.9635978000000023, "y": -0.7512050000000272 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.9635978000000023, "y": 0.7512050000000272 }, { "x": -1.9189608734528747, "y": 0.8589680734527292 }, { "x": -1.811197800000059, "y": 0.9036049999998568 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0.012700000000002376} pcbY={1.9144000000000005} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="180deg" layer="top" text="C754"/>
    <courtyardoutline outline={[{ "x": -1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": 0.9250050000000556 }, { "x": 1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": -0.9250050000000556 }, { "x": -1.9550003999999035, "y": 0.9250050000000556 }]} layer="top"/>
          </footprint>} capacitance={0.0000022} manufacturerPartNumber={"CC0805KKX5R9BB225"} supplierPartNumbers={{ "jlcpcb": ["C326581"] }}/>
    <capacitor name="C755" pcbX={56} pcbY={-3.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1588.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_489", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_488", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={1.7112} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C755"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={1e-9} manufacturerPartNumber={"CL10B102KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1588"] }}/>
    <capacitor name="C756" pcbX={56} pcbY={-23.5} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C1588.obj?uuid=ac9b32e974bc448eab36b1293f859dcb&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: 0, z: -0.4 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_491", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_490", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": -0.7095743999998376 }, { "x": -1.080160400000068, "y": -0.7095743999998376 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": -0.7100315999998656 }, { "x": 1.080236599999921, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -0.2801873999999316, "y": 0.7101078000000598 }, { "x": -1.080160400000068, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.28026359999989836, "y": 0.7096252000001186 }, { "x": 1.080236599999921, "y": 0.7096252000001186 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": -0.3997452000000976 }, { "x": -1.3899134000000686, "y": 0.40030400000000554 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": 0.39977060000001075 }, { "x": 1.3900149999998348, "y": -0.4002531999999519 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.080185799999981, "y": 0.7096252000001186 }, { "x": 1.299277109074751, "y": 0.6188693482574763 }, { "x": 1.3900149999998348, "y": 0.39977060000001075 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.3900149999998348, "y": -0.40020240000012564 }, { "x": 1.2992681283295724, "y": -0.6192847283296032 }, { "x": 1.080185799999981, "y": -0.7100315999998656 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.0801096000000143, "y": -0.7095743999998376 }, { "x": -1.2991755087698493, "y": -0.6188185485625581 }, { "x": -1.3899134000000686, "y": -0.3997452000000976 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -1.3899134000000686, "y": 0.40022780000003877 }, { "x": -1.2991934705021322, "y": 0.6193339880503572 }, { "x": -1.0801096000000143, "y": 0.7101078000000598 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={-0.012700000000002376} pcbY={1.7112000000000016} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C756"/>
    <courtyardoutline outline={[{ "x": -1.3500232000000096, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": 0.6999991000000136 }, { "x": 1.350023199999896, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": -0.6999991000000136 }, { "x": -1.3500232000000096, "y": 0.6999991000000136 }]} layer="top"/>
          </footprint>} capacitance={1e-9} manufacturerPartNumber={"CL10B102KB8NNNC"} supplierPartNumbers={{ "jlcpcb": ["C1588"] }}/>
    <resistor name="R757" pcbX={64} pcbY={-20.3} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25744.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_493", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_492", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R757"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={10000} manufacturerPartNumber={"0402WGF1002TCE"} supplierPartNumbers={{ "jlcpcb": ["C25744"] }}/>
    <resistor name="R758" pcbX={67} pcbY={-20.3} pcbRotation="0deg" layer="top" cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C25744.obj?uuid=026a4a15ab5c4a92ac0e421d6d013717&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: 0, y: -0.000012700000070253736, z: 0 }} showAsTranslucentModel={false}/>} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_495", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_494", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.22621240000012222, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": -0.4986020000000053 }, { "x": -0.9442450000001372, "y": 0.498602000000119 }, { "x": -0.22621240000012222, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 0.22621240000000853, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": -0.4986020000000053 }, { "x": 0.9442449999999099, "y": 0.498602000000119 }, { "x": 0.22621240000000853, "y": 0.498602000000119 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.5079999999999991} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R758"/>
    <courtyardoutline outline={[{ "x": -0.9656450000001087, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": 0.5200019999999768 }, { "x": 0.965644999999995, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": -0.5200019999999768 }, { "x": -0.9656450000001087, "y": 0.5200019999999768 }]} layer="top"/>
          </footprint>} resistance={10000} manufacturerPartNumber={"0402WGF1002TCE"} supplierPartNumbers={{ "jlcpcb": ["C25744"] }}/>
    <chip name="J98" pcbX={-40} pcbY={-29.5} pcbRotation="0deg" layer="top" noSchematicRepresentation cadModel={<cadmodel modelUrl={"https://modelcdn.tscircuit.com/easyeda_models/assets/C158007.obj?uuid=7bcf7bc063f24d3f9ffb0fd16c1acbcf&cachebust_origin="} positionOffset={{ x: 0, y: 0, z: 0 }} rotationOffset={{ x: 0, y: 0, z: 0 }} modelOriginPosition={{ x: -2.0000127000000703, y: 4.000010600000029, z: -4.800007000000001 }} showAsTranslucentModel={false}/>} pinLabels={{ "pin1": ["LIPO_PLUS_ISOLATED", "pin1", "1", "imported_pcb_port_496"], "pin2": ["LIPO_MINUS_ISOLATED", "pin2", "2", "imported_pcb_port_497"] }} footprint={<footprint>
            <platedhole portHints={["imported_pcb_port_496", "unnamed_platedhole9", "pin1"]} pcbX="-1.98mm" pcbY="0mm" holeShape="pill" padShape="rect" coveredWithSolderMask={false} holeWidth="1.7mm" holeHeight="1.7mm" rectPadWidth="2.499995mm" rectPadHeight="2.499995mm" pcbRotation="0deg" shape="pill_hole_with_rect_pad"/>
    <platedhole portHints={["imported_pcb_port_497", "unnamed_platedhole10", "pin2"]} pcbX="1.98mm" pcbY="0mm" coveredWithSolderMask={false} outerDiameter="2.499995mm" holeDiameter="1.7mm" shape="circle"/>
    <silkscreenpath route={[{ "x": -2.7189683999999943, "y": -13.401065399999993 }, { "x": -2.7189683999999943, "y": -14.500859999999989 }, { "x": -2.3201122000000396, "y": -14.899665400000004 }, { "x": -1.720672200000081, "y": -14.899665400000004 }, { "x": -1.3193522000001394, "y": -14.500859999999989 }, { "x": -1.3193522000001394, "y": -13.401065399999993 }, { "x": -1.3198856000000205, "y": -13.39999859999989 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 1.2383515999999872, "y": -13.401039999999966 }, { "x": 1.2383515999999872, "y": -14.500859999999989 }, { "x": 1.6371315999999752, "y": -14.899639999999863 }, { "x": 2.236571599999934, "y": -14.899639999999863 }, { "x": 2.637891599999989, "y": -14.500859999999989 }, { "x": 2.637891599999989, "y": -13.401039999999966 }, { "x": 2.6353515999999217, "y": -13.398500000000013 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.9299388000001727, "y": -3.99999200000002 }, { "x": 3.929989599999999, "y": -3.99999200000002 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.929989599999999, "y": -3.99999200000002 }, { "x": 3.929989599999999, "y": -13.39999859999989 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.959986999999842, "y": -7.199985599999991 }, { "x": -3.9299388000001727, "y": -7.199985599999991 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.9299388000001727, "y": -13.399973199999977 }, { "x": -3.9299388000001727, "y": -3.99999200000002 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": -3.9199565999999777, "y": -13.39999859999989 }, { "x": 3.929989599999999, "y": -13.39999859999989 }]} strokeWidth={0.1}/>
    <silkscreenpath route={[{ "x": 3.929989599999999, "y": -12.759105800000043 }, { "x": -3.929989599999999, "y": -12.759105800000043 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": 1.238427799999954, "y": -13.401065399999993 }, { "x": 1.238427799999954, "y": -14.500859999999989 }, { "x": 1.6372078000000556, "y": -14.899665400000004 }, { "x": 2.2366478000000143, "y": -14.899665400000004 }, { "x": 2.637967799999842, "y": -14.500859999999989 }, { "x": 2.637967799999842, "y": -13.401065399999993 }, { "x": 2.6354277999998885, "y": -13.398550799999953 }, { "x": 1.238427799999954, "y": -13.401065399999993 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -2.718968400000108, "y": -13.40104000000008 }, { "x": -2.718968400000108, "y": -14.500859999999989 }, { "x": -2.3201884000000064, "y": -14.899639999999977 }, { "x": -1.7207484000000477, "y": -14.899639999999977 }, { "x": -1.3194283999999925, "y": -14.500859999999989 }, { "x": -1.3194283999999925, "y": -13.40104000000008 }, { "x": -1.3199617999999873, "y": -13.399973199999863 }, { "x": -2.718968400000108, "y": -13.40104000000008 }]} strokeWidth={0}/>
    <fabricationnotepath route={[{ "x": -3.7999924000000647, "y": -4.1299891999999545 }, { "x": 3.804996200000005, "y": -4.1299891999999545 }, { "x": 3.804996200000005, "y": -7.069988400000057 }, { "x": -3.804996200000005, "y": -7.069988400000057 }, { "x": -3.804996200000005, "y": -4.154982799999971 }, { "x": -4.059986799999933, "y": -4.154982799999971 }, { "x": -4.059986799999933, "y": -7.324978999999985 }, { "x": 4.054983000000107, "y": -7.324978999999985 }, { "x": 4.054983000000107, "y": -3.8800023999999667 }, { "x": 4.059986799999933, "y": -3.8749986000000263 }, { "x": -4.059986799999933, "y": -3.8749986000000263 }, { "x": -4.059986799999933, "y": -4.134993000000009 }, { "x": -3.7999924000000647, "y": -4.1299891999999545 }]} strokeWidth={0}/>
    <silkscreentext pcbX={0} pcbY={2.2954000000000008} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="J98"/>
    <courtyardoutline outline={[{ "x": -4.210000000000001, "y": 1.5 }, { "x": 4.210000000000001, "y": 1.5 }, { "x": 4.210000000000001, "y": -15.149999999999999 }, { "x": -4.210000000000001, "y": -15.149999999999999 }, { "x": -4.210000000000001, "y": 1.5 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"B2PS-VH(LF)(SN)"} supplierPartNumbers={{ "jlcpcb": ["C158007"] }}/>
    <chip name="U10" pcbX={0} pcbY={18} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["DN1_DM", "pin1", "1", "imported_pcb_port_498"], "pin2": ["DN1_DP", "pin2", "2", "imported_pcb_port_499"], "pin3": ["DN2_DM", "pin3", "3", "imported_pcb_port_500"], "pin4": ["DN2_DP", "pin4", "4", "imported_pcb_port_501"], "pin5": ["VDDA33_A", "pin5", "5", "imported_pcb_port_502"], "pin6": ["DN3_DM", "pin6", "6", "imported_pcb_port_503"], "pin7": ["DN3_DP", "pin7", "7", "imported_pcb_port_504"], "pin8": ["DN4_DM", "pin8", "8", "imported_pcb_port_505"], "pin9": ["DN4_DP", "pin9", "9", "imported_pcb_port_506"], "pin10": ["VDDA33_B", "pin10", "10", "imported_pcb_port_507"], "pin11": ["DN5_DM", "pin11", "11", "imported_pcb_port_508"], "pin12": ["DN5_DP", "pin12", "12", "imported_pcb_port_509"], "pin13": ["CFG_SEL2", "pin13", "13", "imported_pcb_port_510"], "pin14": ["LED_B7", "pin14", "14", "imported_pcb_port_511"], "pin15": ["SWAP7", "pin15", "15", "imported_pcb_port_512"], "pin16": ["LED_B6", "pin16", "16", "imported_pcb_port_513"], "pin17": ["SWAP6", "pin17", "17", "imported_pcb_port_514"], "pin18": ["LED_B5", "pin18", "18", "imported_pcb_port_515"], "pin19": ["TEST", "pin19", "19", "imported_pcb_port_516"], "pin20": ["PWR4", "pin20", "20", "imported_pcb_port_517"], "pin21": ["OC4_N", "pin21", "21", "imported_pcb_port_518"], "pin22": ["OC3_N", "pin22", "22", "imported_pcb_port_519"], "pin23": ["PWR3", "pin23", "23", "imported_pcb_port_520"], "pin24": ["VDD33CR", "pin24", "24", "imported_pcb_port_521"], "pin25": ["VDD18", "pin25", "25", "imported_pcb_port_522"], "pin26": ["PWR2", "pin26", "26", "imported_pcb_port_523"], "pin27": ["OC2_N", "pin27", "27", "imported_pcb_port_524"], "pin28": ["OC1_N", "pin28", "28", "imported_pcb_port_525"], "pin29": ["PWR1", "pin29", "29", "imported_pcb_port_526"], "pin30": ["PWR5", "pin30", "30", "imported_pcb_port_527"], "pin31": ["SWAP5", "pin31", "31", "imported_pcb_port_528"], "pin32": ["LED_B4", "pin32", "32", "imported_pcb_port_529"], "pin33": ["SWAP4", "pin33", "33", "imported_pcb_port_530"], "pin34": ["GANG_EN", "pin34", "34", "imported_pcb_port_531"], "pin35": ["OC5_N", "pin35", "35", "imported_pcb_port_532"], "pin36": ["PWR7", "pin36", "36", "imported_pcb_port_533"], "pin37": ["OC7_N", "pin37", "37", "imported_pcb_port_534"], "pin38": ["OC6_N", "pin38", "38", "imported_pcb_port_535"], "pin39": ["PWR6", "pin39", "39", "imported_pcb_port_536"], "pin40": ["NON_REM1", "pin40", "40", "imported_pcb_port_537"], "pin41": ["CFG_SEL0", "pin41", "41", "imported_pcb_port_538"], "pin42": ["CFG_SEL1", "pin42", "42", "imported_pcb_port_539"], "pin43": ["RESET_N", "pin43", "43", "imported_pcb_port_540"], "pin44": ["VBUS_DET", "pin44", "44", "imported_pcb_port_541"], "pin45": ["NON_REM0", "pin45", "45", "imported_pcb_port_542"], "pin46": ["VDD33", "pin46", "46", "imported_pcb_port_543"], "pin47": ["SWAP3", "pin47", "47", "imported_pcb_port_544"], "pin48": ["BOOST1", "pin48", "48", "imported_pcb_port_545"], "pin49": ["SWAP2", "pin49", "49", "imported_pcb_port_546"], "pin50": ["BOOST0", "pin50", "50", "imported_pcb_port_547"], "pin51": ["SWAP1", "pin51", "51", "imported_pcb_port_548"], "pin52": ["VDDA33_C", "pin52", "52", "imported_pcb_port_549"], "pin53": ["DN6_DM", "pin53", "53", "imported_pcb_port_550"], "pin54": ["DN6_DP", "pin54", "54", "imported_pcb_port_551"], "pin55": ["DN7_DM", "pin55", "55", "imported_pcb_port_552"], "pin56": ["DN7_DP", "pin56", "56", "imported_pcb_port_553"], "pin57": ["VDDA33_D", "pin57", "57", "imported_pcb_port_554"], "pin58": ["UP_DM", "pin58", "58", "imported_pcb_port_555"], "pin59": ["UP_DP", "pin59", "59", "imported_pcb_port_556"], "pin60": ["XTAL2", "pin60", "60", "imported_pcb_port_557"], "pin61": ["XTAL1", "pin61", "61", "imported_pcb_port_558"], "pin62": ["VDD18PLL", "pin62", "62", "imported_pcb_port_559"], "pin63": ["RBIAS", "pin63", "63", "imported_pcb_port_560"], "pin64": ["VDD33PLL", "pin64", "64", "imported_pcb_port_561"], "pin65": ["GND_EP", "pin65", "65", "imported_pcb_port_562"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_498", "1"]} pcbX="-4.4125mm" pcbY="3.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_499", "2"]} pcbX="-4.4125mm" pcbY="3.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_500", "3"]} pcbX="-4.4125mm" pcbY="2.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_501", "4"]} pcbX="-4.4125mm" pcbY="2.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_502", "5"]} pcbX="-4.4125mm" pcbY="1.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_503", "6"]} pcbX="-4.4125mm" pcbY="1.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_504", "7"]} pcbX="-4.4125mm" pcbY="0.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_505", "8"]} pcbX="-4.4125mm" pcbY="0.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_506", "9"]} pcbX="-4.4125mm" pcbY="-0.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_507", "10"]} pcbX="-4.4125mm" pcbY="-0.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_508", "11"]} pcbX="-4.4125mm" pcbY="-1.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_509", "12"]} pcbX="-4.4125mm" pcbY="-1.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_510", "13"]} pcbX="-4.4125mm" pcbY="-2.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_511", "14"]} pcbX="-4.4125mm" pcbY="-2.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_512", "15"]} pcbX="-4.4125mm" pcbY="-3.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_513", "16"]} pcbX="-4.4125mm" pcbY="-3.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_514", "17"]} pcbX="-3.75mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_515", "18"]} pcbX="-3.25mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_516", "19"]} pcbX="-2.75mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_517", "20"]} pcbX="-2.25mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_518", "21"]} pcbX="-1.75mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_519", "22"]} pcbX="-1.25mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_520", "23"]} pcbX="-0.75mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_521", "24"]} pcbX="-0.25mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_522", "25"]} pcbX="0.25mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_523", "26"]} pcbX="0.75mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_524", "27"]} pcbX="1.25mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_525", "28"]} pcbX="1.75mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_526", "29"]} pcbX="2.25mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_527", "30"]} pcbX="2.75mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_528", "31"]} pcbX="3.25mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_529", "32"]} pcbX="3.75mm" pcbY="-4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_530", "33"]} pcbX="4.4125mm" pcbY="-3.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_531", "34"]} pcbX="4.4125mm" pcbY="-3.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_532", "35"]} pcbX="4.4125mm" pcbY="-2.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_533", "36"]} pcbX="4.4125mm" pcbY="-2.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_534", "37"]} pcbX="4.4125mm" pcbY="-1.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_535", "38"]} pcbX="4.4125mm" pcbY="-1.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_536", "39"]} pcbX="4.4125mm" pcbY="-0.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_537", "40"]} pcbX="4.4125mm" pcbY="-0.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_538", "41"]} pcbX="4.4125mm" pcbY="0.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_539", "42"]} pcbX="4.4125mm" pcbY="0.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_540", "43"]} pcbX="4.4125mm" pcbY="1.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_541", "44"]} pcbX="4.4125mm" pcbY="1.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_542", "45"]} pcbX="4.4125mm" pcbY="2.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_543", "46"]} pcbX="4.4125mm" pcbY="2.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_544", "47"]} pcbX="4.4125mm" pcbY="3.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_545", "48"]} pcbX="4.4125mm" pcbY="3.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.875mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_546", "49"]} pcbX="3.75mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_547", "50"]} pcbX="3.25mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_548", "51"]} pcbX="2.75mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_549", "52"]} pcbX="2.25mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_550", "53"]} pcbX="1.75mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_551", "54"]} pcbX="1.25mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_552", "55"]} pcbX="0.75mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_553", "56"]} pcbX="0.25mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_554", "57"]} pcbX="-0.25mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_555", "58"]} pcbX="-0.75mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_556", "59"]} pcbX="-1.25mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_557", "60"]} pcbX="-1.75mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_558", "61"]} pcbX="-2.25mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_559", "62"]} pcbX="-2.75mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_560", "63"]} pcbX="-3.25mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_561", "64"]} pcbX="-3.75mm" pcbY="4.4125mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.875mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_562", "65"]} pcbX="0mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="4.7mm" height="4.7mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -4.61, "y": 4.109999999999999 }, { "x": -4.61, "y": 4.370000000000001 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -4.61, "y": -4.609999999999999 }, { "x": -4.61, "y": -4.109999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -4.313241, "y": 4.609999999999999 }, { "x": -4.11, "y": 4.609999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -4.11, "y": -4.609999999999999 }, { "x": -4.61, "y": -4.609999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 4.11, "y": 4.609999999999999 }, { "x": 4.61, "y": 4.609999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 4.61, "y": 4.609999999999999 }, { "x": 4.61, "y": 4.109999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 4.61, "y": -4.109999999999999 }, { "x": 4.61, "y": -4.609999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 4.61, "y": -4.609999999999999 }, { "x": 4.11, "y": -4.609999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -4.61, "y": 4.609999999999999 }, { "x": -4.85, "y": 4.940000000000001 }, { "x": -4.37, "y": 4.940000000000001 }]} strokeWidth={0.12}/>
    <fabricationnotepath route={[{ "x": -3.5, "y": 4.5 }, { "x": 4.5, "y": 4.5 }, { "x": 4.5, "y": -4.5 }, { "x": -4.5, "y": -4.5 }, { "x": -4.5, "y": 3.5 }]} strokeWidth={0.1}/>
    <fabricationnotetext pcbX={0} pcbY={-5.800000000000001} anchorAlignment="center" text="QFN-64-1EP_9x9mm_P0.5mm_EP4.7x4.7mm" font="tscircuit2024" fontSize={1} pcbRotation="0deg"/>
    <fabricationnotetext pcbX={0} pcbY={0} anchorAlignment="center" text="REF**" font="tscircuit2024" fontSize={1} pcbRotation="0deg"/>
    <silkscreentext pcbX={0} pcbY={5.800000000000001} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="REF**"/>
    <courtyardoutline outline={[{ "x": -5.1, "y": 4.100000000000001 }, { "x": -4.75, "y": 4.100000000000001 }, { "x": -4.75, "y": 4.75 }, { "x": -4.1, "y": 4.75 }, { "x": -4.1, "y": 5.100000000000001 }, { "x": 4.1, "y": 5.100000000000001 }, { "x": 4.1, "y": 4.75 }, { "x": 4.75, "y": 4.75 }, { "x": 4.75, "y": 4.100000000000001 }, { "x": 5.1, "y": 4.100000000000001 }, { "x": 5.1, "y": -4.1 }, { "x": 4.75, "y": -4.1 }, { "x": 4.75, "y": -4.75 }, { "x": 4.1, "y": -4.75 }, { "x": 4.1, "y": -5.1 }, { "x": -4.1, "y": -5.1 }, { "x": -4.1, "y": -4.75 }, { "x": -4.75, "y": -4.75 }, { "x": -4.75, "y": -4.1 }, { "x": -5.1, "y": -4.1 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"USB2517I-JZX"} pinAttributes={{ "pin5": { "requiresPower": true }, "pin14": { "doNotConnect": true }, "pin16": { "doNotConnect": true }, "pin18": { "doNotConnect": true }, "pin32": { "doNotConnect": true }, "pin65": { "requiresGround": true } }}/>
    <capacitor name="C100" pcbX={-7} pcbY={25} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_563", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_564", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.5099999999999998, "y": 0.7199999999999989 }, { "x": -0.9800000000000004, "y": 0.7199999999999989 }, { "x": -0.9800000000000004, "y": -0.7199999999999989 }, { "x": 0.5099999999999998, "y": -0.7199999999999989 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C100"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <capacitor name="C101" pcbX={-4.7} pcbY={25} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_565", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_566", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.5099999999999998, "y": 0.7199999999999989 }, { "x": -0.9799999999999995, "y": 0.7199999999999989 }, { "x": -0.9799999999999995, "y": -0.7199999999999989 }, { "x": 0.5099999999999998, "y": -0.7199999999999989 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C101"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <capacitor name="C102" pcbX={-2.4000000000000004} pcbY={25} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_567", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_568", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.51, "y": 0.7199999999999989 }, { "x": -0.98, "y": 0.7199999999999989 }, { "x": -0.98, "y": -0.7199999999999989 }, { "x": 0.51, "y": -0.7199999999999989 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C102"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <capacitor name="C103" pcbX={-0.10000000000000053} pcbY={25} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_569", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_570", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.51, "y": 0.7199999999999989 }, { "x": -0.98, "y": 0.7199999999999989 }, { "x": -0.98, "y": -0.7199999999999989 }, { "x": 0.51, "y": -0.7199999999999989 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C103"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <capacitor name="C104" pcbX={2.1999999999999993} pcbY={25} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_571", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_572", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.5099999999999998, "y": 0.7199999999999989 }, { "x": -0.98, "y": 0.7199999999999989 }, { "x": -0.98, "y": -0.7199999999999989 }, { "x": 0.5099999999999998, "y": -0.7199999999999989 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C104"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <capacitor name="C105" pcbX={4.5} pcbY={25} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_573", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_574", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.5099999999999998, "y": 0.7199999999999989 }, { "x": -0.98, "y": 0.7199999999999989 }, { "x": -0.98, "y": -0.7199999999999989 }, { "x": 0.5099999999999998, "y": -0.7199999999999989 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C105"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <capacitor name="C106" pcbX={6.799999999999999} pcbY={25} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_575", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_576", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.5099999999999998, "y": 0.7199999999999989 }, { "x": -0.9800000000000004, "y": 0.7199999999999989 }, { "x": -0.9800000000000004, "y": -0.7199999999999989 }, { "x": 0.5099999999999998, "y": -0.7199999999999989 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C106"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <capacitor name="C107" pcbX={-7} pcbY={22} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_577", "1", "left"]} pcbX="-0.825mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8mm" height="0.95mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_578", "2", "right"]} pcbX="0.825mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8mm" height="0.95mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.8250000000000002, "y": 0.875 }, { "x": -1.4250000000000007, "y": 0.875 }, { "x": -1.4250000000000007, "y": -0.875 }, { "x": 0.8250000000000002, "y": -0.875 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.375} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C107"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.96} height={1.46} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.0000022}/>
    <capacitor name="C108" pcbX={7} pcbY={22} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_579", "1", "left"]} pcbX="-0.825mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8mm" height="0.95mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_580", "2", "right"]} pcbX="0.825mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.8mm" height="0.95mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.8250000000000002, "y": 0.875 }, { "x": -1.4249999999999998, "y": 0.875 }, { "x": -1.4249999999999998, "y": -0.875 }, { "x": 0.8250000000000002, "y": -0.875 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.375} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C108"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.96} height={1.46} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.0000022}/>
    <capacitor name="C109" pcbX={10} pcbY={25} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_581", "1", "left"]} pcbX="-0.9125mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.025mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_582", "2", "right"]} pcbX="0.9125mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.025mm" height="1.4mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.9124999999999996, "y": 1.1000000000000014 }, { "x": -1.625, "y": 1.1000000000000014 }, { "x": -1.625, "y": -1.1000000000000014 }, { "x": 0.9124999999999996, "y": -1.1000000000000014 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.6000000000000014} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C109"/>
    <courtyardrect pcbX={0} pcbY={0} width={3.36} height={1.9} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.00001}/>
    <resistor name="R100" pcbX={7} pcbY={18} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_583", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_584", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.379999999999999 }, { "x": 0.15364100000000036, "y": 0.379999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.379999999999999 }, { "x": 0.15364100000000036, "y": -0.379999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R100"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={12000}/>
    <resistor name="R101" pcbX={10} pcbY={22} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_585", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_586", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.379999999999999 }, { "x": 0.15364100000000036, "y": 0.379999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.379999999999999 }, { "x": 0.15364100000000036, "y": -0.379999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R101"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={10000}/>
    <resistor name="R110" pcbX={-10} pcbY={5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_587", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_588", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3799999999999999 }, { "x": 0.15364100000000036, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R110"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={10000}/>
    <resistor name="R111" pcbX={-6} pcbY={5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_589", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_590", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3799999999999999 }, { "x": 0.15364100000000036, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R111"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R112" pcbX={-2} pcbY={5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_591", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_592", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364099999999992, "y": 0.3799999999999999 }, { "x": 0.15364099999999992, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364099999999992, "y": -0.3799999999999999 }, { "x": 0.15364099999999992, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R112"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R113" pcbX={2} pcbY={5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_593", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_594", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364099999999992, "y": 0.3799999999999999 }, { "x": 0.15364099999999992, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364099999999992, "y": -0.3799999999999999 }, { "x": 0.15364099999999992, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R113"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R114" pcbX={6} pcbY={5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_595", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_596", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3799999999999999 }, { "x": 0.15364100000000036, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R114"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R115" pcbX={-10} pcbY={2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_597", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_598", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3799999999999999 }, { "x": 0.15364100000000036, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R115"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R116" pcbX={-6} pcbY={2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_599", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_600", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3799999999999999 }, { "x": 0.15364100000000036, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R116"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R117" pcbX={-2} pcbY={2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_601", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_602", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364099999999992, "y": 0.3799999999999999 }, { "x": 0.15364099999999992, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364099999999992, "y": -0.3799999999999999 }, { "x": 0.15364099999999992, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R117"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R118" pcbX={2} pcbY={2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_603", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_604", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364099999999992, "y": 0.3799999999999999 }, { "x": 0.15364099999999992, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364099999999992, "y": -0.3799999999999999 }, { "x": 0.15364099999999992, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R118"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R119" pcbX={6} pcbY={2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_605", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_606", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3799999999999999 }, { "x": 0.15364100000000036, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R119"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R120" pcbX={-10} pcbY={-1} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_607", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_608", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.38 }, { "x": 0.15364100000000036, "y": 0.38 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.22} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R120"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R121" pcbX={-6} pcbY={-1} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_609", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_610", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.38 }, { "x": 0.15364100000000036, "y": 0.38 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.22} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R121"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R122" pcbX={-2} pcbY={-1} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_611", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_612", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364099999999992, "y": 0.38 }, { "x": 0.15364099999999992, "y": 0.38 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364099999999992, "y": -0.3799999999999999 }, { "x": 0.15364099999999992, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.22} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R122"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R123" pcbX={2} pcbY={-1} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_613", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_614", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364099999999992, "y": 0.38 }, { "x": 0.15364099999999992, "y": 0.38 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364099999999992, "y": -0.3799999999999999 }, { "x": 0.15364099999999992, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.22} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R123"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R124" pcbX={6} pcbY={-1} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_615", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_616", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.38 }, { "x": 0.15364100000000036, "y": 0.38 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.22} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R124"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <chip name="Y10" pcbX={0} pcbY={10} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["XTAL1", "pin1", "1", "imported_pcb_port_617"], "pin2": ["GND2", "pin2", "2", "imported_pcb_port_618"], "pin3": ["XTAL2", "pin3", "3", "imported_pcb_port_619"], "pin4": ["GND4", "pin4", "4", "imported_pcb_port_620"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_617", "1"]} pcbX="-1.15mm" pcbY="-0.875mm" layer="top" coveredWithSolderMask={false} width="1.3mm" height="1.05mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_618", "2"]} pcbX="1.15mm" pcbY="-0.875mm" layer="top" coveredWithSolderMask={false} width="1.3mm" height="1.05mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_619", "3"]} pcbX="1.15mm" pcbY="0.875mm" layer="top" coveredWithSolderMask={false} width="1.3mm" height="1.05mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_620", "4"]} pcbX="-1.15mm" pcbY="0.875mm" layer="top" coveredWithSolderMask={false} width="1.3mm" height="1.05mm" shape="rect"/>
    <courtyardrect pcbX={0} pcbY={0} width={4.1} height={3.3} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"ABM8-24.000MHZ-B2-T"}/>
    <capacitor name="C110" pcbX={-4} pcbY={10} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_621", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_622", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.5099999999999998, "y": 0.7200000000000006 }, { "x": -0.9800000000000004, "y": 0.7200000000000006 }, { "x": -0.9800000000000004, "y": -0.7200000000000006 }, { "x": 0.5099999999999998, "y": -0.7200000000000006 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2200000000000006} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C110"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={3.3e-11}/>
    <capacitor name="C111" pcbX={4} pcbY={10} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_623", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_624", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.5099999999999998, "y": 0.7200000000000006 }, { "x": -0.98, "y": 0.7200000000000006 }, { "x": -0.98, "y": -0.7200000000000006 }, { "x": 0.5099999999999998, "y": -0.7200000000000006 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2200000000000006} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C111"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={3.3e-11}/>
    <chip name="U50" pcbX={-16} pcbY={9} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["HUB_DP", "pin1", "1", "imported_pcb_port_625"], "pin2": ["HUB_DM", "pin2", "2", "imported_pcb_port_626"], "pin3": ["RECOVERY_DP", "pin3", "3", "imported_pcb_port_627"], "pin4": ["RECOVERY_DM", "pin4", "4", "imported_pcb_port_628"], "pin5": ["GND", "pin5", "5", "imported_pcb_port_629"], "pin6": ["OE_N", "pin6", "6", "imported_pcb_port_630"], "pin7": ["MODULE_DM", "pin7", "7", "imported_pcb_port_631"], "pin8": ["MODULE_DP", "pin8", "8", "imported_pcb_port_632"], "pin9": ["SELECT_RECOVERY", "pin9", "9", "imported_pcb_port_633"], "pin10": ["VCC", "pin10", "10", "imported_pcb_port_634"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_625", "1"]} pcbX="-0.675mm" pcbY="0.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.55mm" height="0.25mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_626", "2"]} pcbX="-0.675mm" pcbY="0.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.55mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_627", "3"]} pcbX="-0.675mm" pcbY="-0.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.55mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_628", "4"]} pcbX="-0.675mm" pcbY="-0.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.55mm" height="0.25mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_629", "5"]} pcbX="0mm" pcbY="-0.9mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.3mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_630", "6"]} pcbX="0.675mm" pcbY="-0.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.55mm" height="0.25mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_631", "7"]} pcbX="0.675mm" pcbY="-0.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.55mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_632", "8"]} pcbX="0.675mm" pcbY="0.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.55mm" height="0.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_633", "9"]} pcbX="0.675mm" pcbY="0.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.55mm" height="0.25mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_634", "10"]} pcbX="0mm" pcbY="0.9mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.3mm" height="0.6mm" shape="rect"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.4} height={2.9} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"TS3USB221ERSER"} pinAttributes={{ "pin5": { "requiresGround": true }, "pin10": { "requiresPower": true } }}/>
    <capacitor name="C500" pcbX={-16} pcbY={11.2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_635", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_636", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.5099999999999998, "y": 0.7200000000000006 }, { "x": -0.9800000000000004, "y": 0.7200000000000006 }, { "x": -0.9800000000000004, "y": -0.7200000000000006 }, { "x": 0.5099999999999998, "y": -0.7200000000000006 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2200000000000006} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C500"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <resistor name="R500" pcbX={-13} pcbY={7.5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_637", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_638", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3799999999999999 }, { "x": 0.15364100000000036, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2200000000000006} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R500"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={10000}/>
    <resistor name="R501" pcbX={-13} pcbY={10.5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_639", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_640", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3800000000000008 }, { "x": 0.15364100000000036, "y": 0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3800000000000008 }, { "x": 0.15364100000000036, "y": -0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2200000000000006} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R501"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <chip name="U15" pcbX={20} pcbY={31} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["PGND", "pin1", "1", "imported_pcb_port_641"], "pin2": ["VIN", "pin2", "2", "imported_pcb_port_642"], "pin3": ["EN", "pin3", "3", "imported_pcb_port_643"], "pin4": ["AGND", "pin4", "4", "imported_pcb_port_644"], "pin5": ["FB_FIXED", "pin5", "5", "imported_pcb_port_645"], "pin6": ["VOS", "pin6", "6", "imported_pcb_port_646"], "pin7": ["SW", "pin7", "7", "imported_pcb_port_647"], "pin8": ["PG", "pin8", "8", "imported_pcb_port_648"], "pin9": ["EP", "pin9", "9", "imported_pcb_port_649"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_641", "1"]} pcbX="-0.95mm" pcbY="0.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.5mm" height="0.25mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_642", "2"]} pcbX="-0.95mm" pcbY="0.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.5mm" height="0.25mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_643", "3"]} pcbX="-0.95mm" pcbY="-0.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.5mm" height="0.25mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_644", "4"]} pcbX="-0.95mm" pcbY="-0.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.5mm" height="0.25mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_645", "5"]} pcbX="0.95mm" pcbY="-0.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.5mm" height="0.25mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_646", "6"]} pcbX="0.95mm" pcbY="-0.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.5mm" height="0.25mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_647", "7"]} pcbX="0.95mm" pcbY="0.25mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.5mm" height="0.25mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_648", "8"]} pcbX="0.95mm" pcbY="0.75mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.5mm" height="0.25mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_649", "9"]} pcbX="0mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.9mm" height="1.6mm" shape="rect"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.9} height={2.5} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"TPS62162DSGR"} pinAttributes={{ "pin1": { "requiresGround": true }, "pin2": { "requiresPower": true }, "pin4": { "requiresGround": true }, "pin9": { "requiresGround": true } }}/>
    <inductor name="L15" pcbX={23.5} pcbY={31.25} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_650", "1"]} pcbX="-1.1mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1mm" height="2.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_651", "2"]} pcbX="1.1mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1mm" height="2.7mm" shape="rect"/>
    <courtyardrect pcbX={0} pcbY={0} width={3.7} height={3.6} layer="top" pcbRotation="0deg"/>
          </footprint>} inductance={0.0000022} manufacturerPartNumber={"SRN3015-2R2M"}/>
    <capacitor name="C150" pcbX={17} pcbY={31.25} pcbRotation="90deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_652", "1", "left"]} pcbX="-0.9125mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.025mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_653", "2", "right"]} pcbX="0.9125mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.025mm" height="1.4mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.9125000000000014, "y": 1.0999999999999979 }, { "x": -1.625, "y": 1.0999999999999979 }, { "x": -1.625, "y": -1.1000000000000014 }, { "x": 0.9125000000000014, "y": -1.1000000000000014 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.5999999999999979} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="90deg" layer="top" text="C150"/>
    <courtyardrect pcbX={0} pcbY={0} width={3.36} height={1.9} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.00001}/>
    <capacitor name="C151" pcbX={17} pcbY={28.5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_654", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_655", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.5100000000000016, "y": 0.7199999999999989 }, { "x": -0.9800000000000004, "y": 0.7199999999999989 }, { "x": -0.9800000000000004, "y": -0.7199999999999989 }, { "x": 0.5100000000000016, "y": -0.7199999999999989 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={-1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C151"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <capacitor name="C152" pcbX={27} pcbY={31.25} pcbRotation="90deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_656", "1", "left"]} pcbX="-1.4625mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.125mm" height="1.75mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_657", "2", "right"]} pcbX="1.4625mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.125mm" height="1.75mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 1.4624999999999986, "y": 1.2749999999999986 }, { "x": -2.2250000000000014, "y": 1.2749999999999986 }, { "x": -2.2250000000000014, "y": -1.2749999999999986 }, { "x": 1.4624999999999986, "y": -1.2749999999999986 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={-1.7749999999999986} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="90deg" layer="top" text="C152"/>
    <courtyardrect pcbX={0} pcbY={0} width={4.56} height={2.26} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.000022}/>
    <resistor name="R150" pcbX={17} pcbY={26.5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_658", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_659", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.379999999999999 }, { "x": 0.15364100000000036, "y": 0.379999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.379999999999999 }, { "x": 0.15364100000000036, "y": -0.379999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R150"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R151" pcbX={20} pcbY={34.5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_660", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_661", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.38000000000000256 }, { "x": 0.15364100000000036, "y": 0.38000000000000256 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.38000000000000256 }, { "x": 0.15364100000000036, "y": -0.38000000000000256 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R151"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <chip name="U20" pcbX={47} pcbY={25} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["GND1", "pin1", "1", "imported_pcb_port_662"], "pin2": ["IN1", "pin2", "2", "imported_pcb_port_663"], "pin3": ["EN1", "pin3", "3", "imported_pcb_port_664"], "pin4": ["EN2", "pin4", "4", "imported_pcb_port_665"], "pin5": ["GND2", "pin5", "5", "imported_pcb_port_666"], "pin6": ["IN2", "pin6", "6", "imported_pcb_port_667"], "pin7": ["EN3", "pin7", "7", "imported_pcb_port_668"], "pin8": ["EN4", "pin8", "8", "imported_pcb_port_669"], "pin9": ["OC4_N", "pin9", "9", "imported_pcb_port_670"], "pin10": ["OUT4", "pin10", "10", "imported_pcb_port_671"], "pin11": ["OUT3", "pin11", "11", "imported_pcb_port_672"], "pin12": ["OC3_N", "pin12", "12", "imported_pcb_port_673"], "pin13": ["OC2_N", "pin13", "13", "imported_pcb_port_674"], "pin14": ["OUT2", "pin14", "14", "imported_pcb_port_675"], "pin15": ["OUT1", "pin15", "15", "imported_pcb_port_676"], "pin16": ["OC1_N", "pin16", "16", "imported_pcb_port_677"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_662", "1"]} pcbX="-2.475mm" pcbY="4.445mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_663", "2"]} pcbX="-2.475mm" pcbY="3.175mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_664", "3"]} pcbX="-2.475mm" pcbY="1.905mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_665", "4"]} pcbX="-2.475mm" pcbY="0.635mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_666", "5"]} pcbX="-2.475mm" pcbY="-0.635mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_667", "6"]} pcbX="-2.475mm" pcbY="-1.905mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_668", "7"]} pcbX="-2.475mm" pcbY="-3.175mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_669", "8"]} pcbX="-2.475mm" pcbY="-4.445mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_670", "9"]} pcbX="2.475mm" pcbY="-4.445mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_671", "10"]} pcbX="2.475mm" pcbY="-3.175mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_672", "11"]} pcbX="2.475mm" pcbY="-1.905mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_673", "12"]} pcbX="2.475mm" pcbY="-0.635mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_674", "13"]} pcbX="2.475mm" pcbY="0.635mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_675", "14"]} pcbX="2.475mm" pcbY="1.905mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_676", "15"]} pcbX="2.475mm" pcbY="3.175mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_677", "16"]} pcbX="2.475mm" pcbY="4.445mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -2.0600000000000023, "y": 5.059999999999999 }, { "x": 2.0600000000000023, "y": 5.059999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -2.0600000000000023, "y": 5.004999999999999 }, { "x": -2.0600000000000023, "y": 5.059999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -2.0600000000000023, "y": -5.059999999999999 }, { "x": -2.0600000000000023, "y": -5.004999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 2.0600000000000023, "y": 5.059999999999999 }, { "x": 2.0600000000000023, "y": 5.004999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 2.0600000000000023, "y": -5.004999999999999 }, { "x": 2.0600000000000023, "y": -5.059999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 2.0600000000000023, "y": -5.059999999999999 }, { "x": -2.0600000000000023, "y": -5.059999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -2.6000000000000014, "y": 5.009999999999998 }, { "x": -2.8400000000000034, "y": 5.34 }, { "x": -2.3599999999999994, "y": 5.34 }]} strokeWidth={0.12}/>
    <fabricationnotepath route={[{ "x": -0.9750000000000014, "y": 4.949999999999999 }, { "x": 1.9500000000000028, "y": 4.949999999999999 }, { "x": 1.9500000000000028, "y": -4.949999999999999 }, { "x": -1.9500000000000028, "y": -4.949999999999999 }, { "x": -1.9500000000000028, "y": 3.9750000000000014 }]} strokeWidth={0.1}/>
    <fabricationnotetext pcbX={0} pcbY={-5.899999999999999} anchorAlignment="center" text="SOIC-16_3.9x9.9mm_P1.27mm" font="tscircuit2024" fontSize={1} pcbRotation="0deg"/>
    <fabricationnotetext pcbX={0} pcbY={0} anchorAlignment="center" text="REF**" font="tscircuit2024" fontSize={1} pcbRotation="0deg"/>
    <silkscreentext pcbX={0} pcbY={5.899999999999999} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="REF**"/>
    <courtyardoutline outline={[{ "x": -3.700000000000003, "y": 5 }, { "x": -2.200000000000003, "y": 5 }, { "x": -2.200000000000003, "y": 5.199999999999999 }, { "x": 2.200000000000003, "y": 5.199999999999999 }, { "x": 2.200000000000003, "y": 5 }, { "x": 3.700000000000003, "y": 5 }, { "x": 3.700000000000003, "y": -5 }, { "x": 2.200000000000003, "y": -5 }, { "x": 2.200000000000003, "y": -5.199999999999999 }, { "x": -2.200000000000003, "y": -5.199999999999999 }, { "x": -2.200000000000003, "y": -5 }, { "x": -3.700000000000003, "y": -5 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"TPS2054BDR"} pinAttributes={{ "pin1": { "requiresGround": true }, "pin2": { "requiresPower": true }, "pin5": { "requiresGround": true }, "pin6": { "requiresPower": true } }}/>
    <chip name="U21" pcbX={69} pcbY={25} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["GND1", "pin1", "1", "imported_pcb_port_678"], "pin2": ["IN1", "pin2", "2", "imported_pcb_port_679"], "pin3": ["EN1", "pin3", "3", "imported_pcb_port_680"], "pin4": ["EN2", "pin4", "4", "imported_pcb_port_681"], "pin5": ["GND2", "pin5", "5", "imported_pcb_port_682"], "pin6": ["IN2", "pin6", "6", "imported_pcb_port_683"], "pin7": ["EN3", "pin7", "7", "imported_pcb_port_684"], "pin8": ["EN4", "pin8", "8", "imported_pcb_port_685"], "pin9": ["OC4_N", "pin9", "9", "imported_pcb_port_686"], "pin10": ["OUT4", "pin10", "10", "imported_pcb_port_687"], "pin11": ["OUT3", "pin11", "11", "imported_pcb_port_688"], "pin12": ["OC3_N", "pin12", "12", "imported_pcb_port_689"], "pin13": ["OC2_N", "pin13", "13", "imported_pcb_port_690"], "pin14": ["OUT2", "pin14", "14", "imported_pcb_port_691"], "pin15": ["OUT1", "pin15", "15", "imported_pcb_port_692"], "pin16": ["OC1_N", "pin16", "16", "imported_pcb_port_693"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_678", "1"]} pcbX="-2.475mm" pcbY="4.445mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_679", "2"]} pcbX="-2.475mm" pcbY="3.175mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_680", "3"]} pcbX="-2.475mm" pcbY="1.905mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_681", "4"]} pcbX="-2.475mm" pcbY="0.635mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_682", "5"]} pcbX="-2.475mm" pcbY="-0.635mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_683", "6"]} pcbX="-2.475mm" pcbY="-1.905mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_684", "7"]} pcbX="-2.475mm" pcbY="-3.175mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_685", "8"]} pcbX="-2.475mm" pcbY="-4.445mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_686", "9"]} pcbX="2.475mm" pcbY="-4.445mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_687", "10"]} pcbX="2.475mm" pcbY="-3.175mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_688", "11"]} pcbX="2.475mm" pcbY="-1.905mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_689", "12"]} pcbX="2.475mm" pcbY="-0.635mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_690", "13"]} pcbX="2.475mm" pcbY="0.635mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_691", "14"]} pcbX="2.475mm" pcbY="1.905mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_692", "15"]} pcbX="2.475mm" pcbY="3.175mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_693", "16"]} pcbX="2.475mm" pcbY="4.445mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.15mm" width="1.95mm" height="0.6mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -2.0600000000000023, "y": 5.059999999999999 }, { "x": 2.0600000000000023, "y": 5.059999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -2.0600000000000023, "y": 5.004999999999999 }, { "x": -2.0600000000000023, "y": 5.059999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -2.0600000000000023, "y": -5.059999999999999 }, { "x": -2.0600000000000023, "y": -5.004999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 2.0600000000000023, "y": 5.059999999999999 }, { "x": 2.0600000000000023, "y": 5.004999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 2.0600000000000023, "y": -5.004999999999999 }, { "x": 2.0600000000000023, "y": -5.059999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 2.0600000000000023, "y": -5.059999999999999 }, { "x": -2.0600000000000023, "y": -5.059999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -2.5999999999999943, "y": 5.009999999999998 }, { "x": -2.8400000000000034, "y": 5.34 }, { "x": -2.3599999999999994, "y": 5.34 }]} strokeWidth={0.12}/>
    <fabricationnotepath route={[{ "x": -0.9749999999999943, "y": 4.949999999999999 }, { "x": 1.9500000000000028, "y": 4.949999999999999 }, { "x": 1.9500000000000028, "y": -4.949999999999999 }, { "x": -1.9500000000000028, "y": -4.949999999999999 }, { "x": -1.9500000000000028, "y": 3.9750000000000014 }]} strokeWidth={0.1}/>
    <fabricationnotetext pcbX={0} pcbY={-5.899999999999999} anchorAlignment="center" text="SOIC-16_3.9x9.9mm_P1.27mm" font="tscircuit2024" fontSize={1} pcbRotation="0deg"/>
    <fabricationnotetext pcbX={0} pcbY={0} anchorAlignment="center" text="REF**" font="tscircuit2024" fontSize={1} pcbRotation="0deg"/>
    <silkscreentext pcbX={0} pcbY={5.899999999999999} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="360deg" layer="top" text="REF**"/>
    <courtyardoutline outline={[{ "x": -3.700000000000003, "y": 5 }, { "x": -2.200000000000003, "y": 5 }, { "x": -2.200000000000003, "y": 5.199999999999999 }, { "x": 2.200000000000003, "y": 5.199999999999999 }, { "x": 2.200000000000003, "y": 5 }, { "x": 3.700000000000003, "y": 5 }, { "x": 3.700000000000003, "y": -5 }, { "x": 2.200000000000003, "y": -5 }, { "x": 2.200000000000003, "y": -5.199999999999999 }, { "x": -2.200000000000003, "y": -5.199999999999999 }, { "x": -2.200000000000003, "y": -5 }, { "x": -3.700000000000003, "y": -5 }]} layer="top"/>
          </footprint>} manufacturerPartNumber={"TPS2054BDR"} pinAttributes={{ "pin1": { "requiresGround": true }, "pin2": { "requiresPower": true }, "pin5": { "requiresGround": true }, "pin6": { "requiresPower": true }, "pin9": { "doNotConnect": true }, "pin10": { "doNotConnect": true } }}/>
    <capacitor name="C200" pcbX={41} pcbY={28} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_694", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_695", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.509999999999998, "y": 0.7199999999999989 }, { "x": -0.9799999999999969, "y": 0.7199999999999989 }, { "x": -0.9799999999999969, "y": -0.7199999999999989 }, { "x": 0.509999999999998, "y": -0.7199999999999989 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C200"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <capacitor name="C201" pcbX={41} pcbY={22} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_696", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_697", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.509999999999998, "y": 0.7199999999999989 }, { "x": -0.9799999999999969, "y": 0.7199999999999989 }, { "x": -0.9799999999999969, "y": -0.7199999999999989 }, { "x": 0.509999999999998, "y": -0.7199999999999989 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C201"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <capacitor name="C202" pcbX={63} pcbY={28} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_698", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_699", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.509999999999998, "y": 0.7199999999999989 }, { "x": -0.9799999999999969, "y": 0.7199999999999989 }, { "x": -0.9799999999999969, "y": -0.7199999999999989 }, { "x": 0.509999999999998, "y": -0.7199999999999989 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C202"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <capacitor name="C203" pcbX={63} pcbY={22} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_700", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_701", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.509999999999998, "y": 0.7199999999999989 }, { "x": -0.9799999999999969, "y": 0.7199999999999989 }, { "x": -0.9799999999999969, "y": -0.7199999999999989 }, { "x": 0.509999999999998, "y": -0.7199999999999989 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C203"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <resistor name="R200" pcbX={42} pcbY={15} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_702", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_703", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3800000000000008 }, { "x": 0.15364100000000036, "y": 0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3800000000000008 }, { "x": 0.15364100000000036, "y": -0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R200"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R210" pcbX={42} pcbY={13} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_704", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_705", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3800000000000008 }, { "x": 0.15364100000000036, "y": 0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3800000000000008 }, { "x": 0.15364100000000036, "y": -0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2200000000000006} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R210"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={10000}/>
    <capacitor name="C210" pcbX={42} pcbY={11} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_706", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_707", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.509999999999998, "y": 0.7200000000000006 }, { "x": -0.9799999999999969, "y": 0.7200000000000006 }, { "x": -0.9799999999999969, "y": -0.7200000000000006 }, { "x": 0.509999999999998, "y": -0.7200000000000006 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2200000000000006} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C210"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <resistor name="R201" pcbX={52} pcbY={15} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_708", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_709", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3800000000000008 }, { "x": 0.15364100000000036, "y": 0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3800000000000008 }, { "x": 0.15364100000000036, "y": -0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R201"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R211" pcbX={52} pcbY={13} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_710", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_711", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3800000000000008 }, { "x": 0.15364100000000036, "y": 0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3800000000000008 }, { "x": 0.15364100000000036, "y": -0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2200000000000006} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R211"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={10000}/>
    <capacitor name="C211" pcbX={52} pcbY={11} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_712", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_713", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.509999999999998, "y": 0.7200000000000006 }, { "x": -0.9799999999999969, "y": 0.7200000000000006 }, { "x": -0.9799999999999969, "y": -0.7200000000000006 }, { "x": 0.509999999999998, "y": -0.7200000000000006 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2200000000000006} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C211"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <resistor name="R202" pcbX={62} pcbY={15} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_714", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_715", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3800000000000008 }, { "x": 0.15364100000000036, "y": 0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3800000000000008 }, { "x": 0.15364100000000036, "y": -0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R202"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R212" pcbX={62} pcbY={13} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_716", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_717", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3800000000000008 }, { "x": 0.15364100000000036, "y": 0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3800000000000008 }, { "x": 0.15364100000000036, "y": -0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2200000000000006} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R212"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={10000}/>
    <capacitor name="C212" pcbX={62} pcbY={11} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_718", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_719", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.509999999999998, "y": 0.7200000000000006 }, { "x": -0.9799999999999969, "y": 0.7200000000000006 }, { "x": -0.9799999999999969, "y": -0.7200000000000006 }, { "x": 0.509999999999998, "y": -0.7200000000000006 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2200000000000006} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C212"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <resistor name="R203" pcbX={72} pcbY={15} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_720", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_721", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364099999999326, "y": 0.3800000000000008 }, { "x": 0.15364099999999326, "y": 0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364099999999326, "y": -0.3800000000000008 }, { "x": 0.15364099999999326, "y": -0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999989} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R203"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R213" pcbX={72} pcbY={13} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_722", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_723", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364099999999326, "y": 0.3800000000000008 }, { "x": 0.15364099999999326, "y": 0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364099999999326, "y": -0.3800000000000008 }, { "x": 0.15364099999999326, "y": -0.3800000000000008 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2200000000000006} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R213"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={10000}/>
    <capacitor name="C213" pcbX={72} pcbY={11} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_724", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_725", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.5100000000000051, "y": 0.7200000000000006 }, { "x": -0.980000000000004, "y": 0.7200000000000006 }, { "x": -0.980000000000004, "y": -0.7200000000000006 }, { "x": 0.5100000000000051, "y": -0.7200000000000006 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2200000000000006} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C213"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <resistor name="R204" pcbX={42} pcbY={6} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_726", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_727", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3799999999999999 }, { "x": 0.15364100000000036, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R204"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R214" pcbX={42} pcbY={4} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_728", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_729", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3799999999999999 }, { "x": 0.15364100000000036, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R214"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={10000}/>
    <capacitor name="C214" pcbX={42} pcbY={2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_730", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_731", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.509999999999998, "y": 0.7199999999999998 }, { "x": -0.9799999999999969, "y": 0.7199999999999998 }, { "x": -0.9799999999999969, "y": -0.72 }, { "x": 0.509999999999998, "y": -0.72 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C214"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <resistor name="R205" pcbX={52} pcbY={6} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_732", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_733", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3799999999999999 }, { "x": 0.15364100000000036, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R205"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R215" pcbX={52} pcbY={4} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_734", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_735", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3799999999999999 }, { "x": 0.15364100000000036, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R215"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={10000}/>
    <capacitor name="C215" pcbX={52} pcbY={2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_736", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_737", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.509999999999998, "y": 0.7199999999999998 }, { "x": -0.9799999999999969, "y": 0.7199999999999998 }, { "x": -0.9799999999999969, "y": -0.72 }, { "x": 0.509999999999998, "y": -0.72 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C215"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <resistor name="R206" pcbX={62} pcbY={6} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_738", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_739", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3799999999999999 }, { "x": 0.15364100000000036, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R206"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000}/>
    <resistor name="R216" pcbX={62} pcbY={4} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_740", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_741", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": 0.3799999999999999 }, { "x": 0.15364100000000036, "y": 0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -0.15364100000000036, "y": -0.3799999999999999 }, { "x": 0.15364100000000036, "y": -0.3799999999999999 }]} strokeWidth={0.12}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="R216"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={10000}/>
    <capacitor name="C216" pcbX={62} pcbY={2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_742", "1", "left"]} pcbX="-0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_743", "2", "right"]} pcbX="0.51mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.54mm" height="0.64mm" shape="rect"/>
    <silkscreenpath route={[{ "x": 0.509999999999998, "y": 0.7199999999999998 }, { "x": -0.9799999999999969, "y": 0.7199999999999998 }, { "x": -0.9799999999999969, "y": -0.72 }, { "x": 0.509999999999998, "y": -0.72 }]} strokeWidth={0.1}/>
    <silkscreentext pcbX={0} pcbY={1.2199999999999998} anchorAlignment="center" fontSize={0.4} font="tscircuit2024" pcbRotation="360deg" layer="top" text="C216"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.86} height={0.94} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7}/>
    <chip name="J1" pcbX={-56.96} pcbY={-2.5} pcbRotation="270deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["GND_1", "pin1", "1", "imported_pcb_port_744"], "pin2": ["GND_2", "pin2", "2", "imported_pcb_port_745"], "pin3": ["Ethernet_Pair3_P_3", "pin3", "3", "imported_pcb_port_746"], "pin4": ["Ethernet_Pair1_P_4", "pin4", "4", "imported_pcb_port_747"], "pin5": ["Ethernet_Pair3_N_5", "pin5", "5", "imported_pcb_port_748"], "pin6": ["Ethernet_Pair1_N_6", "pin6", "6", "imported_pcb_port_749"], "pin7": ["GND_7", "pin7", "7", "imported_pcb_port_750"], "pin8": ["GND_8", "pin8", "8", "imported_pcb_port_751"], "pin9": ["Ethernet_Pair2_N_9", "pin9", "9", "imported_pcb_port_752"], "pin10": ["Ethernet_Pair0_N_10", "pin10", "10", "imported_pcb_port_753"], "pin11": ["Ethernet_Pair2_P_11", "pin11", "11", "imported_pcb_port_754"], "pin12": ["Ethernet_Pair0_P_12", "pin12", "12", "imported_pcb_port_755"], "pin13": ["GND_13", "pin13", "13", "imported_pcb_port_756"], "pin14": ["GND_14", "pin14", "14", "imported_pcb_port_757"], "pin15": ["Ethernet_nLED3_15", "pin15", "15", "imported_pcb_port_758"], "pin16": ["Ethernet_SYNC_IN_16", "pin16", "16", "imported_pcb_port_759"], "pin17": ["Ethernet_nLED2_17", "pin17", "17", "imported_pcb_port_760"], "pin18": ["Ethernet_SYNC_OUT_18", "pin18", "18", "imported_pcb_port_761"], "pin19": ["Ethernet_nLED1_19", "pin19", "19", "imported_pcb_port_762"], "pin20": ["EEPROM_nWP_20", "pin20", "20", "imported_pcb_port_763"], "pin21": ["Pi_nLED_Activity_21", "pin21", "21", "imported_pcb_port_764"], "pin22": ["GND_22", "pin22", "22", "imported_pcb_port_765"], "pin23": ["GND_23", "pin23", "23", "imported_pcb_port_766"], "pin24": ["GPIO26_24", "pin24", "24", "imported_pcb_port_767"], "pin25": ["GPIO21_25", "pin25", "25", "imported_pcb_port_768"], "pin26": ["GPIO19_26", "pin26", "26", "imported_pcb_port_769"], "pin27": ["GPIO20_27", "pin27", "27", "imported_pcb_port_770"], "pin28": ["GPIO13_28", "pin28", "28", "imported_pcb_port_771"], "pin29": ["GPIO16_29", "pin29", "29", "imported_pcb_port_772"], "pin30": ["GPIO6_30", "pin30", "30", "imported_pcb_port_773"], "pin31": ["GPIO12_31", "pin31", "31", "imported_pcb_port_774"], "pin32": ["GND_32", "pin32", "32", "imported_pcb_port_775"], "pin33": ["GND_33", "pin33", "33", "imported_pcb_port_776"], "pin34": ["GPIO5_34", "pin34", "34", "imported_pcb_port_777"], "pin35": ["ID_SC_35", "pin35", "35", "imported_pcb_port_778"], "pin36": ["ID_SD_36", "pin36", "36", "imported_pcb_port_779"], "pin37": ["GPIO7_37", "pin37", "37", "imported_pcb_port_780"], "pin38": ["GPIO11_38", "pin38", "38", "imported_pcb_port_781"], "pin39": ["GPIO8_39", "pin39", "39", "imported_pcb_port_782"], "pin40": ["GPIO9_40", "pin40", "40", "imported_pcb_port_783"], "pin41": ["GPIO25_41", "pin41", "41", "imported_pcb_port_784"], "pin42": ["GND_42", "pin42", "42", "imported_pcb_port_785"], "pin43": ["GND_43", "pin43", "43", "imported_pcb_port_786"], "pin44": ["GPIO10_44", "pin44", "44", "imported_pcb_port_787"], "pin45": ["GPIO24_45", "pin45", "45", "imported_pcb_port_788"], "pin46": ["GPIO22_46", "pin46", "46", "imported_pcb_port_789"], "pin47": ["GPIO23_47", "pin47", "47", "imported_pcb_port_790"], "pin48": ["GPIO27_48", "pin48", "48", "imported_pcb_port_791"], "pin49": ["GPIO18_49", "pin49", "49", "imported_pcb_port_792"], "pin50": ["GPIO17_50", "pin50", "50", "imported_pcb_port_793"], "pin51": ["GPIO15_51", "pin51", "51", "imported_pcb_port_794"], "pin52": ["GND_52", "pin52", "52", "imported_pcb_port_795"], "pin53": ["GND_53", "pin53", "53", "imported_pcb_port_796"], "pin54": ["GPIO4_54", "pin54", "54", "imported_pcb_port_797"], "pin55": ["GPIO14_55", "pin55", "55", "imported_pcb_port_798"], "pin56": ["GPIO3_56", "pin56", "56", "imported_pcb_port_799"], "pin57": ["SD_CLK_57", "pin57", "57", "imported_pcb_port_800"], "pin58": ["GPIO2_58", "pin58", "58", "imported_pcb_port_801"], "pin59": ["GND_59", "pin59", "59", "imported_pcb_port_802"], "pin60": ["GND_60", "pin60", "60", "imported_pcb_port_803"], "pin61": ["SD_DAT3_61", "pin61", "61", "imported_pcb_port_804"], "pin62": ["SD_CMD_62", "pin62", "62", "imported_pcb_port_805"], "pin63": ["SD_DAT0_63", "pin63", "63", "imported_pcb_port_806"], "pin64": ["SD_DAT5_64", "pin64", "64", "imported_pcb_port_807"], "pin65": ["GND_65", "pin65", "65", "imported_pcb_port_808"], "pin66": ["GND_66", "pin66", "66", "imported_pcb_port_809"], "pin67": ["SD_DAT1_67", "pin67", "67", "imported_pcb_port_810"], "pin68": ["SD_DAT4_68", "pin68", "68", "imported_pcb_port_811"], "pin69": ["SD_DAT2_69", "pin69", "69", "imported_pcb_port_812"], "pin70": ["SD_DAT7_70", "pin70", "70", "imported_pcb_port_813"], "pin71": ["GND_71", "pin71", "71", "imported_pcb_port_814"], "pin72": ["SD_DAT6_72", "pin72", "72", "imported_pcb_port_815"], "pin73": ["SD_VDD_OVERRIDE_73", "pin73", "73", "imported_pcb_port_816"], "pin74": ["GND_74", "pin74", "74", "imported_pcb_port_817"], "pin75": ["SD_PWR_ON_75", "pin75", "75", "imported_pcb_port_818"], "pin76": ["Reserved_76", "pin76", "76", "imported_pcb_port_819"], "pin77": ["_5V__Input__77", "pin77", "77", "imported_pcb_port_820"], "pin78": ["GPIO_VREF_78", "pin78", "78", "imported_pcb_port_821"], "pin79": ["_5V__Input__79", "pin79", "79", "imported_pcb_port_822"], "pin80": ["SCL0_80", "pin80", "80", "imported_pcb_port_823"], "pin81": ["_5V__Input__81", "pin81", "81", "imported_pcb_port_824"], "pin82": ["SDA0_82", "pin82", "82", "imported_pcb_port_825"], "pin83": ["_5V__Input__83", "pin83", "83", "imported_pcb_port_826"], "pin84": ["CM4_3_3V__Output__84", "pin84", "84", "imported_pcb_port_827"], "pin85": ["_5V__Input__85", "pin85", "85", "imported_pcb_port_828"], "pin86": ["CM4_3_3V__Output__86", "pin86", "86", "imported_pcb_port_829"], "pin87": ["_5V__Input__87", "pin87", "87", "imported_pcb_port_830"], "pin88": ["CM4_1_8V__Output__88", "pin88", "88", "imported_pcb_port_831"], "pin89": ["WL_nDisable_89", "pin89", "89", "imported_pcb_port_832"], "pin90": ["CM4_1_8V__Output__90", "pin90", "90", "imported_pcb_port_833"], "pin91": ["BT_nDisable_91", "pin91", "91", "imported_pcb_port_834"], "pin92": ["RUN_PG_92", "pin92", "92", "imported_pcb_port_835"], "pin93": ["nRPIBOOT_93", "pin93", "93", "imported_pcb_port_836"], "pin94": ["AnalogIP1_94", "pin94", "94", "imported_pcb_port_837"], "pin95": ["PI_LED_nPWR_95", "pin95", "95", "imported_pcb_port_838"], "pin96": ["AnalogIP0_96", "pin96", "96", "imported_pcb_port_839"], "pin97": ["Camera_GPIO_97", "pin97", "97", "imported_pcb_port_840"], "pin98": ["GND_98", "pin98", "98", "imported_pcb_port_841"], "pin99": ["GLOBAL_EN_99", "pin99", "99", "imported_pcb_port_842"], "pin100": ["nEXTRST_100", "pin100", "100", "imported_pcb_port_843"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_744", "1"]} pcbX="-9.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_745", "2"]} pcbX="-9.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_746", "3"]} pcbX="-9.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_747", "4"]} pcbX="-9.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_748", "5"]} pcbX="-9mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_749", "6"]} pcbX="-9mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_750", "7"]} pcbX="-8.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_751", "8"]} pcbX="-8.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_752", "9"]} pcbX="-8.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_753", "10"]} pcbX="-8.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_754", "11"]} pcbX="-7.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_755", "12"]} pcbX="-7.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_756", "13"]} pcbX="-7.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_757", "14"]} pcbX="-7.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_758", "15"]} pcbX="-7mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_759", "16"]} pcbX="-7mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_760", "17"]} pcbX="-6.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_761", "18"]} pcbX="-6.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_762", "19"]} pcbX="-6.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_763", "20"]} pcbX="-6.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_764", "21"]} pcbX="-5.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_765", "22"]} pcbX="-5.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_766", "23"]} pcbX="-5.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_767", "24"]} pcbX="-5.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_768", "25"]} pcbX="-5mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_769", "26"]} pcbX="-5mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_770", "27"]} pcbX="-4.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_771", "28"]} pcbX="-4.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_772", "29"]} pcbX="-4.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_773", "30"]} pcbX="-4.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_774", "31"]} pcbX="-3.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_775", "32"]} pcbX="-3.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_776", "33"]} pcbX="-3.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_777", "34"]} pcbX="-3.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_778", "35"]} pcbX="-3mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_779", "36"]} pcbX="-3mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_780", "37"]} pcbX="-2.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_781", "38"]} pcbX="-2.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_782", "39"]} pcbX="-2.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_783", "40"]} pcbX="-2.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_784", "41"]} pcbX="-1.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_785", "42"]} pcbX="-1.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_786", "43"]} pcbX="-1.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_787", "44"]} pcbX="-1.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_788", "45"]} pcbX="-1mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_789", "46"]} pcbX="-1mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_790", "47"]} pcbX="-0.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_791", "48"]} pcbX="-0.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_792", "49"]} pcbX="-0.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_793", "50"]} pcbX="-0.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_794", "51"]} pcbX="0.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_795", "52"]} pcbX="0.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_796", "53"]} pcbX="0.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_797", "54"]} pcbX="0.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_798", "55"]} pcbX="1mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_799", "56"]} pcbX="1mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_800", "57"]} pcbX="1.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_801", "58"]} pcbX="1.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_802", "59"]} pcbX="1.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_803", "60"]} pcbX="1.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_804", "61"]} pcbX="2.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_805", "62"]} pcbX="2.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_806", "63"]} pcbX="2.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_807", "64"]} pcbX="2.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_808", "65"]} pcbX="3mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_809", "66"]} pcbX="3mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_810", "67"]} pcbX="3.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_811", "68"]} pcbX="3.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_812", "69"]} pcbX="3.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_813", "70"]} pcbX="3.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_814", "71"]} pcbX="4.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_815", "72"]} pcbX="4.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_816", "73"]} pcbX="4.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_817", "74"]} pcbX="4.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_818", "75"]} pcbX="5mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_819", "76"]} pcbX="5mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_820", "77"]} pcbX="5.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_821", "78"]} pcbX="5.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_822", "79"]} pcbX="5.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_823", "80"]} pcbX="5.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_824", "81"]} pcbX="6.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_825", "82"]} pcbX="6.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_826", "83"]} pcbX="6.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_827", "84"]} pcbX="6.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_828", "85"]} pcbX="7mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_829", "86"]} pcbX="7mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_830", "87"]} pcbX="7.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_831", "88"]} pcbX="7.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_832", "89"]} pcbX="7.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_833", "90"]} pcbX="7.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_834", "91"]} pcbX="8.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_835", "92"]} pcbX="8.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_836", "93"]} pcbX="8.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_837", "94"]} pcbX="8.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_838", "95"]} pcbX="9mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_839", "96"]} pcbX="9mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_840", "97"]} pcbX="9.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_841", "98"]} pcbX="9.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_842", "99"]} pcbX="9.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_843", "100"]} pcbX="9.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -11.41, "y": 1.5500000000000043 }, { "x": -10.16, "y": 1.5500000000000043 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -11.41, "y": -1.5499999999999972 }, { "x": -11.41, "y": 1.5500000000000043 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -10.16, "y": -1.5499999999999972 }, { "x": -11.41, "y": -1.5499999999999972 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -10.016506, "y": -2.664999999999999 }, { "x": -9.8, "y": -2.289999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -9.8, "y": -2.289999999999999 }, { "x": -9.583494, "y": -2.664999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -9.583494, "y": -2.664999999999999 }, { "x": -10.016506, "y": -2.664999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 10.16, "y": 1.5499999999999972 }, { "x": 11.41, "y": 1.5499999999999972 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 11.41, "y": 1.5499999999999972 }, { "x": 11.41, "y": -1.5500000000000043 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 11.41, "y": -1.5500000000000043 }, { "x": 10.16, "y": -1.5500000000000043 }]} strokeWidth={0.12}/>
    <fabricationnotepath route={[{ "x": -11.3, "y": 1.4400000000000048 }, { "x": 11.3, "y": 1.4399999999999977 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -11.3, "y": -1.4399999999999977 }, { "x": -11.3, "y": 1.4400000000000048 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -10, "y": -1.4399999999999977 }, { "x": -9.8, "y": -1.1199999999999974 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -9.8, "y": -1.1199999999999974 }, { "x": -9.6, "y": -1.4399999999999977 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": 11.3, "y": 1.4399999999999977 }, { "x": 11.3, "y": -1.4400000000000048 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": 11.3, "y": -1.4400000000000048 }, { "x": -11.3, "y": -1.4399999999999977 }]} strokeWidth={0.1}/>
    <fabricationnotetext pcbX={0} pcbY={-3.0899999999999963} anchorAlignment="center" text="Hirose_DF40HC(3.0)-100DS-0.4V_2x50_P0.4mm" font="tscircuit2024" fontSize={1} pcbRotation="0deg"/>
    <fabricationnotetext pcbX={0} pcbY={0} anchorAlignment="center" text="REF**" font="tscircuit2024" fontSize={1} pcbRotation="0deg"/>
    <silkscreentext pcbX={0} pcbY={3.0899999999999963} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="270deg" layer="top" text="REF**"/>
    <courtyardrect pcbX={0} pcbY={0} width={23.6} height={4.78} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"DF40HC(3.0)-100DS-0.4V(51)"} pinAttributes={{ "pin3": { "doNotConnect": true }, "pin4": { "doNotConnect": true }, "pin5": { "doNotConnect": true }, "pin6": { "doNotConnect": true }, "pin9": { "doNotConnect": true }, "pin10": { "doNotConnect": true }, "pin11": { "doNotConnect": true }, "pin12": { "doNotConnect": true }, "pin15": { "doNotConnect": true }, "pin16": { "doNotConnect": true }, "pin17": { "doNotConnect": true }, "pin18": { "doNotConnect": true }, "pin19": { "doNotConnect": true }, "pin20": { "doNotConnect": true }, "pin21": { "doNotConnect": true }, "pin24": { "doNotConnect": true }, "pin25": { "doNotConnect": true }, "pin26": { "doNotConnect": true }, "pin27": { "doNotConnect": true }, "pin28": { "doNotConnect": true }, "pin29": { "doNotConnect": true }, "pin30": { "doNotConnect": true }, "pin31": { "doNotConnect": true }, "pin34": { "doNotConnect": true }, "pin35": { "doNotConnect": true }, "pin36": { "doNotConnect": true }, "pin37": { "doNotConnect": true }, "pin38": { "doNotConnect": true }, "pin39": { "doNotConnect": true }, "pin40": { "doNotConnect": true }, "pin41": { "doNotConnect": true }, "pin44": { "doNotConnect": true }, "pin45": { "doNotConnect": true }, "pin46": { "doNotConnect": true }, "pin47": { "doNotConnect": true }, "pin48": { "doNotConnect": true }, "pin49": { "doNotConnect": true }, "pin50": { "doNotConnect": true }, "pin51": { "doNotConnect": true }, "pin54": { "doNotConnect": true }, "pin55": { "doNotConnect": true }, "pin56": { "doNotConnect": true }, "pin57": { "doNotConnect": true }, "pin58": { "doNotConnect": true }, "pin61": { "doNotConnect": true }, "pin62": { "doNotConnect": true }, "pin63": { "doNotConnect": true }, "pin64": { "doNotConnect": true }, "pin67": { "doNotConnect": true }, "pin68": { "doNotConnect": true }, "pin69": { "doNotConnect": true }, "pin70": { "doNotConnect": true }, "pin72": { "doNotConnect": true }, "pin73": { "doNotConnect": true }, "pin75": { "doNotConnect": true }, "pin76": { "doNotConnect": true }, "pin88": { "doNotConnect": true }, "pin89": { "doNotConnect": true }, "pin90": { "doNotConnect": true }, "pin91": { "doNotConnect": true }, "pin92": { "doNotConnect": true }, "pin94": { "doNotConnect": true }, "pin95": { "doNotConnect": true }, "pin96": { "doNotConnect": true }, "pin97": { "doNotConnect": true }, "pin100": { "doNotConnect": true } }}/>
    <chip name="J2" pcbX={-23.04} pcbY={-2.5} pcbRotation="270deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["USB_OTG_ID_101", "pin1", "1", "imported_pcb_port_844"], "pin2": ["PCIe_CLK_nREQ_102", "pin2", "2", "imported_pcb_port_845"], "pin3": ["USB_N_103", "pin3", "3", "imported_pcb_port_846"], "pin4": ["Reserved_104", "pin4", "4", "imported_pcb_port_847"], "pin5": ["USB_P_105", "pin5", "5", "imported_pcb_port_848"], "pin6": ["Reserved_106", "pin6", "6", "imported_pcb_port_849"], "pin7": ["GND_107", "pin7", "7", "imported_pcb_port_850"], "pin8": ["GND_108", "pin8", "8", "imported_pcb_port_851"], "pin9": ["PCIe_nRST_109", "pin9", "9", "imported_pcb_port_852"], "pin10": ["PCIe_CLK_P_110", "pin10", "10", "imported_pcb_port_853"], "pin11": ["VDAC_COMP_111", "pin11", "11", "imported_pcb_port_854"], "pin12": ["PCIe_CLK_N_112", "pin12", "12", "imported_pcb_port_855"], "pin13": ["GND_113", "pin13", "13", "imported_pcb_port_856"], "pin14": ["GND_114", "pin14", "14", "imported_pcb_port_857"], "pin15": ["CAM1_D0_N_115", "pin15", "15", "imported_pcb_port_858"], "pin16": ["PCIe_RX_P_116", "pin16", "16", "imported_pcb_port_859"], "pin17": ["CAM1_D0_P_117", "pin17", "17", "imported_pcb_port_860"], "pin18": ["PCIe_RX_N_118", "pin18", "18", "imported_pcb_port_861"], "pin19": ["GND_119", "pin19", "19", "imported_pcb_port_862"], "pin20": ["GND_120", "pin20", "20", "imported_pcb_port_863"], "pin21": ["CAM1_D1_N_121", "pin21", "21", "imported_pcb_port_864"], "pin22": ["PCIe_TX_P_122", "pin22", "22", "imported_pcb_port_865"], "pin23": ["CAM1_D1_P_123", "pin23", "23", "imported_pcb_port_866"], "pin24": ["PCIe_TX_N_124", "pin24", "24", "imported_pcb_port_867"], "pin25": ["GND_125", "pin25", "25", "imported_pcb_port_868"], "pin26": ["GND_126", "pin26", "26", "imported_pcb_port_869"], "pin27": ["CAM1_C_N_127", "pin27", "27", "imported_pcb_port_870"], "pin28": ["CAM0_D0_N_128", "pin28", "28", "imported_pcb_port_871"], "pin29": ["CAM1_C_P_129", "pin29", "29", "imported_pcb_port_872"], "pin30": ["CAM0_D0_P_130", "pin30", "30", "imported_pcb_port_873"], "pin31": ["GND_131", "pin31", "31", "imported_pcb_port_874"], "pin32": ["GND_132", "pin32", "32", "imported_pcb_port_875"], "pin33": ["CAM1_D2_N_133", "pin33", "33", "imported_pcb_port_876"], "pin34": ["CAM0_D1_N_134", "pin34", "34", "imported_pcb_port_877"], "pin35": ["CAM1_D2_P_135", "pin35", "35", "imported_pcb_port_878"], "pin36": ["CAM0_D1_P_136", "pin36", "36", "imported_pcb_port_879"], "pin37": ["GND_137", "pin37", "37", "imported_pcb_port_880"], "pin38": ["GND_138", "pin38", "38", "imported_pcb_port_881"], "pin39": ["CAM1_D3_N_139", "pin39", "39", "imported_pcb_port_882"], "pin40": ["CAM0_C_N_140", "pin40", "40", "imported_pcb_port_883"], "pin41": ["CAM1_D3_P_141", "pin41", "41", "imported_pcb_port_884"], "pin42": ["CAM0_C_P_142", "pin42", "42", "imported_pcb_port_885"], "pin43": ["HDMI1_HOTPLUG_143", "pin43", "43", "imported_pcb_port_886"], "pin44": ["GND_144", "pin44", "44", "imported_pcb_port_887"], "pin45": ["HDMI1_SDA_145", "pin45", "45", "imported_pcb_port_888"], "pin46": ["HDMI1_TX2_P_146", "pin46", "46", "imported_pcb_port_889"], "pin47": ["HDMI1_SCL_147", "pin47", "47", "imported_pcb_port_890"], "pin48": ["HDMI1_TX2_N_148", "pin48", "48", "imported_pcb_port_891"], "pin49": ["HDMI1_CEC_149", "pin49", "49", "imported_pcb_port_892"], "pin50": ["GND_150", "pin50", "50", "imported_pcb_port_893"], "pin51": ["HDMI0_CEC_151", "pin51", "51", "imported_pcb_port_894"], "pin52": ["HDMI1_TX1_P_152", "pin52", "52", "imported_pcb_port_895"], "pin53": ["HDMI0_HOTPLUG_153", "pin53", "53", "imported_pcb_port_896"], "pin54": ["HDMI1_TX1_N_154", "pin54", "54", "imported_pcb_port_897"], "pin55": ["GND_155", "pin55", "55", "imported_pcb_port_898"], "pin56": ["GND_156", "pin56", "56", "imported_pcb_port_899"], "pin57": ["DSI0_D0_N_157", "pin57", "57", "imported_pcb_port_900"], "pin58": ["HDMI1_TX0_P_158", "pin58", "58", "imported_pcb_port_901"], "pin59": ["DSI0_D0_P_159", "pin59", "59", "imported_pcb_port_902"], "pin60": ["HDMI1_TX0_N_160", "pin60", "60", "imported_pcb_port_903"], "pin61": ["GND_161", "pin61", "61", "imported_pcb_port_904"], "pin62": ["GND_162", "pin62", "62", "imported_pcb_port_905"], "pin63": ["DSI0_D1_N_163", "pin63", "63", "imported_pcb_port_906"], "pin64": ["HDMI1_CLK_P_164", "pin64", "64", "imported_pcb_port_907"], "pin65": ["DSI0_D1_P_165", "pin65", "65", "imported_pcb_port_908"], "pin66": ["HDMI1_CLK_N_166", "pin66", "66", "imported_pcb_port_909"], "pin67": ["GND_167", "pin67", "67", "imported_pcb_port_910"], "pin68": ["GND_168", "pin68", "68", "imported_pcb_port_911"], "pin69": ["DSI0_C_N_169", "pin69", "69", "imported_pcb_port_912"], "pin70": ["HDMI0_TX2_P_170", "pin70", "70", "imported_pcb_port_913"], "pin71": ["DSI0_C_P_171", "pin71", "71", "imported_pcb_port_914"], "pin72": ["HDMI0_TX2_N_172", "pin72", "72", "imported_pcb_port_915"], "pin73": ["GND_173", "pin73", "73", "imported_pcb_port_916"], "pin74": ["GND_174", "pin74", "74", "imported_pcb_port_917"], "pin75": ["DSI1_D0_N_175", "pin75", "75", "imported_pcb_port_918"], "pin76": ["HDMI0_TX1_P_176", "pin76", "76", "imported_pcb_port_919"], "pin77": ["DSI1_D0_P_177", "pin77", "77", "imported_pcb_port_920"], "pin78": ["HDMI0_TX1_N_178", "pin78", "78", "imported_pcb_port_921"], "pin79": ["GND_179", "pin79", "79", "imported_pcb_port_922"], "pin80": ["GND_180", "pin80", "80", "imported_pcb_port_923"], "pin81": ["DSI1_D1_N_181", "pin81", "81", "imported_pcb_port_924"], "pin82": ["HDMI0_TX0_P_182", "pin82", "82", "imported_pcb_port_925"], "pin83": ["DSI1_D1_P_183", "pin83", "83", "imported_pcb_port_926"], "pin84": ["HDMI0_TX0_N_184", "pin84", "84", "imported_pcb_port_927"], "pin85": ["GND_185", "pin85", "85", "imported_pcb_port_928"], "pin86": ["GND_186", "pin86", "86", "imported_pcb_port_929"], "pin87": ["DSI1_C_N_187", "pin87", "87", "imported_pcb_port_930"], "pin88": ["HDMI0_CLK_P_188", "pin88", "88", "imported_pcb_port_931"], "pin89": ["DSI1_C_P_189", "pin89", "89", "imported_pcb_port_932"], "pin90": ["HDMI0_CLK_N_190", "pin90", "90", "imported_pcb_port_933"], "pin91": ["GND_191", "pin91", "91", "imported_pcb_port_934"], "pin92": ["GND_192", "pin92", "92", "imported_pcb_port_935"], "pin93": ["DSI1_D2_N_193", "pin93", "93", "imported_pcb_port_936"], "pin94": ["DSI1_D3_N_194", "pin94", "94", "imported_pcb_port_937"], "pin95": ["DSI1_D2_P_195", "pin95", "95", "imported_pcb_port_938"], "pin96": ["DSI1_D3_P_196", "pin96", "96", "imported_pcb_port_939"], "pin97": ["GND_197", "pin97", "97", "imported_pcb_port_940"], "pin98": ["GND_198", "pin98", "98", "imported_pcb_port_941"], "pin99": ["HDMI0_SDA_199", "pin99", "99", "imported_pcb_port_942"], "pin100": ["HDMI0_SCL_200", "pin100", "100", "imported_pcb_port_943"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_844", "1"]} pcbX="-9.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_845", "2"]} pcbX="-9.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_846", "3"]} pcbX="-9.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_847", "4"]} pcbX="-9.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_848", "5"]} pcbX="-9mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_849", "6"]} pcbX="-9mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_850", "7"]} pcbX="-8.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_851", "8"]} pcbX="-8.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_852", "9"]} pcbX="-8.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_853", "10"]} pcbX="-8.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_854", "11"]} pcbX="-7.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_855", "12"]} pcbX="-7.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_856", "13"]} pcbX="-7.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_857", "14"]} pcbX="-7.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_858", "15"]} pcbX="-7mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_859", "16"]} pcbX="-7mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_860", "17"]} pcbX="-6.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_861", "18"]} pcbX="-6.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_862", "19"]} pcbX="-6.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_863", "20"]} pcbX="-6.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_864", "21"]} pcbX="-5.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_865", "22"]} pcbX="-5.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_866", "23"]} pcbX="-5.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_867", "24"]} pcbX="-5.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_868", "25"]} pcbX="-5mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_869", "26"]} pcbX="-5mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_870", "27"]} pcbX="-4.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_871", "28"]} pcbX="-4.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_872", "29"]} pcbX="-4.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_873", "30"]} pcbX="-4.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_874", "31"]} pcbX="-3.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_875", "32"]} pcbX="-3.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_876", "33"]} pcbX="-3.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_877", "34"]} pcbX="-3.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_878", "35"]} pcbX="-3mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_879", "36"]} pcbX="-3mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_880", "37"]} pcbX="-2.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_881", "38"]} pcbX="-2.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_882", "39"]} pcbX="-2.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_883", "40"]} pcbX="-2.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_884", "41"]} pcbX="-1.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_885", "42"]} pcbX="-1.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_886", "43"]} pcbX="-1.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_887", "44"]} pcbX="-1.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_888", "45"]} pcbX="-1mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_889", "46"]} pcbX="-1mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_890", "47"]} pcbX="-0.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_891", "48"]} pcbX="-0.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_892", "49"]} pcbX="-0.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_893", "50"]} pcbX="-0.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_894", "51"]} pcbX="0.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_895", "52"]} pcbX="0.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_896", "53"]} pcbX="0.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_897", "54"]} pcbX="0.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_898", "55"]} pcbX="1mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_899", "56"]} pcbX="1mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_900", "57"]} pcbX="1.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_901", "58"]} pcbX="1.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_902", "59"]} pcbX="1.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_903", "60"]} pcbX="1.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_904", "61"]} pcbX="2.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_905", "62"]} pcbX="2.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_906", "63"]} pcbX="2.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_907", "64"]} pcbX="2.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_908", "65"]} pcbX="3mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_909", "66"]} pcbX="3mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_910", "67"]} pcbX="3.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_911", "68"]} pcbX="3.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_912", "69"]} pcbX="3.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_913", "70"]} pcbX="3.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_914", "71"]} pcbX="4.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_915", "72"]} pcbX="4.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_916", "73"]} pcbX="4.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_917", "74"]} pcbX="4.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_918", "75"]} pcbX="5mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_919", "76"]} pcbX="5mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_920", "77"]} pcbX="5.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_921", "78"]} pcbX="5.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_922", "79"]} pcbX="5.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_923", "80"]} pcbX="5.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_924", "81"]} pcbX="6.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_925", "82"]} pcbX="6.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_926", "83"]} pcbX="6.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_927", "84"]} pcbX="6.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_928", "85"]} pcbX="7mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_929", "86"]} pcbX="7mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_930", "87"]} pcbX="7.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_931", "88"]} pcbX="7.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_932", "89"]} pcbX="7.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_933", "90"]} pcbX="7.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_934", "91"]} pcbX="8.2mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_935", "92"]} pcbX="8.2mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_936", "93"]} pcbX="8.6mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_937", "94"]} pcbX="8.6mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_938", "95"]} pcbX="9mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_939", "96"]} pcbX="9mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_940", "97"]} pcbX="9.4mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_941", "98"]} pcbX="9.4mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_942", "99"]} pcbX="9.8mm" pcbY="-1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_943", "100"]} pcbX="9.8mm" pcbY="1.54mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.05mm" width="0.2mm" height="0.7mm" shape="rect"/>
    <silkscreenpath route={[{ "x": -11.41, "y": 1.5500000000000007 }, { "x": -10.16, "y": 1.5500000000000007 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -11.41, "y": -1.5499999999999972 }, { "x": -11.41, "y": 1.5500000000000007 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -10.16, "y": -1.5499999999999972 }, { "x": -11.41, "y": -1.5499999999999972 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -10.016506, "y": -2.664999999999999 }, { "x": -9.8, "y": -2.289999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -9.8, "y": -2.289999999999999 }, { "x": -9.583494, "y": -2.664999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": -9.583494, "y": -2.664999999999999 }, { "x": -10.016506, "y": -2.664999999999999 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 10.16, "y": 1.5500000000000007 }, { "x": 11.41, "y": 1.5500000000000007 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 11.41, "y": 1.5500000000000007 }, { "x": 11.41, "y": -1.5499999999999972 }]} strokeWidth={0.12}/>
    <silkscreenpath route={[{ "x": 11.41, "y": -1.5499999999999972 }, { "x": 10.16, "y": -1.5499999999999972 }]} strokeWidth={0.12}/>
    <fabricationnotepath route={[{ "x": -11.3, "y": 1.4400000000000013 }, { "x": 11.3, "y": 1.4400000000000013 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -11.3, "y": -1.4399999999999977 }, { "x": -11.3, "y": 1.4400000000000013 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -10, "y": -1.4399999999999977 }, { "x": -9.8, "y": -1.1199999999999974 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": -9.8, "y": -1.1199999999999974 }, { "x": -9.6, "y": -1.4399999999999977 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": 11.3, "y": 1.4400000000000013 }, { "x": 11.3, "y": -1.4399999999999977 }]} strokeWidth={0.1}/>
    <fabricationnotepath route={[{ "x": 11.3, "y": -1.4399999999999977 }, { "x": -11.3, "y": -1.4399999999999977 }]} strokeWidth={0.1}/>
    <fabricationnotetext pcbX={0} pcbY={-3.09} anchorAlignment="center" text="Hirose_DF40HC(3.0)-100DS-0.4V_2x50_P0.4mm" font="tscircuit2024" fontSize={1} pcbRotation="0deg"/>
    <fabricationnotetext pcbX={0} pcbY={0} anchorAlignment="center" text="REF**" font="tscircuit2024" fontSize={1} pcbRotation="0deg"/>
    <silkscreentext pcbX={0} pcbY={3.09} anchorAlignment="center" fontSize={1} font="tscircuit2024" pcbRotation="270deg" layer="top" text="REF**"/>
    <courtyardrect pcbX={0} pcbY={0} width={23.6} height={4.78} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"DF40HC(3.0)-100DS-0.4V(51)"} pinAttributes={{ "pin4": { "doNotConnect": true }, "pin6": { "doNotConnect": true }, "pin11": { "doNotConnect": true }, "pin15": { "doNotConnect": true }, "pin17": { "doNotConnect": true }, "pin21": { "doNotConnect": true }, "pin23": { "doNotConnect": true }, "pin27": { "doNotConnect": true }, "pin28": { "doNotConnect": true }, "pin29": { "doNotConnect": true }, "pin30": { "doNotConnect": true }, "pin33": { "doNotConnect": true }, "pin34": { "doNotConnect": true }, "pin35": { "doNotConnect": true }, "pin36": { "doNotConnect": true }, "pin39": { "doNotConnect": true }, "pin40": { "doNotConnect": true }, "pin41": { "doNotConnect": true }, "pin42": { "doNotConnect": true }, "pin43": { "doNotConnect": true }, "pin45": { "doNotConnect": true }, "pin46": { "doNotConnect": true }, "pin47": { "doNotConnect": true }, "pin48": { "doNotConnect": true }, "pin49": { "doNotConnect": true }, "pin52": { "doNotConnect": true }, "pin54": { "doNotConnect": true }, "pin57": { "doNotConnect": true }, "pin58": { "doNotConnect": true }, "pin59": { "doNotConnect": true }, "pin60": { "doNotConnect": true }, "pin63": { "doNotConnect": true }, "pin64": { "doNotConnect": true }, "pin65": { "doNotConnect": true }, "pin66": { "doNotConnect": true }, "pin69": { "doNotConnect": true }, "pin71": { "doNotConnect": true } }}/>
    <capacitor name="C1100" pcbX={22.6} pcbY={0.95} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_944", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_945", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.270002} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C1100"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402310000000028} height={1.0400040000000002} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C1101" pcbX={15.4} pcbY={0.95} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_946", "pin2"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_947", "pin1"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.4499991} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C1101"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.7000464000000015} height={1.3999982000000002} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.000001} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C1103" pcbX={18.5} pcbY={-12.05} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_948", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_949", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C1103"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402310000000028} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C1104" pcbX={7.3} pcbY={-12.4} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_950", "pin2"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_951", "pin1"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C1104"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.840231000000001} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C612" pcbX={-10} pcbY={-6.9} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_952", "pin2"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_953", "pin1"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C612"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402309999999993} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C613" pcbX={3.6} pcbY={-25.3} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_954", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_955", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700020000000016} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C613"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402310000000002} height={1.0400040000000033} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1.5e-11} supplierPartNumbers={{ "jlcpcb": ["C1548"] }}/>
    <capacitor name="C614" pcbX={-3.3} pcbY={-27.5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_956", "pin2"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_957", "pin1"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700020000000016} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C614"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402309999999997} height={1.0400040000000033} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1.5e-11} supplierPartNumbers={{ "jlcpcb": ["C1548"] }}/>
    <capacitor name="C620" pcbX={8.9} pcbY={-11.58} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_958", "pin2"]} pcbX="0mm" pcbY="0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_959", "pin1"]} pcbX="0mm" pcbY="-0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.6701154999999996} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C620"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.0400039999999997} height={1.8402309999999993} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-8} supplierPartNumbers={{ "jlcpcb": ["C15195"] }}/>
    <capacitor name="C621" pcbX={8.9} pcbY={-9.58} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_960", "pin2"]} pcbX="0mm" pcbY="0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_961", "pin1"]} pcbX="0mm" pcbY="-0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.6701154999999996} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C621"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.0400039999999997} height={1.8402309999999993} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-8} supplierPartNumbers={{ "jlcpcb": ["C15195"] }}/>
    <capacitor name="C622" pcbX={8.9} pcbY={-7.58} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_962", "pin2"]} pcbX="0mm" pcbY="0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_963", "pin1"]} pcbX="0mm" pcbY="-0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.6701155000000005} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C622"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.0400039999999997} height={1.8402310000000002} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-8} supplierPartNumbers={{ "jlcpcb": ["C15195"] }}/>
    <capacitor name="C623" pcbX={8.9} pcbY={-5.58} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_964", "pin2"]} pcbX="0mm" pcbY="0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_965", "pin1"]} pcbX="0mm" pcbY="-0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.6701155000000005} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C623"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.0400039999999997} height={1.840231000000001} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-8} supplierPartNumbers={{ "jlcpcb": ["C15195"] }}/>
    <capacitor name="C624" pcbX={4.5} pcbY={29.3} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_966", "pin2"]} pcbX="0mm" pcbY="-0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_967", "pin1"]} pcbX="0mm" pcbY="0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.6701155000000014} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C624"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.0400039999999997} height={1.8402310000000028} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C625" pcbX={8} pcbY={31.25} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_968", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_969", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700020000000052} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C625"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402310000000002} height={1.0400040000000033} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C630" pcbX={38.2} pcbY={5.65} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_970", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_971", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.4499991000000003} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C630"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.700046400000012} height={1.3999982000000006} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.0000022} supplierPartNumbers={{ "jlcpcb": ["C23630"] }}/>
    <capacitor name="C631" pcbX={31.800000000000004} pcbY={5.65} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_972", "pin2"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_973", "pin1"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.4499991000000003} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C631"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.700046400000005} height={1.3999982000000006} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.0000022} supplierPartNumbers={{ "jlcpcb": ["C23630"] }}/>
    <capacitor name="C632" pcbX={14} pcbY={3.1000000000000005} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_974", "pin2"]} pcbX="0mm" pcbY="-0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_975", "pin1"]} pcbX="0mm" pcbY="0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={2.1000232} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C632"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.3999981999999989} height={2.7000464} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.000001} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C633" pcbX={14} pcbY={13} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_976", "pin2"]} pcbX="0mm" pcbY="0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_977", "pin1"]} pcbX="0mm" pcbY="-0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={2.1000232000000008} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C633"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.3999981999999989} height={2.7000464000000015} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.000001} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C634" pcbX={24} pcbY={3.1000000000000005} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_978", "pin2"]} pcbX="0mm" pcbY="-0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_979", "pin1"]} pcbX="0mm" pcbY="0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={2.1000232} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C634"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.3999981999999989} height={2.7000464} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.000001} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C635" pcbX={24} pcbY={13} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_980", "pin2"]} pcbX="0mm" pcbY="0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_981", "pin1"]} pcbX="0mm" pcbY="-0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={2.1000232000000008} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C635"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.3999981999999989} height={2.7000464000000015} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.000001} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C636" pcbX={12} pcbY={18.8} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_982", "pin2"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_983", "pin1"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700020000000016} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C636"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402309999999993} height={1.0400040000000033} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C637" pcbX={14} pcbY={16.4} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_984", "pin2"]} pcbX="0mm" pcbY="-0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_985", "pin1"]} pcbX="0mm" pcbY="0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={2.1000232000000025} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C637"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.3999981999999989} height={2.7000464000000015} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.000001} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C638" pcbX={12} pcbY={23.2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_986", "pin2"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_987", "pin1"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700020000000016} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C638"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402309999999993} height={1.0400040000000033} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C639" pcbX={14} pcbY={25.8} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_988", "pin2"]} pcbX="0mm" pcbY="0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_989", "pin1"]} pcbX="0mm" pcbY="-0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={2.100023199999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C639"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.3999981999999989} height={2.700046399999998} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.000001} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C640" pcbX={24} pcbY={18.8} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_990", "pin2"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_991", "pin1"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700020000000016} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C640"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402310000000028} height={1.0400040000000033} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C641" pcbX={26} pcbY={16.4} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_992", "pin2"]} pcbX="0mm" pcbY="-0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_993", "pin1"]} pcbX="0mm" pcbY="0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={2.1000232000000025} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C641"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.3999981999999989} height={2.7000464000000015} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.000001} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C642" pcbX={24} pcbY={23.2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_994", "pin2"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_995", "pin1"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700020000000016} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C642"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402310000000028} height={1.0400040000000033} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C643" pcbX={26} pcbY={25.8} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_996", "pin2"]} pcbX="0mm" pcbY="0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_997", "pin1"]} pcbX="0mm" pcbY="-0.700024mm" layer="top" coveredWithSolderMask={false} width="0.8999982mm" height="0.7999984mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={2.100023199999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C643"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.3999981999999989} height={2.700046399999998} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.000001} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C644" pcbX={31.9} pcbY={12.65} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_998", "pin2"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_999", "pin1"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C644"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402310000000028} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C645" pcbX={38.1} pcbY={12.65} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1000", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1001", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C645"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402310000000028} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C646" pcbX={12} pcbY={10.2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1002", "pin2"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1003", "pin1"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C646"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402309999999993} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C647" pcbX={22} pcbY={10.2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1004", "pin2"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1005", "pin1"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C647"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402310000000028} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C930" pcbX={-14.75} pcbY={-41.5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1006", "pin2"]} pcbX="0mm" pcbY="-0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1007", "pin1"]} pcbX="0mm" pcbY="0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.6701155000000014} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C930"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.0400039999999997} height={1.8402310000000028} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C931" pcbX={-5.6} pcbY={-32.25} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1008", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1009", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700020000000016} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C931"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402310000000002} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C932" pcbX={-14.75} pcbY={-28.5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1010", "pin2"]} pcbX="0mm" pcbY="0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1011", "pin1"]} pcbX="0mm" pcbY="-0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.6701155000000014} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C932"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.0400039999999997} height={1.8402310000000028} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C933" pcbX={-18.5} pcbY={-37.75} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1012", "pin2"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1013", "pin1"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.270001999999998} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C933"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402310000000028} height={1.0400039999999962} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C934" pcbX={-21} pcbY={-42} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1014", "pin2"]} pcbX="0mm" pcbY="0.999998mm" layer="top" coveredWithSolderMask={false} width="1.35001mm" height="1.4100048mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1015", "pin1"]} pcbX="0mm" pcbY="-0.999998mm" layer="top" coveredWithSolderMask={false} width="1.35001mm" height="1.4100048mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={2.705000399999996} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C934"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8500099999999975} height={3.9100007999999917} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.00001} supplierPartNumbers={{ "jlcpcb": ["C15850"] }}/>
    <capacitor name="C935" pcbX={-10.75} pcbY={-41.5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1016", "pin2"]} pcbX="0mm" pcbY="-0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1017", "pin1"]} pcbX="0mm" pcbY="0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.6701155000000014} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C935"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.0400039999999997} height={1.8402310000000028} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C936" pcbX={-7.3} pcbY={-43} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1018", "pin2"]} pcbX="0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1019", "pin1"]} pcbX="-0.700024mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.7999984mm" height="0.8999982mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.4499990999999994} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C936"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.7000463999999997} height={1.3999981999999989} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={0.000001} supplierPartNumbers={{ "jlcpcb": ["C15849"] }}/>
    <capacitor name="C937" pcbX={-12.75} pcbY={-44.3} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1020", "pin2"]} pcbX="0mm" pcbY="0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1021", "pin1"]} pcbX="0mm" pcbY="-0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.6701155000000014} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C937"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.0400039999999997} height={1.8402310000000028} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-7} supplierPartNumbers={{ "jlcpcb": ["C1525"] }}/>
    <capacitor name="C938" pcbX={-5.6} pcbY={-37.75} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1022", "pin2"]} pcbX="0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1023", "pin1"]} pcbX="-0.420116mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.499999mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.270001999999998} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C938"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.8402310000000002} height={1.0400039999999962} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-8} supplierPartNumbers={{ "jlcpcb": ["C15195"] }}/>
    <capacitor name="C939" pcbX={-21.5} pcbY={-33} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1024", "pin2"]} pcbX="0mm" pcbY="0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1025", "pin1"]} pcbX="0mm" pcbY="-0.420116mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.499999mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.6701155000000014} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="C939"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.0400040000000033} height={1.8402310000000028} layer="top" pcbRotation="0deg"/>
          </footprint>} capacitance={1e-8} supplierPartNumbers={{ "jlcpcb": ["C15195"] }}/>
    <resistor name="R1100" pcbX={18} pcbY={-3.2} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1026", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1027", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R1100"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.931289999999997} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={10000} supplierPartNumbers={{ "jlcpcb": ["C25744"] }}/>
    <resistor name="R1103" pcbX={18.5} pcbY={-14.3} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1028", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1029", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R1103"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.931289999999997} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={47000} supplierPartNumbers={{ "jlcpcb": ["C25792"] }}/>
    <resistor name="R2520" pcbX={-10.3} pcbY={-28.4} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1030", "pin2"]} pcbX="0mm" pcbY="0.432816mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.565658mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1031", "pin1"]} pcbX="0mm" pcbY="-0.432816mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.565658mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.7156449999999985} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R2520"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.0400039999999997} height={1.9312900000000006} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={33000} manufacturerPartNumber={"0402WGF3302TCE"} supplierPartNumbers={{ "jlcpcb": ["C25779"] }}/>
    <resistor name="R2521" pcbX={-8} pcbY={-28.4} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1032", "pin2"]} pcbX="0mm" pcbY="0.432816mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.565658mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1033", "pin1"]} pcbX="0mm" pcbY="-0.432816mm" layer="top" coveredWithSolderMask={false} width="0.540004mm" height="0.565658mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.7156449999999985} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R2521"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.0400039999999997} height={1.9312900000000006} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={82000} manufacturerPartNumber={"0402WGF8202TCE"} supplierPartNumbers={{ "jlcpcb": ["C4142"] }}/>
    <resistor name="R610" pcbX={11.2} pcbY={-12} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1034", "pin2"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1035", "pin1"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R610"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.9312899999999988} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={1000} supplierPartNumbers={{ "jlcpcb": ["C11702"] }}/>
    <resistor name="R611" pcbX={11.2} pcbY={-10} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1036", "pin2"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1037", "pin1"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R611"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.9312899999999988} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={1000} supplierPartNumbers={{ "jlcpcb": ["C11702"] }}/>
    <resistor name="R612" pcbX={11.2} pcbY={-8} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1038", "pin2"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1039", "pin1"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R612"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.9312899999999988} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={1000} supplierPartNumbers={{ "jlcpcb": ["C11702"] }}/>
    <resistor name="R613" pcbX={11.2} pcbY={-6} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1040", "pin2"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1041", "pin1"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R613"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.9312899999999988} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={1000} supplierPartNumbers={{ "jlcpcb": ["C11702"] }}/>
    <resistor name="R630" pcbX={3} pcbY={34.8} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1042", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1043", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.270001999999998} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R630"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.9312899999999997} height={1.0400039999999962} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={4700} supplierPartNumbers={{ "jlcpcb": ["C25900"] }}/>
    <resistor name="R631" pcbX={6} pcbY={34.8} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1044", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1045", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.270001999999998} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R631"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.9312900000000006} height={1.0400039999999962} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={4700} supplierPartNumbers={{ "jlcpcb": ["C25900"] }}/>
    <resistor name="R632" pcbX={32} pcbY={18.5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1046", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1047", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700020000000016} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R632"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.9312900000000006} height={1.0400040000000033} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={4700} supplierPartNumbers={{ "jlcpcb": ["C25900"] }}/>
    <resistor name="R633" pcbX={32} pcbY={21.5} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1048", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1049", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700020000000016} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R633"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.9312900000000006} height={1.0400040000000033} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={4700} supplierPartNumbers={{ "jlcpcb": ["C25900"] }}/>
    <resistor name="R634" pcbX={38} pcbY={2.9} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1050", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1051", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700020000000003} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R634"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.9312900000000042} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={47000} supplierPartNumbers={{ "jlcpcb": ["C25792"] }}/>
    <resistor name="R635" pcbX={38} pcbY={10} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1052", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1053", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.2700019999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R635"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.9312900000000042} height={1.0400039999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={47000} supplierPartNumbers={{ "jlcpcb": ["C25792"] }}/>
    <resistor name="R930" pcbX={-18.5} pcbY={-35.75} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1054", "pin2"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1055", "pin1"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.270001999999998} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R930"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.931289999999997} height={1.0400039999999962} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={10000} supplierPartNumbers={{ "jlcpcb": ["C25744"] }}/>
    <resistor name="R931" pcbX={-18.5} pcbY={-32.8} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1056", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1057", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.270001999999998} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R931"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.931289999999997} height={1.0400039999999962} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={100000} supplierPartNumbers={{ "jlcpcb": ["C25741"] }}/>
    <resistor name="R932" pcbX={-2.5} pcbY={-37.75} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1058", "pin2"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1059", "pin1"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.270001999999998} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R932"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.9312899999999997} height={1.0400039999999962} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={1000} supplierPartNumbers={{ "jlcpcb": ["C11702"] }}/>
    <resistor name="R933" pcbX={-3} pcbY={-33.8} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1060", "pin2"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1061", "pin1"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.270001999999998} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R933"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.9312899999999997} height={1.0400039999999962} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={4700} supplierPartNumbers={{ "jlcpcb": ["C25900"] }}/>
    <resistor name="R934" pcbX={1.5} pcbY={-34} pcbRotation="0deg" layer="top" footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1062", "pin2"]} pcbX="-0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1063", "pin1"]} pcbX="0.432816mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.565658mm" height="0.540004mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.270001999999998} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="R934"/>
    <courtyardrect pcbX={0} pcbY={0} width={1.9312900000000004} height={1.0400039999999962} layer="top" pcbRotation="0deg"/>
          </footprint>} resistance={4700} supplierPartNumbers={{ "jlcpcb": ["C25900"] }}/>
    <chip name="U110" pcbX={19} pcbY={0} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin5": ["IN", "pin5", "5", "imported_pcb_port_1064"], "pin4": ["EN", "pin4", "4", "imported_pcb_port_1065"], "pin3": ["OC_N", "pin3", "3", "imported_pcb_port_1066"], "pin2": ["GND", "pin2", "2", "imported_pcb_port_1067"], "pin1": ["OUT", "pin1", "1", "imported_pcb_port_1068"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1064", "pin5"]} pcbX="1.3mm" pcbY="0.95mm" layer="top" coveredWithSolderMask={false} width="1.1mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1065", "pin4"]} pcbX="1.3mm" pcbY="-0.95mm" layer="top" coveredWithSolderMask={false} width="1.1mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1066", "pin3"]} pcbX="-1.3mm" pcbY="-0.95mm" layer="top" coveredWithSolderMask={false} width="1.1mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1067", "pin2"]} pcbX="-1.3mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.1mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1068", "pin1"]} pcbX="-1.3mm" pcbY="0.95mm" layer="top" coveredWithSolderMask={false} width="1.1mm" height="0.6mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={2.25} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="U110"/>
    <courtyardrect pcbX={0} pcbY={0} width={4.200000000000003} height={3} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"TPS2051BDBVR"} supplierPartNumbers={{ "jlcpcb": ["C24593"] }} pinAttributes={{ "pin5": { "requiresPower": true }, "pin2": { "requiresGround": true } }}/>
    <chip name="U112" pcbX={15} pcbY={-13} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin5": ["VCC", "pin5", "5", "imported_pcb_port_1069"], "pin4": ["Y_INVERTED", "pin4", "4", "imported_pcb_port_1070"], "pin3": ["GND", "pin3", "3", "imported_pcb_port_1071"], "pin2": ["A", "pin2", "2", "imported_pcb_port_1072"], "pin1": ["NC", "pin1", "1", "imported_pcb_port_1073"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1069", "pin5"]} pcbX="1.3mm" pcbY="0.95mm" layer="top" coveredWithSolderMask={false} width="1.1mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1070", "pin4"]} pcbX="1.3mm" pcbY="-0.95mm" layer="top" coveredWithSolderMask={false} width="1.1mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1071", "pin3"]} pcbX="-1.3mm" pcbY="-0.95mm" layer="top" coveredWithSolderMask={false} width="1.1mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1072", "pin2"]} pcbX="-1.3mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1.1mm" height="0.6mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1073", "pin1"]} pcbX="-1.3mm" pcbY="0.95mm" layer="top" coveredWithSolderMask={false} width="1.1mm" height="0.6mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={2.25} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="U112"/>
    <courtyardrect pcbX={0} pcbY={0} width={4.200000000000003} height={3} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"SN74LVC1G14DBVR"} supplierPartNumbers={{ "jlcpcb": ["C7835"] }} pinAttributes={{ "pin5": { "requiresPower": true }, "pin3": { "requiresGround": true }, "pin1": { "doNotConnect": true } }}/>
    <chip name="U113" pcbX={10.4} pcbY={-14.5} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["HUB_DP", "pin1", "1", "imported_pcb_port_1074"], "pin2": ["HUB_DM", "pin2", "2", "imported_pcb_port_1075"], "pin3": ["UNUSED_2DP", "pin3", "3", "imported_pcb_port_1076"], "pin4": ["UNUSED_2DM", "pin4", "4", "imported_pcb_port_1077"], "pin5": ["GND", "pin5", "5", "imported_pcb_port_1078"], "pin6": ["OE_N", "pin6", "6", "imported_pcb_port_1079"], "pin7": ["CTRL_DM", "pin7", "7", "imported_pcb_port_1080"], "pin8": ["CTRL_DP", "pin8", "8", "imported_pcb_port_1081"], "pin9": ["S", "pin9", "9", "imported_pcb_port_1082"], "pin10": ["VCC", "pin10", "10", "imported_pcb_port_1083"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1074", "pin1"]} pcbX="-0.75mm" pcbY="-0.675mm" layer="top" coveredWithSolderMask={false} width="0.25mm" height="0.55mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1075", "pin2"]} pcbX="-0.25mm" pcbY="-0.675mm" layer="top" coveredWithSolderMask={false} width="0.2mm" height="0.55mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1076", "pin3"]} pcbX="0.25mm" pcbY="-0.675mm" layer="top" coveredWithSolderMask={false} width="0.2mm" height="0.55mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1077", "pin4"]} pcbX="0.75mm" pcbY="-0.675mm" layer="top" coveredWithSolderMask={false} width="0.25mm" height="0.55mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1078", "pin5"]} pcbX="0.9mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.6mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1079", "pin6"]} pcbX="0.75mm" pcbY="0.675mm" layer="top" coveredWithSolderMask={false} width="0.25mm" height="0.55mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1080", "pin7"]} pcbX="0.25mm" pcbY="0.675mm" layer="top" coveredWithSolderMask={false} width="0.2mm" height="0.55mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1081", "pin8"]} pcbX="-0.25mm" pcbY="0.675mm" layer="top" coveredWithSolderMask={false} width="0.2mm" height="0.55mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1082", "pin9"]} pcbX="-0.75mm" pcbY="0.675mm" layer="top" coveredWithSolderMask={false} width="0.25mm" height="0.55mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1083", "pin10"]} pcbX="-0.9mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.6mm" height="0.3mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.950000000000001} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="U113"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.900000000000002} height={2.400000000000002} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"TS3USB221ERSER"} supplierPartNumbers={{ "jlcpcb": ["C129313"] }} pinAttributes={{ "pin3": { "doNotConnect": true }, "pin4": { "doNotConnect": true }, "pin5": { "requiresGround": true }, "pin10": { "requiresPower": true } }}/>
    <chip name="U61" pcbX={-4} pcbY={-5} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["CE_N", "pin1", "1", "imported_pcb_port_1084"], "pin2": ["SO_IO1", "pin2", "2", "imported_pcb_port_1085"], "pin3": ["WP_IO2", "pin3", "3", "imported_pcb_port_1086"], "pin4": ["GND", "pin4", "4", "imported_pcb_port_1087"], "pin8": ["VCC", "pin8", "8", "imported_pcb_port_1088"], "pin7": ["HOLD_IO3", "pin7", "7", "imported_pcb_port_1089"], "pin6": ["SCK", "pin6", "6", "imported_pcb_port_1090"], "pin5": ["SI_IO0", "pin5", "5", "imported_pcb_port_1091"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1084", "pin1"]} pcbX="3.542284mm" pcbY="-1.905mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.3044952mm" width="2.2044914mm" height="0.6089904mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1085", "pin2"]} pcbX="3.542284mm" pcbY="-0.635mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.3044952mm" width="2.2044914mm" height="0.6089904mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1086", "pin3"]} pcbX="3.542284mm" pcbY="0.635mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.3044952mm" width="2.2044914mm" height="0.6089904mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1087", "pin4"]} pcbX="3.542284mm" pcbY="1.905mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.3044952mm" width="2.2044914mm" height="0.6089904mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1088", "pin8"]} pcbX="-3.542284mm" pcbY="-1.905mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.3044952mm" width="2.2044914mm" height="0.6089904mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1089", "pin7"]} pcbX="-3.542284mm" pcbY="-0.635mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.3044952mm" width="2.2044914mm" height="0.6089904mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1090", "pin6"]} pcbX="-3.542284mm" pcbY="0.635mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.3044952mm" width="2.2044914mm" height="0.6089904mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1091", "pin5"]} pcbX="-3.542284mm" pcbY="1.905mm" layer="top" coveredWithSolderMask={false} cornerRadius="0.3044952mm" width="2.2044914mm" height="0.6089904mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={3.2094951999999997} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="U61"/>
    <courtyardrect pcbX={0} pcbY={0} width={9.7890594} height={4.9189904} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"GD25Q16ESIGR"} supplierPartNumbers={{ "jlcpcb": ["C2922792"] }}/>
    <chip name="U63" pcbX={5} pcbY={32} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["SDO_SA0", "pin1", "1", "imported_pcb_port_1092"], "pin2": ["SDx", "pin2", "2", "imported_pcb_port_1093"], "pin3": ["SCx", "pin3", "3", "imported_pcb_port_1094"], "pin4": ["INT1", "pin4", "4", "imported_pcb_port_1095"], "pin5": ["VDDIO", "pin5", "5", "imported_pcb_port_1096"], "pin6": ["GND6", "pin6", "6", "imported_pcb_port_1097"], "pin7": ["GND7", "pin7", "7", "imported_pcb_port_1098"], "pin8": ["VDD", "pin8", "8", "imported_pcb_port_1099"], "pin9": ["INT2", "pin9", "9", "imported_pcb_port_1100"], "pin10": ["OCS_Aux", "pin10", "10", "imported_pcb_port_1101"], "pin11": ["SDO_Aux", "pin11", "11", "imported_pcb_port_1102"], "pin12": ["CS", "pin12", "12", "imported_pcb_port_1103"], "pin13": ["SCL", "pin13", "13", "imported_pcb_port_1104"], "pin14": ["SDA", "pin14", "14", "imported_pcb_port_1105"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1092", "pin1"]} pcbX="-1.1625mm" pcbY="0.75mm" layer="top" coveredWithSolderMask={false} width="0.575mm" height="0.35mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1093", "pin2"]} pcbX="-1.1625mm" pcbY="0.25mm" layer="top" coveredWithSolderMask={false} width="0.575mm" height="0.35mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1094", "pin3"]} pcbX="-1.1625mm" pcbY="-0.25mm" layer="top" coveredWithSolderMask={false} width="0.575mm" height="0.35mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1095", "pin4"]} pcbX="-1.1625mm" pcbY="-0.75mm" layer="top" coveredWithSolderMask={false} width="0.575mm" height="0.35mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1096", "pin5"]} pcbX="-0.5mm" pcbY="-0.9125mm" layer="top" coveredWithSolderMask={false} width="0.35mm" height="0.575mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1097", "pin6"]} pcbX="0mm" pcbY="-0.9125mm" layer="top" coveredWithSolderMask={false} width="0.35mm" height="0.575mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1098", "pin7"]} pcbX="0.5mm" pcbY="-0.9125mm" layer="top" coveredWithSolderMask={false} width="0.35mm" height="0.575mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1099", "pin8"]} pcbX="1.1625mm" pcbY="-0.75mm" layer="top" coveredWithSolderMask={false} width="0.575mm" height="0.35mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1100", "pin9"]} pcbX="1.1625mm" pcbY="-0.25mm" layer="top" coveredWithSolderMask={false} width="0.575mm" height="0.35mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1101", "pin10"]} pcbX="1.1625mm" pcbY="0.25mm" layer="top" coveredWithSolderMask={false} width="0.575mm" height="0.35mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1102", "pin11"]} pcbX="1.1625mm" pcbY="0.75mm" layer="top" coveredWithSolderMask={false} width="0.575mm" height="0.35mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1103", "pin12"]} pcbX="0.5mm" pcbY="0.9125mm" layer="top" coveredWithSolderMask={false} width="0.35mm" height="0.575mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1104", "pin13"]} pcbX="0mm" pcbY="0.9125mm" layer="top" coveredWithSolderMask={false} width="0.35mm" height="0.575mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1105", "pin14"]} pcbX="-0.5mm" pcbY="0.9125mm" layer="top" coveredWithSolderMask={false} width="0.35mm" height="0.575mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={2.200000000000003} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="U63"/>
    <courtyardrect pcbX={0} pcbY={0} width={3.3999999999999995} height={2.9000000000000057} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"LSM6DSOXTR"} supplierPartNumbers={{ "jlcpcb": ["C481766"] }} pinAttributes={{ "pin5": { "requiresPower": true }, "pin6": { "requiresGround": true }, "pin7": { "requiresGround": true }, "pin8": { "requiresPower": true }, "pin9": { "doNotConnect": true }, "pin10": { "doNotConnect": true }, "pin11": { "doNotConnect": true } }}/>
    <chip name="U64" pcbX={15} pcbY={8} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["REG", "pin1", "1", "imported_pcb_port_1106"], "pin2": ["SCL", "pin2", "2", "imported_pcb_port_1107"], "pin3": ["SDA", "pin3", "3", "imported_pcb_port_1108"], "pin4": ["IN_TRIG", "pin4", "4", "imported_pcb_port_1109"], "pin5": ["EN", "pin5", "5", "imported_pcb_port_1110"], "pin6": ["VDD6", "pin6", "6", "imported_pcb_port_1111"], "pin7": ["OUT_P", "pin7", "7", "imported_pcb_port_1112"], "pin8": ["GND", "pin8", "8", "imported_pcb_port_1113"], "pin9": ["OUT_N", "pin9", "9", "imported_pcb_port_1114"], "pin10": ["VDD10", "pin10", "10", "imported_pcb_port_1115"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1106", "pin1"]} pcbX="-1mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1107", "pin2"]} pcbX="-0.5mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1108", "pin3"]} pcbX="0mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1109", "pin4"]} pcbX="0.5mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1110", "pin5"]} pcbX="1mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1111", "pin6"]} pcbX="1mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1112", "pin7"]} pcbX="0.5mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1113", "pin8"]} pcbX="0mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1114", "pin9"]} pcbX="-0.5mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1115", "pin10"]} pcbX="-1mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={3.924999999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="U64"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.799999999999999} height={6.349999999999999} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"DRV2605LDGSR"} supplierPartNumbers={{ "jlcpcb": ["C527464"] }} pinAttributes={{ "pin6": { "requiresPower": true }, "pin8": { "requiresGround": true }, "pin10": { "requiresPower": true } }}/>
    <chip name="U65" pcbX={25} pcbY={8} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["REG", "pin1", "1", "imported_pcb_port_1116"], "pin2": ["SCL", "pin2", "2", "imported_pcb_port_1117"], "pin3": ["SDA", "pin3", "3", "imported_pcb_port_1118"], "pin4": ["IN_TRIG", "pin4", "4", "imported_pcb_port_1119"], "pin5": ["EN", "pin5", "5", "imported_pcb_port_1120"], "pin6": ["VDD6", "pin6", "6", "imported_pcb_port_1121"], "pin7": ["OUT_P", "pin7", "7", "imported_pcb_port_1122"], "pin8": ["GND", "pin8", "8", "imported_pcb_port_1123"], "pin9": ["OUT_N", "pin9", "9", "imported_pcb_port_1124"], "pin10": ["VDD10", "pin10", "10", "imported_pcb_port_1125"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1116", "pin1"]} pcbX="-1mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1117", "pin2"]} pcbX="-0.5mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1118", "pin3"]} pcbX="0mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1119", "pin4"]} pcbX="0.5mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1120", "pin5"]} pcbX="1mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1121", "pin6"]} pcbX="1mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1122", "pin7"]} pcbX="0.5mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1123", "pin8"]} pcbX="0mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1124", "pin9"]} pcbX="-0.5mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1125", "pin10"]} pcbX="-1mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.45mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={3.924999999999999} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="U65"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.799999999999997} height={6.349999999999999} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"DRV2605LDGSR"} supplierPartNumbers={{ "jlcpcb": ["C527464"] }} pinAttributes={{ "pin6": { "requiresPower": true }, "pin8": { "requiresGround": true }, "pin10": { "requiresPower": true } }}/>
    <chip name="U66" pcbX={35} pcbY={5} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["OUT", "pin1", "1", "imported_pcb_port_1126"], "pin2": ["NC2", "pin2", "2", "imported_pcb_port_1127"], "pin3": ["GND", "pin3", "3", "imported_pcb_port_1128"], "pin4": ["EN", "pin4", "4", "imported_pcb_port_1129"], "pin5": ["NC5", "pin5", "5", "imported_pcb_port_1130"], "pin6": ["IN", "pin6", "6", "imported_pcb_port_1131"], "pin7": ["EP_GND", "pin7", "7", "imported_pcb_port_1132"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1126", "pin1"]} pcbX="-0.975mm" pcbY="0.65mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1127", "pin2"]} pcbX="-0.975mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1128", "pin3"]} pcbX="-0.975mm" pcbY="-0.65mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1129", "pin4"]} pcbX="0.975mm" pcbY="-0.65mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1130", "pin5"]} pcbX="0.975mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1131", "pin6"]} pcbX="0.975mm" pcbY="0.65mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1132", "pin7"]} pcbX="0mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="1mm" height="1.6mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.8000000000000007} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="U66"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.9000000000000057} height={2.1000000000000014} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"TLV75533PDRVR"} supplierPartNumbers={{ "jlcpcb": ["C2861750"] }} pinAttributes={{ "pin2": { "doNotConnect": true }, "pin3": { "requiresGround": true }, "pin5": { "doNotConnect": true }, "pin6": { "requiresPower": true }, "pin7": { "requiresGround": true } }}/>
    <chip name="U67" pcbX={15} pcbY={21} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["VCCA", "pin1", "1", "imported_pcb_port_1133"], "pin2": ["SCLA", "pin2", "2", "imported_pcb_port_1134"], "pin3": ["SDAA", "pin3", "3", "imported_pcb_port_1135"], "pin4": ["GND", "pin4", "4", "imported_pcb_port_1136"], "pin8": ["VCCB", "pin8", "8", "imported_pcb_port_1137"], "pin7": ["SCLB", "pin7", "7", "imported_pcb_port_1138"], "pin6": ["SDAB", "pin6", "6", "imported_pcb_port_1139"], "pin5": ["EN", "pin5", "5", "imported_pcb_port_1140"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1133", "pin1"]} pcbX="-0.975mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1134", "pin2"]} pcbX="-0.325mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1135", "pin3"]} pcbX="0.325mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1136", "pin4"]} pcbX="0.975mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1137", "pin8"]} pcbX="-0.975mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1138", "pin7"]} pcbX="-0.325mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1139", "pin6"]} pcbX="0.325mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1140", "pin5"]} pcbX="0.975mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={3.8999999999999986} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="U67"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.8999999999999986} height={6.299999999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"TCA9800DGKR"} supplierPartNumbers={{ "jlcpcb": ["C2677364"] }} pinAttributes={{ "pin1": { "requiresPower": true }, "pin4": { "requiresGround": true }, "pin8": { "requiresPower": true } }}/>
    <chip name="U68" pcbX={27} pcbY={21} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["VCCA", "pin1", "1", "imported_pcb_port_1141"], "pin2": ["SCLA", "pin2", "2", "imported_pcb_port_1142"], "pin3": ["SDAA", "pin3", "3", "imported_pcb_port_1143"], "pin4": ["GND", "pin4", "4", "imported_pcb_port_1144"], "pin8": ["VCCB", "pin8", "8", "imported_pcb_port_1145"], "pin7": ["SCLB", "pin7", "7", "imported_pcb_port_1146"], "pin6": ["SDAB", "pin6", "6", "imported_pcb_port_1147"], "pin5": ["EN", "pin5", "5", "imported_pcb_port_1148"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1141", "pin1"]} pcbX="-0.975mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1142", "pin2"]} pcbX="-0.325mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1143", "pin3"]} pcbX="0.325mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1144", "pin4"]} pcbX="0.975mm" pcbY="-2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1145", "pin8"]} pcbX="-0.975mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1146", "pin7"]} pcbX="-0.325mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1147", "pin6"]} pcbX="0.325mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1148", "pin5"]} pcbX="0.975mm" pcbY="2.2mm" layer="top" coveredWithSolderMask={false} width="0.45mm" height="1.4mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={3.8999999999999986} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="U68"/>
    <courtyardrect pcbX={0} pcbY={0} width={2.9000000000000057} height={6.299999999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"TCA9800DGKR"} supplierPartNumbers={{ "jlcpcb": ["C2677364"] }} pinAttributes={{ "pin1": { "requiresPower": true }, "pin4": { "requiresGround": true }, "pin8": { "requiresPower": true } }}/>
    <chip name="U69" pcbX={35} pcbY={12} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["VCCA", "pin1", "1", "imported_pcb_port_1149"], "pin2": ["GND", "pin2", "2", "imported_pcb_port_1150"], "pin3": ["A", "pin3", "3", "imported_pcb_port_1151"], "pin4": ["B", "pin4", "4", "imported_pcb_port_1152"], "pin5": ["DIR", "pin5", "5", "imported_pcb_port_1153"], "pin6": ["VCCB", "pin6", "6", "imported_pcb_port_1154"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1149", "pin1"]} pcbX="-1.1mm" pcbY="0.65mm" layer="top" coveredWithSolderMask={false} width="0.9mm" height="0.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1150", "pin2"]} pcbX="-1.1mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.9mm" height="0.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1151", "pin3"]} pcbX="-1.1mm" pcbY="-0.65mm" layer="top" coveredWithSolderMask={false} width="0.9mm" height="0.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1152", "pin4"]} pcbX="1.1mm" pcbY="-0.65mm" layer="top" coveredWithSolderMask={false} width="0.9mm" height="0.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1153", "pin5"]} pcbX="1.1mm" pcbY="0mm" layer="top" coveredWithSolderMask={false} width="0.9mm" height="0.4mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1154", "pin6"]} pcbX="1.1mm" pcbY="0.65mm" layer="top" coveredWithSolderMask={false} width="0.9mm" height="0.4mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={1.8499999999999996} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="U69"/>
    <courtyardrect pcbX={0} pcbY={0} width={3.6000000000000085} height={2.1999999999999993} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"SN74LVC1T45DCKR"} supplierPartNumbers={{ "jlcpcb": ["C9382"] }} pinAttributes={{ "pin1": { "requiresPower": true }, "pin2": { "requiresGround": true }, "pin6": { "requiresPower": true } }}/>
    <chip name="U97" pcbX={-12} pcbY={-35} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["pin1", "1", "imported_pcb_port_1155"], "pin2": ["PC13", "pin2", "2", "imported_pcb_port_1156"], "pin3": ["PC14_OSC32_IN", "pin3", "3", "imported_pcb_port_1157"], "pin4": ["PC15_OSC32_OUT", "pin4", "4", "imported_pcb_port_1158"], "pin5": ["PH0_OSC_IN", "pin5", "5", "imported_pcb_port_1159"], "pin6": ["PH1_OSC_OUT", "pin6", "6", "imported_pcb_port_1160"], "pin7": ["NRST", "pin7", "7", "imported_pcb_port_1161"], "pin8": ["VSSA", "pin8", "8", "imported_pcb_port_1162"], "pin9": ["VDDA", "pin9", "9", "imported_pcb_port_1163"], "pin10": ["PA0", "pin10", "10", "imported_pcb_port_1164"], "pin11": ["PA1", "pin11", "11", "imported_pcb_port_1165"], "pin12": ["PA2", "pin12", "12", "imported_pcb_port_1166"], "pin13": ["PA3", "pin13", "13", "imported_pcb_port_1167"], "pin14": ["PA4", "pin14", "14", "imported_pcb_port_1168"], "pin15": ["PA5", "pin15", "15", "imported_pcb_port_1169"], "pin16": ["PA6", "pin16", "16", "imported_pcb_port_1170"], "pin17": ["PA7", "pin17", "17", "imported_pcb_port_1171"], "pin18": ["PB0", "pin18", "18", "imported_pcb_port_1172"], "pin19": ["PB1", "pin19", "19", "imported_pcb_port_1173"], "pin20": ["PB2", "pin20", "20", "imported_pcb_port_1174"], "pin21": ["PB10", "pin21", "21", "imported_pcb_port_1175"], "pin22": ["PB11", "pin22", "22", "imported_pcb_port_1176"], "pin23": ["pin23", "23", "imported_pcb_port_1177"], "pin24": ["pin24", "24", "imported_pcb_port_1178"], "pin25": ["PB12", "pin25", "25", "imported_pcb_port_1179"], "pin26": ["PB13", "pin26", "26", "imported_pcb_port_1180"], "pin27": ["PB14", "pin27", "27", "imported_pcb_port_1181"], "pin28": ["PB15", "pin28", "28", "imported_pcb_port_1182"], "pin29": ["PA8", "pin29", "29", "imported_pcb_port_1183"], "pin30": ["PA9", "pin30", "30", "imported_pcb_port_1184"], "pin31": ["PA10", "pin31", "31", "imported_pcb_port_1185"], "pin32": ["PA11", "pin32", "32", "imported_pcb_port_1186"], "pin33": ["PA12", "pin33", "33", "imported_pcb_port_1187"], "pin34": ["PA13", "pin34", "34", "imported_pcb_port_1188"], "pin35": ["pin35", "35", "imported_pcb_port_1189"], "pin36": ["VDD_USB", "pin36", "36", "imported_pcb_port_1190"], "pin37": ["PA14", "pin37", "37", "imported_pcb_port_1191"], "pin38": ["PA15", "pin38", "38", "imported_pcb_port_1192"], "pin39": ["PB3", "pin39", "39", "imported_pcb_port_1193"], "pin40": ["PB4", "pin40", "40", "imported_pcb_port_1194"], "pin41": ["PB5", "pin41", "41", "imported_pcb_port_1195"], "pin42": ["PB6", "pin42", "42", "imported_pcb_port_1196"], "pin43": ["PB7", "pin43", "43", "imported_pcb_port_1197"], "pin44": ["BOOT0", "pin44", "44", "imported_pcb_port_1198"], "pin45": ["PB8", "pin45", "45", "imported_pcb_port_1199"], "pin46": ["PB9", "pin46", "46", "imported_pcb_port_1200"], "pin47": ["pin47", "47", "imported_pcb_port_1201"], "pin48": ["pin48", "48", "imported_pcb_port_1202"] }} internallyConnectedPins={[[1, 24, 48], [23, 35, 47]]} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1155", "pin1"]} pcbX="-2.75mm" pcbY="-4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1156", "pin2"]} pcbX="-2.25mm" pcbY="-4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1157", "pin3"]} pcbX="-1.75mm" pcbY="-4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1158", "pin4"]} pcbX="-1.25mm" pcbY="-4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1159", "pin5"]} pcbX="-0.75mm" pcbY="-4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1160", "pin6"]} pcbX="-0.25mm" pcbY="-4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1161", "pin7"]} pcbX="0.25mm" pcbY="-4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1162", "pin8"]} pcbX="0.75mm" pcbY="-4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1163", "pin9"]} pcbX="1.25mm" pcbY="-4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1164", "pin10"]} pcbX="1.75mm" pcbY="-4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1165", "pin11"]} pcbX="2.25mm" pcbY="-4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1166", "pin12"]} pcbX="2.75mm" pcbY="-4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1167", "pin13"]} pcbX="4.25mm" pcbY="-2.75mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1168", "pin14"]} pcbX="4.25mm" pcbY="-2.25mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1169", "pin15"]} pcbX="4.25mm" pcbY="-1.75mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1170", "pin16"]} pcbX="4.25mm" pcbY="-1.25mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1171", "pin17"]} pcbX="4.25mm" pcbY="-0.75mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1172", "pin18"]} pcbX="4.25mm" pcbY="-0.25mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1173", "pin19"]} pcbX="4.25mm" pcbY="0.25mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1174", "pin20"]} pcbX="4.25mm" pcbY="0.75mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1175", "pin21"]} pcbX="4.25mm" pcbY="1.25mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1176", "pin22"]} pcbX="4.25mm" pcbY="1.75mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1177", "pin23"]} pcbX="4.25mm" pcbY="2.25mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1178", "pin24"]} pcbX="4.25mm" pcbY="2.75mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1179", "pin25"]} pcbX="2.75mm" pcbY="4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1180", "pin26"]} pcbX="2.25mm" pcbY="4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1181", "pin27"]} pcbX="1.75mm" pcbY="4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1182", "pin28"]} pcbX="1.25mm" pcbY="4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1183", "pin29"]} pcbX="0.75mm" pcbY="4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1184", "pin30"]} pcbX="0.25mm" pcbY="4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1185", "pin31"]} pcbX="-0.25mm" pcbY="4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1186", "pin32"]} pcbX="-0.75mm" pcbY="4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1187", "pin33"]} pcbX="-1.25mm" pcbY="4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1188", "pin34"]} pcbX="-1.75mm" pcbY="4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1189", "pin35"]} pcbX="-2.25mm" pcbY="4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1190", "pin36"]} pcbX="-2.75mm" pcbY="4.25mm" layer="top" coveredWithSolderMask={false} width="0.3mm" height="1.2mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1191", "pin37"]} pcbX="-4.25mm" pcbY="2.75mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1192", "pin38"]} pcbX="-4.25mm" pcbY="2.25mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1193", "pin39"]} pcbX="-4.25mm" pcbY="1.75mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1194", "pin40"]} pcbX="-4.25mm" pcbY="1.25mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1195", "pin41"]} pcbX="-4.25mm" pcbY="0.75mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1196", "pin42"]} pcbX="-4.25mm" pcbY="0.25mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1197", "pin43"]} pcbX="-4.25mm" pcbY="-0.25mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1198", "pin44"]} pcbX="-4.25mm" pcbY="-0.75mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1199", "pin45"]} pcbX="-4.25mm" pcbY="-1.25mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1200", "pin46"]} pcbX="-4.25mm" pcbY="-1.75mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1201", "pin47"]} pcbX="-4.25mm" pcbY="-2.25mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1202", "pin48"]} pcbX="-4.25mm" pcbY="-2.75mm" layer="top" coveredWithSolderMask={false} width="1.2mm" height="0.3mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={5.850000000000001} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="U97"/>
    <courtyardrect pcbX={0} pcbY={0} width={10.200000000000001} height={10.200000000000003} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"STM32L072CBT6"} supplierPartNumbers={{ "jlcpcb": ["C465977"] }} pinAttributes={{ "pin1": { "requiresPower": true }, "pin2": { "doNotConnect": true }, "pin3": { "doNotConnect": true }, "pin4": { "doNotConnect": true }, "pin5": { "doNotConnect": true }, "pin6": { "doNotConnect": true }, "pin8": { "requiresGround": true }, "pin9": { "requiresPower": true }, "pin18": { "doNotConnect": true }, "pin19": { "doNotConnect": true }, "pin23": { "requiresGround": true }, "pin24": { "requiresPower": true }, "pin35": { "requiresGround": true }, "pin36": { "requiresPower": true }, "pin38": { "doNotConnect": true }, "pin39": { "doNotConnect": true }, "pin40": { "doNotConnect": true }, "pin41": { "doNotConnect": true }, "pin45": { "doNotConnect": true }, "pin46": { "doNotConnect": true }, "pin47": { "requiresGround": true }, "pin48": { "requiresPower": true } }}/>
    <chip name="Y60" pcbX={0.30000000000000004} pcbY={-26.2} pcbRotation="0deg" layer="top" noSchematicRepresentation pinLabels={{ "pin1": ["XTAL1", "pin1", "1", "imported_pcb_port_1203"], "pin2": ["GND2", "pin2", "2", "imported_pcb_port_1204"], "pin3": ["XTAL2", "pin3", "3", "imported_pcb_port_1205"], "pin4": ["GND4", "pin4", "4", "imported_pcb_port_1206"] }} footprint={<footprint>
            <smtpad portHints={["imported_pcb_port_1203", "pin1"]} pcbX="1.15mm" pcbY="0.875mm" layer="top" coveredWithSolderMask={false} width="1.3mm" height="1.05mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1204", "pin2"]} pcbX="-1.15mm" pcbY="0.875mm" layer="top" coveredWithSolderMask={false} width="1.3mm" height="1.05mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1205", "pin3"]} pcbX="-1.15mm" pcbY="-0.875mm" layer="top" coveredWithSolderMask={false} width="1.3mm" height="1.05mm" shape="rect"/>
    <smtpad portHints={["imported_pcb_port_1206", "pin4"]} pcbX="1.15mm" pcbY="-0.875mm" layer="top" coveredWithSolderMask={false} width="1.3mm" height="1.05mm" shape="rect"/>
    <silkscreentext pcbX={0} pcbY={2.3999999999999986} anchorAlignment="center" fontSize={0.65} pcbRotation="360deg" layer="top" text="Y60"/>
    <courtyardrect pcbX={0} pcbY={0} width={4.1} height={3.299999999999997} layer="top" pcbRotation="0deg"/>
          </footprint>} manufacturerPartNumber={"ABM8-272-T3"} supplierPartNumbers={{ "jlcpcb": ["C20625731"] }}/>
    <net name={"HDMI_PORT_D2_P"} connectsTo={[".J80 > .imported_pcb_port_1"]}/>
    <net name={"GND"} connectsTo={[".J80 > .imported_pcb_port_2", ".J80 > .imported_pcb_port_5", ".J80 > .imported_pcb_port_8", ".J80 > .imported_pcb_port_11", ".J80 > .imported_pcb_port_17", ".J80 > .imported_pcb_port_20", ".J80 > .imported_pcb_port_21", ".J80 > .imported_pcb_port_22", ".J80 > .imported_pcb_port_23", ".J90 > .imported_pcb_port_36", ".J90 > .imported_pcb_port_37", ".J30 > .imported_pcb_port_40", ".J30 > .imported_pcb_port_42", ".J30 > .imported_pcb_port_48", ".J30 > .imported_pcb_port_54", ".J30 > .imported_pcb_port_60", ".J30 > .imported_pcb_port_66", ".J30 > .imported_pcb_port_72", ".J30 > .imported_pcb_port_78", ".J30 > .imported_pcb_port_84", ".J30 > .imported_pcb_port_90", ".J30 > .imported_pcb_port_96", ".J30 > .imported_pcb_port_102", ".J30 > .imported_pcb_port_104", ".J30 > .imported_pcb_port_106", ".J140 > .imported_pcb_port_112", ".J140 > .imported_pcb_port_116", ".J140 > .imported_pcb_port_117", ".J140 > .imported_pcb_port_118", ".J140 > .imported_pcb_port_119", ".SW600 > .imported_pcb_port_129", ".SW600 > .imported_pcb_port_131", ".SW601 > .imported_pcb_port_133", ".SW601 > .imported_pcb_port_135", ".SW602 > .imported_pcb_port_137", ".SW602 > .imported_pcb_port_139", ".SW603 > .imported_pcb_port_141", ".SW603 > .imported_pcb_port_143", ".SW604 > .imported_pcb_port_145", ".SW604 > .imported_pcb_port_147", ".SW605 > .imported_pcb_port_149", ".SW605 > .imported_pcb_port_151", ".SW606 > .imported_pcb_port_153", ".SW606 > .imported_pcb_port_155", ".SW607 > .imported_pcb_port_157", ".SW607 > .imported_pcb_port_159", ".SW608 > .imported_pcb_port_161", ".SW608 > .imported_pcb_port_163", ".SW609 > .imported_pcb_port_165", ".SW609 > .imported_pcb_port_167", ".SW610 > .imported_pcb_port_169", ".SW610 > .imported_pcb_port_171", ".SW611 > .imported_pcb_port_173", ".SW611 > .imported_pcb_port_175", ".SW614 > .imported_pcb_port_177", ".SW614 > .imported_pcb_port_179", ".SW615 > .imported_pcb_port_181", ".SW615 > .imported_pcb_port_183", ".SW616 > .imported_pcb_port_185", ".SW616 > .imported_pcb_port_187", ".SW617 > .imported_pcb_port_189", ".SW617 > .imported_pcb_port_191", ".SW618 > .imported_pcb_port_193", ".SW619 > .imported_pcb_port_195", ".SW97 > .imported_pcb_port_197", ".U60 > .imported_pcb_port_216", ".U60 > .imported_pcb_port_254", ".C600 > .imported_pcb_port_256", ".C601 > .imported_pcb_port_258", ".C602 > .imported_pcb_port_260", ".C603 > .imported_pcb_port_262", ".C604 > .imported_pcb_port_264", ".C605 > .imported_pcb_port_266", ".C606 > .imported_pcb_port_268", ".C607 > .imported_pcb_port_270", ".C608 > .imported_pcb_port_272", ".C609 > .imported_pcb_port_274", ".C610 > .imported_pcb_port_276", ".C611 > .imported_pcb_port_278", ".U62 > .imported_pcb_port_280", ".C615 > .imported_pcb_port_301", ".C616 > .imported_pcb_port_303", ".SW60 > .imported_pcb_port_306", ".SW60 > .imported_pcb_port_307", ".SW61 > .imported_pcb_port_310", ".SW61 > .imported_pcb_port_311", ".U70 > .imported_pcb_port_312", ".U70 > .imported_pcb_port_317", ".U70 > .imported_pcb_port_324", ".U70 > .imported_pcb_port_331", ".U70 > .imported_pcb_port_336", ".U70 > .imported_pcb_port_339", ".U71 > .imported_pcb_port_344", ".U71 > .imported_pcb_port_347", ".U71 > .imported_pcb_port_355", ".U71 > .imported_pcb_port_358", ".U71 > .imported_pcb_port_361", ".U71 > .imported_pcb_port_364", ".C700 > .imported_pcb_port_366", ".C701 > .imported_pcb_port_368", ".C702 > .imported_pcb_port_370", ".C703 > .imported_pcb_port_372", ".C704 > .imported_pcb_port_374", ".C705 > .imported_pcb_port_376", ".C741 > .imported_pcb_port_379", ".C743 > .imported_pcb_port_383", ".C744 > .imported_pcb_port_386", ".C745 > .imported_pcb_port_388", ".C746 > .imported_pcb_port_390", ".C747 > .imported_pcb_port_392", ".R740 > .imported_pcb_port_394", ".C706 > .imported_pcb_port_396", ".C707 > .imported_pcb_port_398", ".C708 > .imported_pcb_port_400", ".C709 > .imported_pcb_port_402", ".R704 > .imported_pcb_port_412", ".C710 > .imported_pcb_port_416", ".C711 > .imported_pcb_port_418", ".R720 > .imported_pcb_port_420", ".R721 > .imported_pcb_port_422", ".R722 > .imported_pcb_port_424", ".R723 > .imported_pcb_port_426", ".R724 > .imported_pcb_port_432", ".R725 > .imported_pcb_port_434", ".C731 > .imported_pcb_port_440", ".U72 > .imported_pcb_port_441", ".U72 > .imported_pcb_port_444", ".U72 > .imported_pcb_port_450", ".U72 > .imported_pcb_port_454", ".U73 > .imported_pcb_port_456", ".R756 > .imported_pcb_port_477", ".C751 > .imported_pcb_port_481", ".C752 > .imported_pcb_port_483", ".C753 > .imported_pcb_port_485", ".C754 > .imported_pcb_port_487", ".C755 > .imported_pcb_port_489", ".C756 > .imported_pcb_port_491", ".R758 > .imported_pcb_port_495", ".U10 > .imported_pcb_port_516", ".U10 > .imported_pcb_port_562", ".C100 > .imported_pcb_port_564", ".C101 > .imported_pcb_port_566", ".C102 > .imported_pcb_port_568", ".C103 > .imported_pcb_port_570", ".C104 > .imported_pcb_port_572", ".C105 > .imported_pcb_port_574", ".C106 > .imported_pcb_port_576", ".C107 > .imported_pcb_port_578", ".C108 > .imported_pcb_port_580", ".C109 > .imported_pcb_port_582", ".R100 > .imported_pcb_port_584", ".R110 > .imported_pcb_port_588", ".R111 > .imported_pcb_port_590", ".R112 > .imported_pcb_port_592", ".R113 > .imported_pcb_port_594", ".R114 > .imported_pcb_port_596", ".R115 > .imported_pcb_port_598", ".R116 > .imported_pcb_port_600", ".R117 > .imported_pcb_port_602", ".R118 > .imported_pcb_port_604", ".R119 > .imported_pcb_port_606", ".R120 > .imported_pcb_port_608", ".R121 > .imported_pcb_port_610", ".R122 > .imported_pcb_port_612", ".Y10 > .imported_pcb_port_618", ".Y10 > .imported_pcb_port_620", ".C110 > .imported_pcb_port_622", ".C111 > .imported_pcb_port_624", ".U50 > .imported_pcb_port_629", ".C500 > .imported_pcb_port_636", ".R501 > .imported_pcb_port_640", ".U15 > .imported_pcb_port_641", ".U15 > .imported_pcb_port_644", ".U15 > .imported_pcb_port_645", ".U15 > .imported_pcb_port_649", ".C150 > .imported_pcb_port_653", ".C151 > .imported_pcb_port_655", ".C152 > .imported_pcb_port_657", ".R150 > .imported_pcb_port_659", ".U20 > .imported_pcb_port_662", ".U20 > .imported_pcb_port_666", ".U21 > .imported_pcb_port_678", ".U21 > .imported_pcb_port_682", ".U21 > .imported_pcb_port_685", ".C200 > .imported_pcb_port_695", ".C201 > .imported_pcb_port_697", ".C202 > .imported_pcb_port_699", ".C203 > .imported_pcb_port_701", ".R200 > .imported_pcb_port_703", ".C210 > .imported_pcb_port_707", ".R201 > .imported_pcb_port_709", ".C211 > .imported_pcb_port_713", ".R202 > .imported_pcb_port_715", ".C212 > .imported_pcb_port_719", ".R203 > .imported_pcb_port_721", ".C213 > .imported_pcb_port_725", ".R204 > .imported_pcb_port_727", ".C214 > .imported_pcb_port_731", ".R205 > .imported_pcb_port_733", ".C215 > .imported_pcb_port_737", ".R206 > .imported_pcb_port_739", ".C216 > .imported_pcb_port_743", ".J1 > .imported_pcb_port_744", ".J1 > .imported_pcb_port_745", ".J1 > .imported_pcb_port_750", ".J1 > .imported_pcb_port_751", ".J1 > .imported_pcb_port_756", ".J1 > .imported_pcb_port_757", ".J1 > .imported_pcb_port_765", ".J1 > .imported_pcb_port_766", ".J1 > .imported_pcb_port_775", ".J1 > .imported_pcb_port_776", ".J1 > .imported_pcb_port_785", ".J1 > .imported_pcb_port_786", ".J1 > .imported_pcb_port_795", ".J1 > .imported_pcb_port_796", ".J1 > .imported_pcb_port_802", ".J1 > .imported_pcb_port_803", ".J1 > .imported_pcb_port_808", ".J1 > .imported_pcb_port_809", ".J1 > .imported_pcb_port_814", ".J1 > .imported_pcb_port_817", ".J1 > .imported_pcb_port_841", ".J2 > .imported_pcb_port_850", ".J2 > .imported_pcb_port_851", ".J2 > .imported_pcb_port_856", ".J2 > .imported_pcb_port_857", ".J2 > .imported_pcb_port_862", ".J2 > .imported_pcb_port_863", ".J2 > .imported_pcb_port_868", ".J2 > .imported_pcb_port_869", ".J2 > .imported_pcb_port_874", ".J2 > .imported_pcb_port_875", ".J2 > .imported_pcb_port_880", ".J2 > .imported_pcb_port_881", ".J2 > .imported_pcb_port_887", ".J2 > .imported_pcb_port_893", ".J2 > .imported_pcb_port_898", ".J2 > .imported_pcb_port_899", ".J2 > .imported_pcb_port_904", ".J2 > .imported_pcb_port_905", ".J2 > .imported_pcb_port_910", ".J2 > .imported_pcb_port_911", ".J2 > .imported_pcb_port_916", ".J2 > .imported_pcb_port_917", ".J2 > .imported_pcb_port_922", ".J2 > .imported_pcb_port_923", ".J2 > .imported_pcb_port_928", ".J2 > .imported_pcb_port_929", ".J2 > .imported_pcb_port_934", ".J2 > .imported_pcb_port_935", ".J2 > .imported_pcb_port_940", ".J2 > .imported_pcb_port_941", ".C1100 > .imported_pcb_port_944", ".C1101 > .imported_pcb_port_946", ".C1103 > .imported_pcb_port_948", ".C1104 > .imported_pcb_port_950", ".C612 > .imported_pcb_port_952", ".C613 > .imported_pcb_port_954", ".C614 > .imported_pcb_port_956", ".C620 > .imported_pcb_port_958", ".C621 > .imported_pcb_port_960", ".C622 > .imported_pcb_port_962", ".C623 > .imported_pcb_port_964", ".C624 > .imported_pcb_port_966", ".C625 > .imported_pcb_port_968", ".C630 > .imported_pcb_port_970", ".C631 > .imported_pcb_port_972", ".C632 > .imported_pcb_port_974", ".C633 > .imported_pcb_port_976", ".C634 > .imported_pcb_port_978", ".C635 > .imported_pcb_port_980", ".C636 > .imported_pcb_port_982", ".C637 > .imported_pcb_port_984", ".C638 > .imported_pcb_port_986", ".C639 > .imported_pcb_port_988", ".C640 > .imported_pcb_port_990", ".C641 > .imported_pcb_port_992", ".C642 > .imported_pcb_port_994", ".C643 > .imported_pcb_port_996", ".C644 > .imported_pcb_port_998", ".C645 > .imported_pcb_port_1000", ".C646 > .imported_pcb_port_1002", ".C647 > .imported_pcb_port_1004", ".C930 > .imported_pcb_port_1006", ".C931 > .imported_pcb_port_1008", ".C932 > .imported_pcb_port_1010", ".C933 > .imported_pcb_port_1012", ".C934 > .imported_pcb_port_1014", ".C935 > .imported_pcb_port_1016", ".C936 > .imported_pcb_port_1018", ".C937 > .imported_pcb_port_1020", ".C938 > .imported_pcb_port_1022", ".C939 > .imported_pcb_port_1024", ".R2521 > .imported_pcb_port_1032", ".R634 > .imported_pcb_port_1050", ".R635 > .imported_pcb_port_1052", ".R930 > .imported_pcb_port_1054", ".U110 > .imported_pcb_port_1067", ".U112 > .imported_pcb_port_1071", ".U113 > .imported_pcb_port_1078", ".U113 > .imported_pcb_port_1082", ".U61 > .imported_pcb_port_1087", ".U63 > .imported_pcb_port_1092", ".U63 > .imported_pcb_port_1093", ".U63 > .imported_pcb_port_1094", ".U63 > .imported_pcb_port_1097", ".U63 > .imported_pcb_port_1098", ".U64 > .imported_pcb_port_1109", ".U64 > .imported_pcb_port_1113", ".U65 > .imported_pcb_port_1119", ".U65 > .imported_pcb_port_1123", ".U66 > .imported_pcb_port_1128", ".U66 > .imported_pcb_port_1132", ".U67 > .imported_pcb_port_1136", ".U68 > .imported_pcb_port_1144", ".U69 > .imported_pcb_port_1150", ".U97 > .imported_pcb_port_1162", ".U97 > .imported_pcb_port_1177", ".U97 > .imported_pcb_port_1189", ".U97 > .imported_pcb_port_1201", ".Y60 > .imported_pcb_port_1204", ".Y60 > .imported_pcb_port_1206"]}/>
    <net name={"HDMI_PORT_D2_N"} connectsTo={[".J80 > .imported_pcb_port_3"]}/>
    <net name={"HDMI_PORT_D1_P"} connectsTo={[".J80 > .imported_pcb_port_4"]}/>
    <net name={"HDMI_PORT_D1_N"} connectsTo={[".J80 > .imported_pcb_port_6"]}/>
    <net name={"HDMI_PORT_D0_P"} connectsTo={[".J80 > .imported_pcb_port_7"]}/>
    <net name={"HDMI_PORT_D0_N"} connectsTo={[".J80 > .imported_pcb_port_9"]}/>
    <net name={"HDMI_PORT_CLK_P"} connectsTo={[".J80 > .imported_pcb_port_10"]}/>
    <net name={"HDMI_PORT_CLK_N"} connectsTo={[".J80 > .imported_pcb_port_12"]}/>
    <net name={"HDMI_PORT_CEC"} connectsTo={[".J80 > .imported_pcb_port_13"]}/>
    <net name={"HDMI_DDC_SCL"} connectsTo={[".J80 > .imported_pcb_port_15", ".J2 > .imported_pcb_port_943"]}/>
    <net name={"HDMI_DDC_SDA"} connectsTo={[".J80 > .imported_pcb_port_16", ".J2 > .imported_pcb_port_942"]}/>
    <net name={"HDMI_PORT_5V"} connectsTo={[".J80 > .imported_pcb_port_18"]}/>
    <net name={"HDMI_HPD"} connectsTo={[".J80 > .imported_pcb_port_19", ".J2 > .imported_pcb_port_896"]}/>
    <net name={"USB_C_SHIELD"} connectsTo={[".J90 > .imported_pcb_port_24", ".J90 > .imported_pcb_port_25", ".J90 > .imported_pcb_port_26", ".J90 > .imported_pcb_port_27"]}/>
    <net name={"PD_CC1"} connectsTo={[".J90 > .imported_pcb_port_29"]}/>
    <net name={"PD_CC2"} connectsTo={[".J90 > .imported_pcb_port_35"]}/>
    <net name={"USB_C_INPUT_VBUS"} connectsTo={[".J90 > .imported_pcb_port_38", ".J90 > .imported_pcb_port_39"]}/>
    <net name={"NVME_3V3"} connectsTo={[".J30 > .imported_pcb_port_41", ".J30 > .imported_pcb_port_43", ".J30 > .imported_pcb_port_51", ".J30 > .imported_pcb_port_53", ".J30 > .imported_pcb_port_55", ".J30 > .imported_pcb_port_57", ".J30 > .imported_pcb_port_101", ".J30 > .imported_pcb_port_103", ".J30 > .imported_pcb_port_105"]}/>
    <net name={"PCIE_HOST_RX_N"} connectsTo={[".J30 > .imported_pcb_port_80", ".J2 > .imported_pcb_port_861"]}/>
    <net name={"PCIE_HOST_RX_P"} connectsTo={[".J30 > .imported_pcb_port_82", ".J2 > .imported_pcb_port_859"]}/>
    <net name={"PCIE_HOST_TX_N"} connectsTo={[".J30 > .imported_pcb_port_86", ".J2 > .imported_pcb_port_867"]}/>
    <net name={"PCIE_HOST_TX_P"} connectsTo={[".J30 > .imported_pcb_port_88", ".J2 > .imported_pcb_port_865"]}/>
    <net name={"NVME_PERST_N"} connectsTo={[".J30 > .imported_pcb_port_89"]}/>
    <net name={"NVME_CLKREQ_N"} connectsTo={[".J30 > .imported_pcb_port_91"]}/>
    <net name={"NVME_REFCLK_N"} connectsTo={[".J30 > .imported_pcb_port_92"]}/>
    <net name={"NVME_REFCLK_P"} connectsTo={[".J30 > .imported_pcb_port_94"]}/>
    <net name={"NVME_PEDET"} connectsTo={[".J30 > .imported_pcb_port_100"]}/>
    <net name={"MICROSD_DAT2"} connectsTo={[".J140 > .imported_pcb_port_107"]}/>
    <net name={"MICROSD_DAT3"} connectsTo={[".J140 > .imported_pcb_port_108"]}/>
    <net name={"MICROSD_CMD"} connectsTo={[".J140 > .imported_pcb_port_109"]}/>
    <net name={"MICROSD_VDD"} connectsTo={[".J140 > .imported_pcb_port_110"]}/>
    <net name={"MICROSD_CLK"} connectsTo={[".J140 > .imported_pcb_port_111"]}/>
    <net name={"MICROSD_DAT0"} connectsTo={[".J140 > .imported_pcb_port_113"]}/>
    <net name={"MICROSD_DAT1"} connectsTo={[".J140 > .imported_pcb_port_114"]}/>
    <net name={"MICROSD_CD_N"} connectsTo={[".J140 > .imported_pcb_port_115"]}/>
    <net name={"SPEAKER_L_P"} connectsTo={[".J70 > .imported_pcb_port_120", ".U71 > .imported_pcb_port_345"]}/>
    <net name={"SPEAKER_L_N"} connectsTo={[".J70 > .imported_pcb_port_121", ".U71 > .imported_pcb_port_348"]}/>
    <net name={"SPEAKER_R_P"} connectsTo={[".J71 > .imported_pcb_port_124", ".U71 > .imported_pcb_port_357"]}/>
    <net name={"SPEAKER_R_N"} connectsTo={[".J71 > .imported_pcb_port_125", ".U71 > .imported_pcb_port_354"]}/>
    <net name={"CTRL_BTN_DPAD_UP_N"} connectsTo={[".SW600 > .imported_pcb_port_128", ".SW600 > .imported_pcb_port_130", ".U60 > .imported_pcb_port_199"]}/>
    <net name={"CTRL_BTN_DPAD_DOWN_N"} connectsTo={[".SW601 > .imported_pcb_port_132", ".SW601 > .imported_pcb_port_134", ".U60 > .imported_pcb_port_200"]}/>
    <net name={"CTRL_BTN_DPAD_LEFT_N"} connectsTo={[".SW602 > .imported_pcb_port_136", ".SW602 > .imported_pcb_port_138", ".U60 > .imported_pcb_port_201"]}/>
    <net name={"CTRL_BTN_DPAD_RIGHT_N"} connectsTo={[".SW603 > .imported_pcb_port_140", ".SW603 > .imported_pcb_port_142", ".U60 > .imported_pcb_port_202"]}/>
    <net name={"CTRL_BTN_A_N"} connectsTo={[".SW604 > .imported_pcb_port_144", ".SW604 > .imported_pcb_port_146", ".U60 > .imported_pcb_port_203"]}/>
    <net name={"CTRL_BTN_B_N"} connectsTo={[".SW605 > .imported_pcb_port_148", ".SW605 > .imported_pcb_port_150", ".U60 > .imported_pcb_port_204"]}/>
    <net name={"CTRL_BTN_X_N"} connectsTo={[".SW606 > .imported_pcb_port_152", ".SW606 > .imported_pcb_port_154", ".U60 > .imported_pcb_port_205"]}/>
    <net name={"CTRL_BTN_Y_N"} connectsTo={[".SW607 > .imported_pcb_port_156", ".SW607 > .imported_pcb_port_158", ".U60 > .imported_pcb_port_206"]}/>
    <net name={"CTRL_BTN_L_N"} connectsTo={[".SW608 > .imported_pcb_port_160", ".SW608 > .imported_pcb_port_162", ".U60 > .imported_pcb_port_208"]}/>
    <net name={"CTRL_BTN_R_N"} connectsTo={[".SW609 > .imported_pcb_port_164", ".SW609 > .imported_pcb_port_166", ".U60 > .imported_pcb_port_209"]}/>
    <net name={"CTRL_BTN_ZL_N"} connectsTo={[".SW610 > .imported_pcb_port_168", ".SW610 > .imported_pcb_port_170", ".U60 > .imported_pcb_port_210"]}/>
    <net name={"CTRL_BTN_ZR_N"} connectsTo={[".SW611 > .imported_pcb_port_172", ".SW611 > .imported_pcb_port_174", ".U60 > .imported_pcb_port_211"]}/>
    <net name={"CTRL_BTN_PLUS_N"} connectsTo={[".SW614 > .imported_pcb_port_176", ".SW614 > .imported_pcb_port_178", ".U60 > .imported_pcb_port_214"]}/>
    <net name={"CTRL_BTN_MINUS_N"} connectsTo={[".SW615 > .imported_pcb_port_180", ".SW615 > .imported_pcb_port_182", ".U60 > .imported_pcb_port_215"]}/>
    <net name={"CTRL_BTN_HOME_N"} connectsTo={[".SW616 > .imported_pcb_port_184", ".SW616 > .imported_pcb_port_186", ".U60 > .imported_pcb_port_224"]}/>
    <net name={"CTRL_BTN_CAPTURE_N"} connectsTo={[".SW617 > .imported_pcb_port_188", ".SW617 > .imported_pcb_port_190", ".U60 > .imported_pcb_port_225"]}/>
    <net name={"CTRL_BTN_VOLUME_UP_N"} connectsTo={[".SW618 > .imported_pcb_port_192", ".U60 > .imported_pcb_port_226"]}/>
    <net name={"CTRL_BTN_VOLUME_DOWN_N"} connectsTo={[".SW619 > .imported_pcb_port_194", ".U60 > .imported_pcb_port_227"]}/>
    <net name={"POWER_BUTTON_N"} connectsTo={[".SW97 > .imported_pcb_port_196", ".C939 > .imported_pcb_port_1025", ".R931 > .imported_pcb_port_1056", ".U97 > .imported_pcb_port_1164"]}/>
    <net name={"CTRL_XIN"} connectsTo={[".U60 > .imported_pcb_port_217", ".C613 > .imported_pcb_port_955", ".Y60 > .imported_pcb_port_1203"]}/>
    <net name={"CTRL_XOUT"} connectsTo={[".U60 > .imported_pcb_port_218", ".R602 > .imported_pcb_port_288"]}/>
    <net name={"CTRL_SWCLK"} connectsTo={[".U60 > .imported_pcb_port_221"]}/>
    <net name={"CTRL_SWDIO"} connectsTo={[".U60 > .imported_pcb_port_222"]}/>
    <net name={"CTRL_RUN"} connectsTo={[".U60 > .imported_pcb_port_223", ".R603 > .imported_pcb_port_291", ".SW60 > .imported_pcb_port_304", ".SW60 > .imported_pcb_port_305", ".U112 > .imported_pcb_port_1072"]}/>
    <net name={"CTRL_3V3"} connectsTo={[".U60 > .imported_pcb_port_240", ".U60 > .imported_pcb_port_241", ".U60 > .imported_pcb_port_245", ".U60 > .imported_pcb_port_198", ".U60 > .imported_pcb_port_207", ".U60 > .imported_pcb_port_219", ".U60 > .imported_pcb_port_230", ".U60 > .imported_pcb_port_239", ".U60 > .imported_pcb_port_246", ".C600 > .imported_pcb_port_255", ".C601 > .imported_pcb_port_257", ".C602 > .imported_pcb_port_259", ".C603 > .imported_pcb_port_261", ".C604 > .imported_pcb_port_263", ".C605 > .imported_pcb_port_265", ".C606 > .imported_pcb_port_267", ".C607 > .imported_pcb_port_269", ".C610 > .imported_pcb_port_275", ".U62 > .imported_pcb_port_283", ".R603 > .imported_pcb_port_290", ".R604 > .imported_pcb_port_292", ".R606 > .imported_pcb_port_296", ".R607 > .imported_pcb_port_298", ".C616 > .imported_pcb_port_302", ".C1103 > .imported_pcb_port_949", ".C1104 > .imported_pcb_port_951", ".C612 > .imported_pcb_port_953", ".C624 > .imported_pcb_port_967", ".C625 > .imported_pcb_port_969", ".C636 > .imported_pcb_port_983", ".C637 > .imported_pcb_port_985", ".C640 > .imported_pcb_port_991", ".C641 > .imported_pcb_port_993", ".C644 > .imported_pcb_port_999", ".R1100 > .imported_pcb_port_1027", ".R1103 > .imported_pcb_port_1029", ".R630 > .imported_pcb_port_1043", ".R631 > .imported_pcb_port_1045", ".R632 > .imported_pcb_port_1047", ".R633 > .imported_pcb_port_1049", ".U112 > .imported_pcb_port_1069", ".U113 > .imported_pcb_port_1083", ".U61 > .imported_pcb_port_1088", ".U63 > .imported_pcb_port_1096", ".U63 > .imported_pcb_port_1099", ".U63 > .imported_pcb_port_1103", ".U67 > .imported_pcb_port_1133", ".U67 > .imported_pcb_port_1140", ".U68 > .imported_pcb_port_1141", ".U68 > .imported_pcb_port_1148", ".U69 > .imported_pcb_port_1149", ".U69 > .imported_pcb_port_1153"]}/>
    <net name={"CTRL_CORE_1V1"} connectsTo={[".U60 > .imported_pcb_port_242", ".U60 > .imported_pcb_port_220", ".U60 > .imported_pcb_port_247", ".C608 > .imported_pcb_port_271", ".C609 > .imported_pcb_port_273", ".C611 > .imported_pcb_port_277"]}/>
    <net name={"CTRL_USB_N"} connectsTo={[".U60 > .imported_pcb_port_243", ".R600 > .imported_pcb_port_284"]}/>
    <net name={"CTRL_USB_P"} connectsTo={[".U60 > .imported_pcb_port_244", ".R601 > .imported_pcb_port_286"]}/>
    <net name={"CTRL_QSPI_SD3"} connectsTo={[".U60 > .imported_pcb_port_248", ".R607 > .imported_pcb_port_299", ".U61 > .imported_pcb_port_1089"]}/>
    <net name={"CTRL_QSPI_SCLK"} connectsTo={[".U60 > .imported_pcb_port_249", ".U61 > .imported_pcb_port_1090"]}/>
    <net name={"CTRL_QSPI_SD0"} connectsTo={[".U60 > .imported_pcb_port_250", ".U61 > .imported_pcb_port_1091"]}/>
    <net name={"CTRL_QSPI_SD2"} connectsTo={[".U60 > .imported_pcb_port_251", ".R606 > .imported_pcb_port_297", ".U61 > .imported_pcb_port_1086"]}/>
    <net name={"CTRL_QSPI_SD1"} connectsTo={[".U60 > .imported_pcb_port_252", ".U61 > .imported_pcb_port_1085"]}/>
    <net name={"CTRL_QSPI_CSN"} connectsTo={[".U60 > .imported_pcb_port_253", ".R604 > .imported_pcb_port_293", ".R605 > .imported_pcb_port_294", ".U61 > .imported_pcb_port_1084"]}/>
    <net name={"CTRL_BTN_LEFT_STICK_CLICK_N"} connectsTo={[".U60 > .imported_pcb_port_212"]}/>
    <net name={"CTRL_BTN_RIGHT_STICK_CLICK_N"} connectsTo={[".U60 > .imported_pcb_port_213"]}/>
    <net name={"CTRL_IMU_SDA"} connectsTo={[".U60 > .imported_pcb_port_228", ".R630 > .imported_pcb_port_1042", ".U63 > .imported_pcb_port_1105", ".U67 > .imported_pcb_port_1135"]}/>
    <net name={"CTRL_IMU_SCL"} connectsTo={[".U60 > .imported_pcb_port_229", ".R631 > .imported_pcb_port_1044", ".U63 > .imported_pcb_port_1104", ".U67 > .imported_pcb_port_1134"]}/>
    <net name={"CTRL_HAPTIC_RIGHT_SDA"} connectsTo={[".U60 > .imported_pcb_port_231", ".R632 > .imported_pcb_port_1046", ".U68 > .imported_pcb_port_1143"]}/>
    <net name={"CTRL_HAPTIC_RIGHT_SCL"} connectsTo={[".U60 > .imported_pcb_port_232", ".R633 > .imported_pcb_port_1048", ".U68 > .imported_pcb_port_1142"]}/>
    <net name={"CTRL_HAPTIC_ENABLE"} connectsTo={[".U60 > .imported_pcb_port_233", ".R634 > .imported_pcb_port_1051", ".U66 > .imported_pcb_port_1129", ".U69 > .imported_pcb_port_1151"]}/>
    <net name={"CTRL_IMU_INTERRUPT"} connectsTo={[".U60 > .imported_pcb_port_234", ".U63 > .imported_pcb_port_1095"]}/>
    <net name={"CTRL_ADC_LEFT_X"} connectsTo={[".U60 > .imported_pcb_port_235", ".C620 > .imported_pcb_port_959", ".R610 > .imported_pcb_port_1034"]}/>
    <net name={"CTRL_ADC_LEFT_Y"} connectsTo={[".U60 > .imported_pcb_port_236", ".C621 > .imported_pcb_port_961", ".R611 > .imported_pcb_port_1036"]}/>
    <net name={"CTRL_ADC_RIGHT_X"} connectsTo={[".U60 > .imported_pcb_port_237", ".C622 > .imported_pcb_port_963", ".R612 > .imported_pcb_port_1038"]}/>
    <net name={"CTRL_ADC_RIGHT_Y"} connectsTo={[".U60 > .imported_pcb_port_238", ".C623 > .imported_pcb_port_965", ".R613 > .imported_pcb_port_1040"]}/>
    <net name={"CTRL_SYS_5V"} connectsTo={[".U62 > .imported_pcb_port_279", ".U62 > .imported_pcb_port_281", ".C615 > .imported_pcb_port_300", ".C1101 > .imported_pcb_port_947", ".C630 > .imported_pcb_port_971", ".U110 > .imported_pcb_port_1068", ".U66 > .imported_pcb_port_1131"]}/>
    <net name={"CTRL_SWITCH_USB_N"} connectsTo={[".R600 > .imported_pcb_port_285", ".U113 > .imported_pcb_port_1080"]}/>
    <net name={"CTRL_SWITCH_USB_P"} connectsTo={[".R601 > .imported_pcb_port_287", ".U113 > .imported_pcb_port_1081"]}/>
    <net name={"CTRL_XTAL_OUT"} connectsTo={[".R602 > .imported_pcb_port_289", ".C614 > .imported_pcb_port_957", ".Y60 > .imported_pcb_port_1205"]}/>
    <net name={"CTRL_BOOT_BUTTON"} connectsTo={[".R605 > .imported_pcb_port_295", ".SW61 > .imported_pcb_port_308", ".SW61 > .imported_pcb_port_309"]}/>
    <net name={"USB_PORT3_VBUS"} connectsTo={[".U70 > .imported_pcb_port_313", ".C705 > .imported_pcb_port_375", ".U73 > .imported_pcb_port_455", ".C753 > .imported_pcb_port_484", ".U20 > .imported_pcb_port_672", ".C212 > .imported_pcb_port_718"]}/>
    <net name={"AUDIO_USB_N"} connectsTo={[".U70 > .imported_pcb_port_314", ".R700 > .imported_pcb_port_404"]}/>
    <net name={"AUDIO_USB_P"} connectsTo={[".U70 > .imported_pcb_port_315", ".R701 > .imported_pcb_port_406"]}/>
    <net name={"AUDIO_VDD"} connectsTo={[".U70 > .imported_pcb_port_316", ".C700 > .imported_pcb_port_365", ".R702 > .imported_pcb_port_407"]}/>
    <net name={"AUDIO_XTO"} connectsTo={[".U70 > .imported_pcb_port_318", ".R703 > .imported_pcb_port_409", ".Y70 > .imported_pcb_port_413", ".C710 > .imported_pcb_port_415"]}/>
    <net name={"AUDIO_XTI"} connectsTo={[".U70 > .imported_pcb_port_319", ".R703 > .imported_pcb_port_410", ".Y70 > .imported_pcb_port_414", ".C711 > .imported_pcb_port_417"]}/>
    <net name={"AUDIO_FL"} connectsTo={[".U70 > .imported_pcb_port_320", ".C708 > .imported_pcb_port_399"]}/>
    <net name={"AUDIO_FR"} connectsTo={[".U70 > .imported_pcb_port_321", ".C709 > .imported_pcb_port_401"]}/>
    <net name={"AUDIO_VCOM1"} connectsTo={[".U70 > .imported_pcb_port_322", ".C706 > .imported_pcb_port_395"]}/>
    <net name={"AUDIO_VCOM2"} connectsTo={[".U70 > .imported_pcb_port_323", ".C707 > .imported_pcb_port_397"]}/>
    <net name={"AUDIO_VCCA"} connectsTo={[".U70 > .imported_pcb_port_326", ".C701 > .imported_pcb_port_367"]}/>
    <net name={"AUDIO_MIC_AC"} connectsTo={[".U70 > .imported_pcb_port_327", ".C730 > .imported_pcb_port_438"]}/>
    <net name={"AUDIO_MBIAS"} connectsTo={[".U70 > .imported_pcb_port_328", ".R730 > .imported_pcb_port_435", ".C731 > .imported_pcb_port_439"]}/>
    <net name={"AUDIO_DAC_L"} connectsTo={[".U70 > .imported_pcb_port_329", ".C740 > .imported_pcb_port_377", ".R720 > .imported_pcb_port_419", ".C722 > .imported_pcb_port_427", ".C720 > .imported_pcb_port_460"]}/>
    <net name={"AUDIO_VCCL"} connectsTo={[".U70 > .imported_pcb_port_330", ".C702 > .imported_pcb_port_369"]}/>
    <net name={"AUDIO_VCCR"} connectsTo={[".U70 > .imported_pcb_port_332", ".C703 > .imported_pcb_port_371"]}/>
    <net name={"AUDIO_DAC_R"} connectsTo={[".U70 > .imported_pcb_port_333", ".C742 > .imported_pcb_port_381", ".R721 > .imported_pcb_port_421", ".C723 > .imported_pcb_port_429", ".C721 > .imported_pcb_port_462"]}/>
    <net name={"AUDIO_VCCP"} connectsTo={[".U70 > .imported_pcb_port_334", ".U70 > .imported_pcb_port_335", ".U70 > .imported_pcb_port_337", ".U70 > .imported_pcb_port_338", ".C704 > .imported_pcb_port_373"]}/>
    <net name={"AUDIO_ACTIVE"} connectsTo={[".U70 > .imported_pcb_port_340", ".R757 > .imported_pcb_port_492"]}/>
    <net name={"AUDIO_MIC_MUTE"} connectsTo={[".U70 > .imported_pcb_port_341", ".R704 > .imported_pcb_port_411"]}/>
    <net name={"AUDIO_RECORD_N"} connectsTo={[".U70 > .imported_pcb_port_342"]}/>
    <net name={"AUDIO_PLAY_N"} connectsTo={[".U70 > .imported_pcb_port_343"]}/>
    <net name={"SYS_5V"} connectsTo={[".U71 > .imported_pcb_port_346", ".U71 > .imported_pcb_port_352", ".U71 > .imported_pcb_port_356", ".C744 > .imported_pcb_port_385", ".C745 > .imported_pcb_port_387", ".C746 > .imported_pcb_port_389", ".C747 > .imported_pcb_port_391", ".U15 > .imported_pcb_port_642", ".C150 > .imported_pcb_port_652", ".C151 > .imported_pcb_port_654", ".U20 > .imported_pcb_port_663", ".U20 > .imported_pcb_port_667", ".U21 > .imported_pcb_port_679", ".U21 > .imported_pcb_port_683", ".C200 > .imported_pcb_port_694", ".C201 > .imported_pcb_port_696", ".C202 > .imported_pcb_port_698", ".C203 > .imported_pcb_port_700", ".C1100 > .imported_pcb_port_945", ".U110 > .imported_pcb_port_1064", ".U110 > .imported_pcb_port_1065"]}/>
    <net name={"AUDIO_AMP_ENABLE"} connectsTo={[".U71 > .imported_pcb_port_350", ".U71 > .imported_pcb_port_351", ".R740 > .imported_pcb_port_393"]}/>
    <net name={"AUDIO_AMP_R_P"} connectsTo={[".U71 > .imported_pcb_port_359", ".C743 > .imported_pcb_port_384"]}/>
    <net name={"AUDIO_AMP_R_N"} connectsTo={[".U71 > .imported_pcb_port_360", ".C742 > .imported_pcb_port_382"]}/>
    <net name={"AUDIO_AMP_L_N"} connectsTo={[".U71 > .imported_pcb_port_362", ".C740 > .imported_pcb_port_378"]}/>
    <net name={"AUDIO_AMP_L_P"} connectsTo={[".U71 > .imported_pcb_port_363", ".C741 > .imported_pcb_port_380"]}/>
    <net name={"USB_PORT3_N"} connectsTo={[".R700 > .imported_pcb_port_403", ".U10 > .imported_pcb_port_503"]}/>
    <net name={"USB_PORT3_P"} connectsTo={[".R701 > .imported_pcb_port_405", ".R702 > .imported_pcb_port_408", ".U10 > .imported_pcb_port_504"]}/>
    <net name={"HEADPHONE_L"} connectsTo={[".R722 > .imported_pcb_port_423", ".R754 > .imported_pcb_port_473", ".C755 > .imported_pcb_port_488"]}/>
    <net name={"HEADPHONE_R"} connectsTo={[".R723 > .imported_pcb_port_425", ".R755 > .imported_pcb_port_475", ".C756 > .imported_pcb_port_490"]}/>
    <net name={"AUDIO_DAMP_L"} connectsTo={[".C722 > .imported_pcb_port_428", ".R724 > .imported_pcb_port_431"]}/>
    <net name={"AUDIO_DAMP_R"} connectsTo={[".C723 > .imported_pcb_port_430", ".R725 > .imported_pcb_port_433"]}/>
    <net name={"MIC_BIASED_INPUT"} connectsTo={[".R730 > .imported_pcb_port_436", ".C730 > .imported_pcb_port_437"]}/>
    <net name={"HP_R_NEG"} connectsTo={[".U72 > .imported_pcb_port_442", ".R751 > .imported_pcb_port_467", ".R753 > .imported_pcb_port_471"]}/>
    <net name={"HP_R_OUT"} connectsTo={[".U72 > .imported_pcb_port_443", ".R753 > .imported_pcb_port_470", ".R755 > .imported_pcb_port_474"]}/>
    <net name={"HP_UNMUTE"} connectsTo={[".U72 > .imported_pcb_port_445", ".R756 > .imported_pcb_port_476"]}/>
    <net name={"HP_VSS"} connectsTo={[".U72 > .imported_pcb_port_446", ".C751 > .imported_pcb_port_480"]}/>
    <net name={"HP_CN"} connectsTo={[".U72 > .imported_pcb_port_447", ".C750 > .imported_pcb_port_479"]}/>
    <net name={"HP_CP"} connectsTo={[".U72 > .imported_pcb_port_448", ".C750 > .imported_pcb_port_478"]}/>
    <net name={"HP_3V3"} connectsTo={[".U72 > .imported_pcb_port_449", ".U73 > .imported_pcb_port_459", ".C752 > .imported_pcb_port_482", ".C754 > .imported_pcb_port_486"]}/>
    <net name={"HP_L_OUT"} connectsTo={[".U72 > .imported_pcb_port_452", ".R752 > .imported_pcb_port_468", ".R754 > .imported_pcb_port_472"]}/>
    <net name={"HP_L_NEG"} connectsTo={[".U72 > .imported_pcb_port_453", ".R750 > .imported_pcb_port_465", ".R752 > .imported_pcb_port_469"]}/>
    <net name={"HP_LDO_EN"} connectsTo={[".U73 > .imported_pcb_port_457", ".R757 > .imported_pcb_port_493", ".R758 > .imported_pcb_port_494"]}/>
    <net name={"HP_L_AC"} connectsTo={[".C720 > .imported_pcb_port_461", ".R750 > .imported_pcb_port_464"]}/>
    <net name={"HP_R_AC"} connectsTo={[".C721 > .imported_pcb_port_463", ".R751 > .imported_pcb_port_466"]}/>
    <net name={"LIPO_1S_POS_ISOLATED"} connectsTo={[".J98 > .imported_pcb_port_496"]}/>
    <net name={"LIPO_1S_NEG_ISOLATED"} connectsTo={[".J98 > .imported_pcb_port_497"]}/>
    <net name={"HUB_1V8_CORE"} connectsTo={[".U10 > .imported_pcb_port_522", ".C107 > .imported_pcb_port_577"]}/>
    <net name={"HUB_1V8_PLL"} connectsTo={[".U10 > .imported_pcb_port_559", ".C108 > .imported_pcb_port_579"]}/>
    <net name={"HUB_UPSTREAM_N"} connectsTo={[".U10 > .imported_pcb_port_555", ".U50 > .imported_pcb_port_626"]}/>
    <net name={"HUB_UPSTREAM_P"} connectsTo={[".U10 > .imported_pcb_port_556", ".U50 > .imported_pcb_port_625"]}/>
    <net name={"HUB_XTAL2"} connectsTo={[".U10 > .imported_pcb_port_557", ".Y10 > .imported_pcb_port_619", ".C111 > .imported_pcb_port_623"]}/>
    <net name={"HUB_XTAL1"} connectsTo={[".U10 > .imported_pcb_port_558", ".Y10 > .imported_pcb_port_617", ".C110 > .imported_pcb_port_621"]}/>
    <net name={"HUB_RBIAS"} connectsTo={[".U10 > .imported_pcb_port_560", ".R100 > .imported_pcb_port_583"]}/>
    <net name={"HUB_RESET_N"} connectsTo={[".U10 > .imported_pcb_port_540", ".R101 > .imported_pcb_port_586"]}/>
    <net name={"HUB_ATTACH_ENABLE"} connectsTo={[".U10 > .imported_pcb_port_541"]}/>
    <net name={"HUB_3V3"} connectsTo={[".U10 > .imported_pcb_port_502", ".U10 > .imported_pcb_port_507", ".U10 > .imported_pcb_port_521", ".U10 > .imported_pcb_port_543", ".U10 > .imported_pcb_port_549", ".U10 > .imported_pcb_port_554", ".U10 > .imported_pcb_port_561", ".C100 > .imported_pcb_port_563", ".C101 > .imported_pcb_port_565", ".C102 > .imported_pcb_port_567", ".C103 > .imported_pcb_port_569", ".C104 > .imported_pcb_port_571", ".C105 > .imported_pcb_port_573", ".C106 > .imported_pcb_port_575", ".C109 > .imported_pcb_port_581", ".R101 > .imported_pcb_port_585", ".R123 > .imported_pcb_port_614", ".R124 > .imported_pcb_port_616", ".U15 > .imported_pcb_port_646", ".L15 > .imported_pcb_port_651", ".C152 > .imported_pcb_port_656", ".R151 > .imported_pcb_port_661", ".R210 > .imported_pcb_port_705", ".R211 > .imported_pcb_port_711", ".R212 > .imported_pcb_port_717", ".R213 > .imported_pcb_port_723", ".R214 > .imported_pcb_port_729", ".R215 > .imported_pcb_port_735", ".R216 > .imported_pcb_port_741"]}/>
    <net name={"USB_PORT1_N"} connectsTo={[".U10 > .imported_pcb_port_498"]}/>
    <net name={"USB_PORT1_P"} connectsTo={[".U10 > .imported_pcb_port_499"]}/>
    <net name={"USB_PORT1_POWER_EN"} connectsTo={[".U10 > .imported_pcb_port_526", ".U20 > .imported_pcb_port_664", ".R200 > .imported_pcb_port_702"]}/>
    <net name={"USB_PORT1_OVERCURRENT_N"} connectsTo={[".U10 > .imported_pcb_port_525", ".U20 > .imported_pcb_port_677", ".R210 > .imported_pcb_port_704"]}/>
    <net name={"USB_PORT2_N"} connectsTo={[".U10 > .imported_pcb_port_500", ".U113 > .imported_pcb_port_1075"]}/>
    <net name={"USB_PORT2_P"} connectsTo={[".U10 > .imported_pcb_port_501", ".U113 > .imported_pcb_port_1074"]}/>
    <net name={"USB_PORT2_POWER_EN"} connectsTo={[".U10 > .imported_pcb_port_523", ".U20 > .imported_pcb_port_665", ".R201 > .imported_pcb_port_708"]}/>
    <net name={"USB_PORT2_OVERCURRENT_N"} connectsTo={[".U10 > .imported_pcb_port_524", ".U20 > .imported_pcb_port_674", ".R211 > .imported_pcb_port_710"]}/>
    <net name={"USB_PORT3_POWER_EN"} connectsTo={[".U10 > .imported_pcb_port_520", ".U20 > .imported_pcb_port_668", ".R202 > .imported_pcb_port_714"]}/>
    <net name={"USB_PORT3_OVERCURRENT_N"} connectsTo={[".U10 > .imported_pcb_port_519", ".U20 > .imported_pcb_port_673", ".R212 > .imported_pcb_port_716"]}/>
    <net name={"USB_PORT4_N"} connectsTo={[".U10 > .imported_pcb_port_505"]}/>
    <net name={"USB_PORT4_P"} connectsTo={[".U10 > .imported_pcb_port_506"]}/>
    <net name={"USB_PORT4_POWER_EN"} connectsTo={[".U10 > .imported_pcb_port_517", ".U20 > .imported_pcb_port_669", ".R203 > .imported_pcb_port_720"]}/>
    <net name={"USB_PORT4_OVERCURRENT_N"} connectsTo={[".U10 > .imported_pcb_port_518", ".U20 > .imported_pcb_port_670", ".R213 > .imported_pcb_port_722"]}/>
    <net name={"USB_PORT5_N"} connectsTo={[".U10 > .imported_pcb_port_508"]}/>
    <net name={"USB_PORT5_P"} connectsTo={[".U10 > .imported_pcb_port_509"]}/>
    <net name={"USB_PORT5_POWER_EN"} connectsTo={[".U10 > .imported_pcb_port_527", ".U21 > .imported_pcb_port_680", ".R204 > .imported_pcb_port_726"]}/>
    <net name={"USB_PORT5_OVERCURRENT_N"} connectsTo={[".U10 > .imported_pcb_port_532", ".U21 > .imported_pcb_port_693", ".R214 > .imported_pcb_port_728"]}/>
    <net name={"USB_PORT6_N"} connectsTo={[".U10 > .imported_pcb_port_550"]}/>
    <net name={"USB_PORT6_P"} connectsTo={[".U10 > .imported_pcb_port_551"]}/>
    <net name={"USB_PORT6_POWER_EN"} connectsTo={[".U10 > .imported_pcb_port_536", ".U21 > .imported_pcb_port_681", ".R205 > .imported_pcb_port_732"]}/>
    <net name={"USB_PORT6_OVERCURRENT_N"} connectsTo={[".U10 > .imported_pcb_port_535", ".U21 > .imported_pcb_port_690", ".R215 > .imported_pcb_port_734"]}/>
    <net name={"USB_PORT7_N"} connectsTo={[".U10 > .imported_pcb_port_552", ".U97 > .imported_pcb_port_1186"]}/>
    <net name={"USB_PORT7_P"} connectsTo={[".U10 > .imported_pcb_port_553", ".U97 > .imported_pcb_port_1187"]}/>
    <net name={"USB_PORT7_POWER_EN"} connectsTo={[".U10 > .imported_pcb_port_533", ".U21 > .imported_pcb_port_684", ".R206 > .imported_pcb_port_738"]}/>
    <net name={"USB_PORT7_OVERCURRENT_N"} connectsTo={[".U10 > .imported_pcb_port_534", ".U21 > .imported_pcb_port_689", ".R216 > .imported_pcb_port_740"]}/>
    <net name={"HUB_STRAP_13"} connectsTo={[".U10 > .imported_pcb_port_510", ".R110 > .imported_pcb_port_587"]}/>
    <net name={"HUB_STRAP_41"} connectsTo={[".U10 > .imported_pcb_port_538", ".R111 > .imported_pcb_port_589"]}/>
    <net name={"HUB_STRAP_42"} connectsTo={[".U10 > .imported_pcb_port_539", ".R112 > .imported_pcb_port_591"]}/>
    <net name={"HUB_STRAP_51"} connectsTo={[".U10 > .imported_pcb_port_548", ".R113 > .imported_pcb_port_593"]}/>
    <net name={"HUB_STRAP_49"} connectsTo={[".U10 > .imported_pcb_port_546", ".R114 > .imported_pcb_port_595"]}/>
    <net name={"HUB_STRAP_47"} connectsTo={[".U10 > .imported_pcb_port_544", ".R115 > .imported_pcb_port_597"]}/>
    <net name={"HUB_STRAP_33"} connectsTo={[".U10 > .imported_pcb_port_530", ".R116 > .imported_pcb_port_599"]}/>
    <net name={"HUB_STRAP_31"} connectsTo={[".U10 > .imported_pcb_port_528", ".R117 > .imported_pcb_port_601"]}/>
    <net name={"HUB_STRAP_17"} connectsTo={[".U10 > .imported_pcb_port_514", ".R118 > .imported_pcb_port_603"]}/>
    <net name={"HUB_STRAP_15"} connectsTo={[".U10 > .imported_pcb_port_512", ".R119 > .imported_pcb_port_605"]}/>
    <net name={"HUB_STRAP_50"} connectsTo={[".U10 > .imported_pcb_port_547", ".R120 > .imported_pcb_port_607"]}/>
    <net name={"HUB_STRAP_48"} connectsTo={[".U10 > .imported_pcb_port_545", ".R121 > .imported_pcb_port_609"]}/>
    <net name={"HUB_STRAP_34"} connectsTo={[".U10 > .imported_pcb_port_531", ".R122 > .imported_pcb_port_611"]}/>
    <net name={"HUB_STRAP_40"} connectsTo={[".U10 > .imported_pcb_port_537", ".R123 > .imported_pcb_port_613"]}/>
    <net name={"HUB_STRAP_45"} connectsTo={[".U10 > .imported_pcb_port_542", ".R124 > .imported_pcb_port_615"]}/>
    <net name={"RECOVERY_USB_P"} connectsTo={[".U50 > .imported_pcb_port_627"]}/>
    <net name={"RECOVERY_USB_N"} connectsTo={[".U50 > .imported_pcb_port_628"]}/>
    <net name={"USB_MUX_OE_N"} connectsTo={[".U50 > .imported_pcb_port_630", ".R500 > .imported_pcb_port_638"]}/>
    <net name={"USB_HOST_N"} connectsTo={[".U50 > .imported_pcb_port_631", ".J2 > .imported_pcb_port_846"]}/>
    <net name={"USB_HOST_P"} connectsTo={[".U50 > .imported_pcb_port_632", ".J2 > .imported_pcb_port_848"]}/>
    <net name={"USB_MUX_SELECT_RECOVERY"} connectsTo={[".U50 > .imported_pcb_port_633", ".R501 > .imported_pcb_port_639"]}/>
    <net name={"MODULE_3V3"} connectsTo={[".U50 > .imported_pcb_port_634", ".C500 > .imported_pcb_port_635", ".R500 > .imported_pcb_port_637", ".J1 > .imported_pcb_port_821", ".J1 > .imported_pcb_port_827", ".J1 > .imported_pcb_port_829"]}/>
    <net name={"HUB_SUPPLY_EN"} connectsTo={[".U15 > .imported_pcb_port_643", ".R150 > .imported_pcb_port_658"]}/>
    <net name={"HUB_BUCK_SW"} connectsTo={[".U15 > .imported_pcb_port_647", ".L15 > .imported_pcb_port_650"]}/>
    <net name={"HUB_POWER_GOOD"} connectsTo={[".U15 > .imported_pcb_port_648", ".R151 > .imported_pcb_port_660"]}/>
    <net name={"USB_PORT1_VBUS"} connectsTo={[".U20 > .imported_pcb_port_676", ".C210 > .imported_pcb_port_706"]}/>
    <net name={"USB_PORT2_VBUS"} connectsTo={[".U20 > .imported_pcb_port_675", ".C211 > .imported_pcb_port_712"]}/>
    <net name={"USB_PORT4_VBUS"} connectsTo={[".U20 > .imported_pcb_port_671", ".C213 > .imported_pcb_port_724"]}/>
    <net name={"USB_PORT5_VBUS"} connectsTo={[".U21 > .imported_pcb_port_692", ".C214 > .imported_pcb_port_730"]}/>
    <net name={"USB_PORT6_VBUS"} connectsTo={[".U21 > .imported_pcb_port_691", ".C215 > .imported_pcb_port_736"]}/>
    <net name={"USB_PORT7_VBUS"} connectsTo={[".U21 > .imported_pcb_port_688", ".C216 > .imported_pcb_port_742", ".R2520 > .imported_pcb_port_1031"]}/>
    <net name={"MODULE_5V"} connectsTo={[".J1 > .imported_pcb_port_820", ".J1 > .imported_pcb_port_822", ".J1 > .imported_pcb_port_824", ".J1 > .imported_pcb_port_826", ".J1 > .imported_pcb_port_828", ".J1 > .imported_pcb_port_830"]}/>
    <net name={"DISPLAY_I2C_SCL"} connectsTo={[".J1 > .imported_pcb_port_823"]}/>
    <net name={"DISPLAY_I2C_SDA"} connectsTo={[".J1 > .imported_pcb_port_825"]}/>
    <net name={"RECOVERY_GROUND_ONLY"} connectsTo={[".J1 > .imported_pcb_port_836"]}/>
    <net name={"GLOBAL_EN_OPEN_DRAIN"} connectsTo={[".J1 > .imported_pcb_port_842"]}/>
    <net name={"USB_HOST_ID"} connectsTo={[".J2 > .imported_pcb_port_844"]}/>
    <net name={"PCIE_CLKREQ_N"} connectsTo={[".J2 > .imported_pcb_port_845"]}/>
    <net name={"PCIE_PERST_N"} connectsTo={[".J2 > .imported_pcb_port_852"]}/>
    <net name={"PCIE_REFCLK_P"} connectsTo={[".J2 > .imported_pcb_port_853"]}/>
    <net name={"PCIE_REFCLK_N"} connectsTo={[".J2 > .imported_pcb_port_855"]}/>
    <net name={"HDMI_CEC"} connectsTo={[".J2 > .imported_pcb_port_894"]}/>
    <net name={"HDMI_D2_P"} connectsTo={[".J2 > .imported_pcb_port_913"]}/>
    <net name={"HDMI_D2_N"} connectsTo={[".J2 > .imported_pcb_port_915"]}/>
    <net name={"DSI1_D0_N"} connectsTo={[".J2 > .imported_pcb_port_918"]}/>
    <net name={"HDMI_D1_P"} connectsTo={[".J2 > .imported_pcb_port_919"]}/>
    <net name={"DSI1_D0_P"} connectsTo={[".J2 > .imported_pcb_port_920"]}/>
    <net name={"HDMI_D1_N"} connectsTo={[".J2 > .imported_pcb_port_921"]}/>
    <net name={"DSI1_D1_N"} connectsTo={[".J2 > .imported_pcb_port_924"]}/>
    <net name={"HDMI_D0_P"} connectsTo={[".J2 > .imported_pcb_port_925"]}/>
    <net name={"DSI1_D1_P"} connectsTo={[".J2 > .imported_pcb_port_926"]}/>
    <net name={"HDMI_D0_N"} connectsTo={[".J2 > .imported_pcb_port_927"]}/>
    <net name={"DSI1_CLK_N"} connectsTo={[".J2 > .imported_pcb_port_930"]}/>
    <net name={"HDMI_CLK_P"} connectsTo={[".J2 > .imported_pcb_port_931"]}/>
    <net name={"DSI1_CLK_P"} connectsTo={[".J2 > .imported_pcb_port_932"]}/>
    <net name={"HDMI_CLK_N"} connectsTo={[".J2 > .imported_pcb_port_933"]}/>
    <net name={"DSI1_D2_N"} connectsTo={[".J2 > .imported_pcb_port_936"]}/>
    <net name={"DSI1_D3_N"} connectsTo={[".J2 > .imported_pcb_port_937"]}/>
    <net name={"DSI1_D2_P"} connectsTo={[".J2 > .imported_pcb_port_938"]}/>
    <net name={"DSI1_D3_P"} connectsTo={[".J2 > .imported_pcb_port_939"]}/>
    <net name={"HAPTIC_3V3"} connectsTo={[".C631 > .imported_pcb_port_973", ".C633 > .imported_pcb_port_977", ".C635 > .imported_pcb_port_981", ".C638 > .imported_pcb_port_987", ".C639 > .imported_pcb_port_989", ".C642 > .imported_pcb_port_995", ".C643 > .imported_pcb_port_997", ".C645 > .imported_pcb_port_1001", ".C646 > .imported_pcb_port_1003", ".C647 > .imported_pcb_port_1005", ".U64 > .imported_pcb_port_1111", ".U64 > .imported_pcb_port_1115", ".U65 > .imported_pcb_port_1121", ".U65 > .imported_pcb_port_1125", ".U66 > .imported_pcb_port_1126", ".U67 > .imported_pcb_port_1137", ".U68 > .imported_pcb_port_1145", ".U69 > .imported_pcb_port_1154"]}/>
    <net name={"HAPTIC_LEFT_REG"} connectsTo={[".C632 > .imported_pcb_port_975", ".U64 > .imported_pcb_port_1106"]}/>
    <net name={"HAPTIC_RIGHT_REG"} connectsTo={[".C634 > .imported_pcb_port_979", ".U65 > .imported_pcb_port_1116"]}/>
    <net name={"AON_3V3"} connectsTo={[".C930 > .imported_pcb_port_1007", ".C931 > .imported_pcb_port_1009", ".C932 > .imported_pcb_port_1011", ".C933 > .imported_pcb_port_1013", ".C934 > .imported_pcb_port_1015", ".C935 > .imported_pcb_port_1017", ".C936 > .imported_pcb_port_1019", ".R931 > .imported_pcb_port_1057", ".R933 > .imported_pcb_port_1061", ".R934 > .imported_pcb_port_1063", ".U97 > .imported_pcb_port_1155", ".U97 > .imported_pcb_port_1163", ".U97 > .imported_pcb_port_1178", ".U97 > .imported_pcb_port_1190", ".U97 > .imported_pcb_port_1202"]}/>
    <net name={"AON_FAULT_N"} connectsTo={[".C937 > .imported_pcb_port_1021", ".U97 > .imported_pcb_port_1161", ".U97 > .imported_pcb_port_1183"]}/>
    <net name={"POWER_NTC_ADC"} connectsTo={[".C938 > .imported_pcb_port_1023", ".R932 > .imported_pcb_port_1058", ".U97 > .imported_pcb_port_1165"]}/>
    <net name={"CTRL_SYS_FAULT_N"} connectsTo={[".R1100 > .imported_pcb_port_1026", ".U110 > .imported_pcb_port_1066"]}/>
    <net name={"CTRL_USB_DISABLE"} connectsTo={[".R1103 > .imported_pcb_port_1028", ".U112 > .imported_pcb_port_1070", ".U113 > .imported_pcb_port_1079"]}/>
    <net name={"POWER_USB_VBUS_SENSE"} connectsTo={[".R2520 > .imported_pcb_port_1030", ".R2521 > .imported_pcb_port_1033", ".U97 > .imported_pcb_port_1185"]}/>
    <net name={"STICK_LEFT_X_RAW"} connectsTo={[".R610 > .imported_pcb_port_1035"]}/>
    <net name={"STICK_LEFT_Y_RAW"} connectsTo={[".R611 > .imported_pcb_port_1037"]}/>
    <net name={"STICK_RIGHT_X_RAW"} connectsTo={[".R612 > .imported_pcb_port_1039"]}/>
    <net name={"STICK_RIGHT_Y_RAW"} connectsTo={[".R613 > .imported_pcb_port_1041"]}/>
    <net name={"HAPTIC_DRIVER_ENABLE"} connectsTo={[".R635 > .imported_pcb_port_1053", ".U64 > .imported_pcb_port_1110", ".U65 > .imported_pcb_port_1120", ".U69 > .imported_pcb_port_1152"]}/>
    <net name={"POWER_MCU_BOOT0"} connectsTo={[".R930 > .imported_pcb_port_1055", ".U97 > .imported_pcb_port_1198"]}/>
    <net name={"PACK_NTC_CONDITIONED"} connectsTo={[".R932 > .imported_pcb_port_1059"]}/>
    <net name={"PACK_MCU_SCL"} connectsTo={[".R933 > .imported_pcb_port_1060", ".U97 > .imported_pcb_port_1175"]}/>
    <net name={"PACK_MCU_SDA"} connectsTo={[".R934 > .imported_pcb_port_1062", ".U97 > .imported_pcb_port_1176"]}/>
    <net name={"HAPTIC_LEFT_SCL"} connectsTo={[".U64 > .imported_pcb_port_1107", ".U67 > .imported_pcb_port_1138"]}/>
    <net name={"HAPTIC_LEFT_SDA"} connectsTo={[".U64 > .imported_pcb_port_1108", ".U67 > .imported_pcb_port_1139"]}/>
    <net name={"HAPTIC_LEFT_OUT_P"} connectsTo={[".U64 > .imported_pcb_port_1112"]}/>
    <net name={"HAPTIC_LEFT_OUT_N"} connectsTo={[".U64 > .imported_pcb_port_1114"]}/>
    <net name={"HAPTIC_RIGHT_SCL"} connectsTo={[".U65 > .imported_pcb_port_1117", ".U68 > .imported_pcb_port_1146"]}/>
    <net name={"HAPTIC_RIGHT_SDA"} connectsTo={[".U65 > .imported_pcb_port_1118", ".U68 > .imported_pcb_port_1147"]}/>
    <net name={"HAPTIC_RIGHT_OUT_P"} connectsTo={[".U65 > .imported_pcb_port_1122"]}/>
    <net name={"HAPTIC_RIGHT_OUT_N"} connectsTo={[".U65 > .imported_pcb_port_1124"]}/>
    <net name={"MCU_CHARGE_PERMIT"} connectsTo={[".U97 > .imported_pcb_port_1166"]}/>
    <net name={"MCU_CHARGE_ARM"} connectsTo={[".U97 > .imported_pcb_port_1167"]}/>
    <net name={"PD_RESET"} connectsTo={[".U97 > .imported_pcb_port_1168"]}/>
    <net name={"PD_ALERT_N"} connectsTo={[".U97 > .imported_pcb_port_1169"]}/>
    <net name={"PD_ATTACH_N"} connectsTo={[".U97 > .imported_pcb_port_1170"]}/>
    <net name={"CHARGE_ARMED"} connectsTo={[".U97 > .imported_pcb_port_1171"]}/>
    <net name={"AON_HEARTBEAT"} connectsTo={[".U97 > .imported_pcb_port_1174"]}/>
    <net name={"PACK_BUS_EN"} connectsTo={[".U97 > .imported_pcb_port_1179"]}/>
    <net name={"MCU_INPUT_PERMIT"} connectsTo={[".U97 > .imported_pcb_port_1180"]}/>
    <net name={"MCU_INPUT_ARM"} connectsTo={[".U97 > .imported_pcb_port_1181"]}/>
    <net name={"PD_INPUT_ARMED"} connectsTo={[".U97 > .imported_pcb_port_1182"]}/>
    <net name={"PD_INPUT_FAULT_N"} connectsTo={[".U97 > .imported_pcb_port_1184"]}/>
    <net name={"POWER_SWDIO"} connectsTo={[".U97 > .imported_pcb_port_1188"]}/>
    <net name={"POWER_SWCLK"} connectsTo={[".U97 > .imported_pcb_port_1191"]}/>
    <net name={"PD_SCL"} connectsTo={[".U97 > .imported_pcb_port_1196"]}/>
    <net name={"PD_SDA"} connectsTo={[".U97 > .imported_pcb_port_1197"]}/>
    <trace path={[".J80 > .imported_pcb_port_1", "net.HDMI_PORT_D2_P"]}/>
    <trace path={[".J80 > .imported_pcb_port_2", "net.GND"]}/>
    <trace path={[".J80 > .imported_pcb_port_3", "net.HDMI_PORT_D2_N"]}/>
    <trace path={[".J80 > .imported_pcb_port_4", "net.HDMI_PORT_D1_P"]}/>
    <trace path={[".J80 > .imported_pcb_port_5", "net.GND"]}/>
    <trace path={[".J80 > .imported_pcb_port_6", "net.HDMI_PORT_D1_N"]}/>
    <trace path={[".J80 > .imported_pcb_port_7", "net.HDMI_PORT_D0_P"]}/>
    <trace path={[".J80 > .imported_pcb_port_8", "net.GND"]}/>
    <trace path={[".J80 > .imported_pcb_port_9", "net.HDMI_PORT_D0_N"]}/>
    <trace path={[".J80 > .imported_pcb_port_10", "net.HDMI_PORT_CLK_P"]}/>
    <trace path={[".J80 > .imported_pcb_port_11", "net.GND"]}/>
    <trace path={[".J80 > .imported_pcb_port_12", "net.HDMI_PORT_CLK_N"]}/>
    <trace path={[".J80 > .imported_pcb_port_13", "net.HDMI_PORT_CEC"]}/>
    <trace path={[".J80 > .imported_pcb_port_15", "net.HDMI_DDC_SCL"]}/>
    <trace path={[".J80 > .imported_pcb_port_16", "net.HDMI_DDC_SDA"]}/>
    <trace path={[".J80 > .imported_pcb_port_17", "net.GND"]}/>
    <trace path={[".J80 > .imported_pcb_port_18", "net.HDMI_PORT_5V"]}/>
    <trace path={[".J80 > .imported_pcb_port_19", "net.HDMI_HPD"]}/>
    <trace path={[".J80 > .imported_pcb_port_20", "net.GND"]}/>
    <trace path={[".J80 > .imported_pcb_port_21", "net.GND"]}/>
    <trace path={[".J80 > .imported_pcb_port_22", "net.GND"]}/>
    <trace path={[".J80 > .imported_pcb_port_23", "net.GND"]}/>
    <trace path={[".J90 > .imported_pcb_port_24", "net.USB_C_SHIELD"]}/>
    <trace path={[".J90 > .imported_pcb_port_25", "net.USB_C_SHIELD"]}/>
    <trace path={[".J90 > .imported_pcb_port_26", "net.USB_C_SHIELD"]}/>
    <trace path={[".J90 > .imported_pcb_port_27", "net.USB_C_SHIELD"]}/>
    <trace path={[".J90 > .imported_pcb_port_29", "net.PD_CC1"]}/>
    <trace path={[".J90 > .imported_pcb_port_35", "net.PD_CC2"]}/>
    <trace path={[".J90 > .imported_pcb_port_36", "net.GND"]}/>
    <trace path={[".J90 > .imported_pcb_port_37", "net.GND"]}/>
    <trace path={[".J90 > .imported_pcb_port_38", "net.USB_C_INPUT_VBUS"]}/>
    <trace path={[".J90 > .imported_pcb_port_39", "net.USB_C_INPUT_VBUS"]}/>
    <trace path={[".J30 > .imported_pcb_port_40", "net.GND"]}/>
    <trace path={[".J30 > .imported_pcb_port_41", "net.NVME_3V3"]}/>
    <trace path={[".J30 > .imported_pcb_port_42", "net.GND"]}/>
    <trace path={[".J30 > .imported_pcb_port_43", "net.NVME_3V3"]}/>
    <trace path={[".J30 > .imported_pcb_port_48", "net.GND"]}/>
    <trace path={[".J30 > .imported_pcb_port_51", "net.NVME_3V3"]}/>
    <trace path={[".J30 > .imported_pcb_port_53", "net.NVME_3V3"]}/>
    <trace path={[".J30 > .imported_pcb_port_54", "net.GND"]}/>
    <trace path={[".J30 > .imported_pcb_port_55", "net.NVME_3V3"]}/>
    <trace path={[".J30 > .imported_pcb_port_57", "net.NVME_3V3"]}/>
    <trace path={[".J30 > .imported_pcb_port_60", "net.GND"]}/>
    <trace path={[".J30 > .imported_pcb_port_66", "net.GND"]}/>
    <trace path={[".J30 > .imported_pcb_port_72", "net.GND"]}/>
    <trace path={[".J30 > .imported_pcb_port_78", "net.GND"]}/>
    <trace path={[".J30 > .imported_pcb_port_80", "net.PCIE_HOST_RX_N"]}/>
    <trace path={[".J30 > .imported_pcb_port_82", "net.PCIE_HOST_RX_P"]}/>
    <trace path={[".J30 > .imported_pcb_port_84", "net.GND"]}/>
    <trace path={[".J30 > .imported_pcb_port_86", "net.PCIE_HOST_TX_N"]}/>
    <trace path={[".J30 > .imported_pcb_port_88", "net.PCIE_HOST_TX_P"]}/>
    <trace path={[".J30 > .imported_pcb_port_89", "net.NVME_PERST_N"]}/>
    <trace path={[".J30 > .imported_pcb_port_90", "net.GND"]}/>
    <trace path={[".J30 > .imported_pcb_port_91", "net.NVME_CLKREQ_N"]}/>
    <trace path={[".J30 > .imported_pcb_port_92", "net.NVME_REFCLK_N"]}/>
    <trace path={[".J30 > .imported_pcb_port_94", "net.NVME_REFCLK_P"]}/>
    <trace path={[".J30 > .imported_pcb_port_96", "net.GND"]}/>
    <trace path={[".J30 > .imported_pcb_port_100", "net.NVME_PEDET"]}/>
    <trace path={[".J30 > .imported_pcb_port_101", "net.NVME_3V3"]}/>
    <trace path={[".J30 > .imported_pcb_port_102", "net.GND"]}/>
    <trace path={[".J30 > .imported_pcb_port_103", "net.NVME_3V3"]}/>
    <trace path={[".J30 > .imported_pcb_port_104", "net.GND"]}/>
    <trace path={[".J30 > .imported_pcb_port_105", "net.NVME_3V3"]}/>
    <trace path={[".J30 > .imported_pcb_port_106", "net.GND"]}/>
    <trace path={[".J140 > .imported_pcb_port_107", "net.MICROSD_DAT2"]}/>
    <trace path={[".J140 > .imported_pcb_port_108", "net.MICROSD_DAT3"]}/>
    <trace path={[".J140 > .imported_pcb_port_109", "net.MICROSD_CMD"]}/>
    <trace path={[".J140 > .imported_pcb_port_110", "net.MICROSD_VDD"]}/>
    <trace path={[".J140 > .imported_pcb_port_111", "net.MICROSD_CLK"]}/>
    <trace path={[".J140 > .imported_pcb_port_112", "net.GND"]}/>
    <trace path={[".J140 > .imported_pcb_port_113", "net.MICROSD_DAT0"]}/>
    <trace path={[".J140 > .imported_pcb_port_114", "net.MICROSD_DAT1"]}/>
    <trace path={[".J140 > .imported_pcb_port_115", "net.MICROSD_CD_N"]}/>
    <trace path={[".J140 > .imported_pcb_port_116", "net.GND"]}/>
    <trace path={[".J140 > .imported_pcb_port_117", "net.GND"]}/>
    <trace path={[".J140 > .imported_pcb_port_118", "net.GND"]}/>
    <trace path={[".J140 > .imported_pcb_port_119", "net.GND"]}/>
    <trace path={[".J70 > .imported_pcb_port_120", "net.SPEAKER_L_P"]}/>
    <trace path={[".J70 > .imported_pcb_port_121", "net.SPEAKER_L_N"]}/>
    <trace path={[".J71 > .imported_pcb_port_124", "net.SPEAKER_R_P"]}/>
    <trace path={[".J71 > .imported_pcb_port_125", "net.SPEAKER_R_N"]}/>
    <trace path={[".SW600 > .imported_pcb_port_128", "net.CTRL_BTN_DPAD_UP_N"]}/>
    <trace path={[".SW600 > .imported_pcb_port_130", "net.CTRL_BTN_DPAD_UP_N"]}/>
    <trace path={[".SW600 > .imported_pcb_port_129", "net.GND"]}/>
    <trace path={[".SW600 > .imported_pcb_port_131", "net.GND"]}/>
    <trace path={[".SW601 > .imported_pcb_port_132", "net.CTRL_BTN_DPAD_DOWN_N"]}/>
    <trace path={[".SW601 > .imported_pcb_port_134", "net.CTRL_BTN_DPAD_DOWN_N"]}/>
    <trace path={[".SW601 > .imported_pcb_port_133", "net.GND"]}/>
    <trace path={[".SW601 > .imported_pcb_port_135", "net.GND"]}/>
    <trace path={[".SW602 > .imported_pcb_port_136", "net.CTRL_BTN_DPAD_LEFT_N"]}/>
    <trace path={[".SW602 > .imported_pcb_port_138", "net.CTRL_BTN_DPAD_LEFT_N"]}/>
    <trace path={[".SW602 > .imported_pcb_port_137", "net.GND"]}/>
    <trace path={[".SW602 > .imported_pcb_port_139", "net.GND"]}/>
    <trace path={[".SW603 > .imported_pcb_port_140", "net.CTRL_BTN_DPAD_RIGHT_N"]}/>
    <trace path={[".SW603 > .imported_pcb_port_142", "net.CTRL_BTN_DPAD_RIGHT_N"]}/>
    <trace path={[".SW603 > .imported_pcb_port_141", "net.GND"]}/>
    <trace path={[".SW603 > .imported_pcb_port_143", "net.GND"]}/>
    <trace path={[".SW604 > .imported_pcb_port_144", "net.CTRL_BTN_A_N"]}/>
    <trace path={[".SW604 > .imported_pcb_port_146", "net.CTRL_BTN_A_N"]}/>
    <trace path={[".SW604 > .imported_pcb_port_145", "net.GND"]}/>
    <trace path={[".SW604 > .imported_pcb_port_147", "net.GND"]}/>
    <trace path={[".SW605 > .imported_pcb_port_148", "net.CTRL_BTN_B_N"]}/>
    <trace path={[".SW605 > .imported_pcb_port_150", "net.CTRL_BTN_B_N"]}/>
    <trace path={[".SW605 > .imported_pcb_port_149", "net.GND"]}/>
    <trace path={[".SW605 > .imported_pcb_port_151", "net.GND"]}/>
    <trace path={[".SW606 > .imported_pcb_port_152", "net.CTRL_BTN_X_N"]}/>
    <trace path={[".SW606 > .imported_pcb_port_154", "net.CTRL_BTN_X_N"]}/>
    <trace path={[".SW606 > .imported_pcb_port_153", "net.GND"]}/>
    <trace path={[".SW606 > .imported_pcb_port_155", "net.GND"]}/>
    <trace path={[".SW607 > .imported_pcb_port_156", "net.CTRL_BTN_Y_N"]}/>
    <trace path={[".SW607 > .imported_pcb_port_158", "net.CTRL_BTN_Y_N"]}/>
    <trace path={[".SW607 > .imported_pcb_port_157", "net.GND"]}/>
    <trace path={[".SW607 > .imported_pcb_port_159", "net.GND"]}/>
    <trace path={[".SW608 > .imported_pcb_port_160", "net.CTRL_BTN_L_N"]}/>
    <trace path={[".SW608 > .imported_pcb_port_162", "net.CTRL_BTN_L_N"]}/>
    <trace path={[".SW608 > .imported_pcb_port_161", "net.GND"]}/>
    <trace path={[".SW608 > .imported_pcb_port_163", "net.GND"]}/>
    <trace path={[".SW609 > .imported_pcb_port_164", "net.CTRL_BTN_R_N"]}/>
    <trace path={[".SW609 > .imported_pcb_port_166", "net.CTRL_BTN_R_N"]}/>
    <trace path={[".SW609 > .imported_pcb_port_165", "net.GND"]}/>
    <trace path={[".SW609 > .imported_pcb_port_167", "net.GND"]}/>
    <trace path={[".SW610 > .imported_pcb_port_168", "net.CTRL_BTN_ZL_N"]}/>
    <trace path={[".SW610 > .imported_pcb_port_170", "net.CTRL_BTN_ZL_N"]}/>
    <trace path={[".SW610 > .imported_pcb_port_169", "net.GND"]}/>
    <trace path={[".SW610 > .imported_pcb_port_171", "net.GND"]}/>
    <trace path={[".SW611 > .imported_pcb_port_172", "net.CTRL_BTN_ZR_N"]}/>
    <trace path={[".SW611 > .imported_pcb_port_174", "net.CTRL_BTN_ZR_N"]}/>
    <trace path={[".SW611 > .imported_pcb_port_173", "net.GND"]}/>
    <trace path={[".SW611 > .imported_pcb_port_175", "net.GND"]}/>
    <trace path={[".SW614 > .imported_pcb_port_176", "net.CTRL_BTN_PLUS_N"]}/>
    <trace path={[".SW614 > .imported_pcb_port_178", "net.CTRL_BTN_PLUS_N"]}/>
    <trace path={[".SW614 > .imported_pcb_port_177", "net.GND"]}/>
    <trace path={[".SW614 > .imported_pcb_port_179", "net.GND"]}/>
    <trace path={[".SW615 > .imported_pcb_port_180", "net.CTRL_BTN_MINUS_N"]}/>
    <trace path={[".SW615 > .imported_pcb_port_182", "net.CTRL_BTN_MINUS_N"]}/>
    <trace path={[".SW615 > .imported_pcb_port_181", "net.GND"]}/>
    <trace path={[".SW615 > .imported_pcb_port_183", "net.GND"]}/>
    <trace path={[".SW616 > .imported_pcb_port_184", "net.CTRL_BTN_HOME_N"]}/>
    <trace path={[".SW616 > .imported_pcb_port_186", "net.CTRL_BTN_HOME_N"]}/>
    <trace path={[".SW616 > .imported_pcb_port_185", "net.GND"]}/>
    <trace path={[".SW616 > .imported_pcb_port_187", "net.GND"]}/>
    <trace path={[".SW617 > .imported_pcb_port_188", "net.CTRL_BTN_CAPTURE_N"]}/>
    <trace path={[".SW617 > .imported_pcb_port_190", "net.CTRL_BTN_CAPTURE_N"]}/>
    <trace path={[".SW617 > .imported_pcb_port_189", "net.GND"]}/>
    <trace path={[".SW617 > .imported_pcb_port_191", "net.GND"]}/>
    <trace path={[".SW618 > .imported_pcb_port_192", "net.CTRL_BTN_VOLUME_UP_N"]}/>
    <trace path={[".SW618 > .imported_pcb_port_193", "net.GND"]}/>
    <trace path={[".SW619 > .imported_pcb_port_194", "net.CTRL_BTN_VOLUME_DOWN_N"]}/>
    <trace path={[".SW619 > .imported_pcb_port_195", "net.GND"]}/>
    <trace path={[".SW97 > .imported_pcb_port_196", "net.POWER_BUTTON_N"]}/>
    <trace path={[".SW97 > .imported_pcb_port_197", "net.GND"]}/>
    <trace path={[".U60 > .imported_pcb_port_216", "net.GND"]}/>
    <trace path={[".U60 > .imported_pcb_port_254", "net.GND"]}/>
    <trace path={[".U60 > .imported_pcb_port_217", "net.CTRL_XIN"]}/>
    <trace path={[".U60 > .imported_pcb_port_218", "net.CTRL_XOUT"]}/>
    <trace path={[".U60 > .imported_pcb_port_221", "net.CTRL_SWCLK"]}/>
    <trace path={[".U60 > .imported_pcb_port_222", "net.CTRL_SWDIO"]}/>
    <trace path={[".U60 > .imported_pcb_port_223", "net.CTRL_RUN"]}/>
    <trace path={[".U60 > .imported_pcb_port_240", "net.CTRL_3V3"]}/>
    <trace path={[".U60 > .imported_pcb_port_241", "net.CTRL_3V3"]}/>
    <trace path={[".U60 > .imported_pcb_port_242", "net.CTRL_CORE_1V1"]}/>
    <trace path={[".U60 > .imported_pcb_port_243", "net.CTRL_USB_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_244", "net.CTRL_USB_P"]}/>
    <trace path={[".U60 > .imported_pcb_port_245", "net.CTRL_3V3"]}/>
    <trace path={[".U60 > .imported_pcb_port_248", "net.CTRL_QSPI_SD3"]}/>
    <trace path={[".U60 > .imported_pcb_port_249", "net.CTRL_QSPI_SCLK"]}/>
    <trace path={[".U60 > .imported_pcb_port_250", "net.CTRL_QSPI_SD0"]}/>
    <trace path={[".U60 > .imported_pcb_port_251", "net.CTRL_QSPI_SD2"]}/>
    <trace path={[".U60 > .imported_pcb_port_252", "net.CTRL_QSPI_SD1"]}/>
    <trace path={[".U60 > .imported_pcb_port_253", "net.CTRL_QSPI_CSN"]}/>
    <trace path={[".U60 > .imported_pcb_port_198", "net.CTRL_3V3"]}/>
    <trace path={[".U60 > .imported_pcb_port_207", "net.CTRL_3V3"]}/>
    <trace path={[".U60 > .imported_pcb_port_219", "net.CTRL_3V3"]}/>
    <trace path={[".U60 > .imported_pcb_port_230", "net.CTRL_3V3"]}/>
    <trace path={[".U60 > .imported_pcb_port_239", "net.CTRL_3V3"]}/>
    <trace path={[".U60 > .imported_pcb_port_246", "net.CTRL_3V3"]}/>
    <trace path={[".U60 > .imported_pcb_port_220", "net.CTRL_CORE_1V1"]}/>
    <trace path={[".U60 > .imported_pcb_port_247", "net.CTRL_CORE_1V1"]}/>
    <trace path={[".U60 > .imported_pcb_port_199", "net.CTRL_BTN_DPAD_UP_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_200", "net.CTRL_BTN_DPAD_DOWN_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_201", "net.CTRL_BTN_DPAD_LEFT_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_202", "net.CTRL_BTN_DPAD_RIGHT_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_203", "net.CTRL_BTN_A_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_204", "net.CTRL_BTN_B_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_205", "net.CTRL_BTN_X_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_206", "net.CTRL_BTN_Y_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_208", "net.CTRL_BTN_L_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_209", "net.CTRL_BTN_R_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_210", "net.CTRL_BTN_ZL_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_211", "net.CTRL_BTN_ZR_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_212", "net.CTRL_BTN_LEFT_STICK_CLICK_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_213", "net.CTRL_BTN_RIGHT_STICK_CLICK_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_214", "net.CTRL_BTN_PLUS_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_215", "net.CTRL_BTN_MINUS_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_224", "net.CTRL_BTN_HOME_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_225", "net.CTRL_BTN_CAPTURE_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_226", "net.CTRL_BTN_VOLUME_UP_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_227", "net.CTRL_BTN_VOLUME_DOWN_N"]}/>
    <trace path={[".U60 > .imported_pcb_port_228", "net.CTRL_IMU_SDA"]}/>
    <trace path={[".U60 > .imported_pcb_port_229", "net.CTRL_IMU_SCL"]}/>
    <trace path={[".U60 > .imported_pcb_port_231", "net.CTRL_HAPTIC_RIGHT_SDA"]}/>
    <trace path={[".U60 > .imported_pcb_port_232", "net.CTRL_HAPTIC_RIGHT_SCL"]}/>
    <trace path={[".U60 > .imported_pcb_port_233", "net.CTRL_HAPTIC_ENABLE"]}/>
    <trace path={[".U60 > .imported_pcb_port_234", "net.CTRL_IMU_INTERRUPT"]}/>
    <trace path={[".U60 > .imported_pcb_port_235", "net.CTRL_ADC_LEFT_X"]}/>
    <trace path={[".U60 > .imported_pcb_port_236", "net.CTRL_ADC_LEFT_Y"]}/>
    <trace path={[".U60 > .imported_pcb_port_237", "net.CTRL_ADC_RIGHT_X"]}/>
    <trace path={[".U60 > .imported_pcb_port_238", "net.CTRL_ADC_RIGHT_Y"]}/>
    <trace path={[".C600 > .imported_pcb_port_255", "net.CTRL_3V3"]}/>
    <trace path={[".C600 > .imported_pcb_port_256", "net.GND"]}/>
    <trace path={[".C601 > .imported_pcb_port_257", "net.CTRL_3V3"]}/>
    <trace path={[".C601 > .imported_pcb_port_258", "net.GND"]}/>
    <trace path={[".C602 > .imported_pcb_port_259", "net.CTRL_3V3"]}/>
    <trace path={[".C602 > .imported_pcb_port_260", "net.GND"]}/>
    <trace path={[".C603 > .imported_pcb_port_261", "net.CTRL_3V3"]}/>
    <trace path={[".C603 > .imported_pcb_port_262", "net.GND"]}/>
    <trace path={[".C604 > .imported_pcb_port_263", "net.CTRL_3V3"]}/>
    <trace path={[".C604 > .imported_pcb_port_264", "net.GND"]}/>
    <trace path={[".C605 > .imported_pcb_port_265", "net.CTRL_3V3"]}/>
    <trace path={[".C605 > .imported_pcb_port_266", "net.GND"]}/>
    <trace path={[".C606 > .imported_pcb_port_267", "net.CTRL_3V3"]}/>
    <trace path={[".C606 > .imported_pcb_port_268", "net.GND"]}/>
    <trace path={[".C607 > .imported_pcb_port_269", "net.CTRL_3V3"]}/>
    <trace path={[".C607 > .imported_pcb_port_270", "net.GND"]}/>
    <trace path={[".C608 > .imported_pcb_port_271", "net.CTRL_CORE_1V1"]}/>
    <trace path={[".C608 > .imported_pcb_port_272", "net.GND"]}/>
    <trace path={[".C609 > .imported_pcb_port_273", "net.CTRL_CORE_1V1"]}/>
    <trace path={[".C609 > .imported_pcb_port_274", "net.GND"]}/>
    <trace path={[".C610 > .imported_pcb_port_275", "net.CTRL_3V3"]}/>
    <trace path={[".C610 > .imported_pcb_port_276", "net.GND"]}/>
    <trace path={[".C611 > .imported_pcb_port_277", "net.CTRL_CORE_1V1"]}/>
    <trace path={[".C611 > .imported_pcb_port_278", "net.GND"]}/>
    <trace path={[".U62 > .imported_pcb_port_279", "net.CTRL_SYS_5V"]}/>
    <trace path={[".U62 > .imported_pcb_port_280", "net.GND"]}/>
    <trace path={[".U62 > .imported_pcb_port_281", "net.CTRL_SYS_5V"]}/>
    <trace path={[".U62 > .imported_pcb_port_283", "net.CTRL_3V3"]}/>
    <trace path={[".R600 > .imported_pcb_port_284", "net.CTRL_USB_N"]}/>
    <trace path={[".R600 > .imported_pcb_port_285", "net.CTRL_SWITCH_USB_N"]}/>
    <trace path={[".R601 > .imported_pcb_port_286", "net.CTRL_USB_P"]}/>
    <trace path={[".R601 > .imported_pcb_port_287", "net.CTRL_SWITCH_USB_P"]}/>
    <trace path={[".R602 > .imported_pcb_port_288", "net.CTRL_XOUT"]}/>
    <trace path={[".R602 > .imported_pcb_port_289", "net.CTRL_XTAL_OUT"]}/>
    <trace path={[".R603 > .imported_pcb_port_290", "net.CTRL_3V3"]}/>
    <trace path={[".R603 > .imported_pcb_port_291", "net.CTRL_RUN"]}/>
    <trace path={[".R604 > .imported_pcb_port_292", "net.CTRL_3V3"]}/>
    <trace path={[".R604 > .imported_pcb_port_293", "net.CTRL_QSPI_CSN"]}/>
    <trace path={[".R605 > .imported_pcb_port_294", "net.CTRL_QSPI_CSN"]}/>
    <trace path={[".R605 > .imported_pcb_port_295", "net.CTRL_BOOT_BUTTON"]}/>
    <trace path={[".R606 > .imported_pcb_port_296", "net.CTRL_3V3"]}/>
    <trace path={[".R606 > .imported_pcb_port_297", "net.CTRL_QSPI_SD2"]}/>
    <trace path={[".R607 > .imported_pcb_port_298", "net.CTRL_3V3"]}/>
    <trace path={[".R607 > .imported_pcb_port_299", "net.CTRL_QSPI_SD3"]}/>
    <trace path={[".C615 > .imported_pcb_port_300", "net.CTRL_SYS_5V"]}/>
    <trace path={[".C615 > .imported_pcb_port_301", "net.GND"]}/>
    <trace path={[".C616 > .imported_pcb_port_302", "net.CTRL_3V3"]}/>
    <trace path={[".C616 > .imported_pcb_port_303", "net.GND"]}/>
    <trace path={[".SW60 > .imported_pcb_port_304", "net.CTRL_RUN"]}/>
    <trace path={[".SW60 > .imported_pcb_port_305", "net.CTRL_RUN"]}/>
    <trace path={[".SW60 > .imported_pcb_port_306", "net.GND"]}/>
    <trace path={[".SW60 > .imported_pcb_port_307", "net.GND"]}/>
    <trace path={[".SW61 > .imported_pcb_port_308", "net.CTRL_BOOT_BUTTON"]}/>
    <trace path={[".SW61 > .imported_pcb_port_309", "net.CTRL_BOOT_BUTTON"]}/>
    <trace path={[".SW61 > .imported_pcb_port_310", "net.GND"]}/>
    <trace path={[".SW61 > .imported_pcb_port_311", "net.GND"]}/>
    <trace path={[".U70 > .imported_pcb_port_312", "net.GND"]}/>
    <trace path={[".U70 > .imported_pcb_port_313", "net.USB_PORT3_VBUS"]}/>
    <trace path={[".U70 > .imported_pcb_port_314", "net.AUDIO_USB_N"]}/>
    <trace path={[".U70 > .imported_pcb_port_315", "net.AUDIO_USB_P"]}/>
    <trace path={[".U70 > .imported_pcb_port_316", "net.AUDIO_VDD"]}/>
    <trace path={[".U70 > .imported_pcb_port_317", "net.GND"]}/>
    <trace path={[".U70 > .imported_pcb_port_318", "net.AUDIO_XTO"]}/>
    <trace path={[".U70 > .imported_pcb_port_319", "net.AUDIO_XTI"]}/>
    <trace path={[".U70 > .imported_pcb_port_320", "net.AUDIO_FL"]}/>
    <trace path={[".U70 > .imported_pcb_port_321", "net.AUDIO_FR"]}/>
    <trace path={[".U70 > .imported_pcb_port_322", "net.AUDIO_VCOM1"]}/>
    <trace path={[".U70 > .imported_pcb_port_323", "net.AUDIO_VCOM2"]}/>
    <trace path={[".U70 > .imported_pcb_port_324", "net.GND"]}/>
    <trace path={[".U70 > .imported_pcb_port_326", "net.AUDIO_VCCA"]}/>
    <trace path={[".U70 > .imported_pcb_port_327", "net.AUDIO_MIC_AC"]}/>
    <trace path={[".U70 > .imported_pcb_port_328", "net.AUDIO_MBIAS"]}/>
    <trace path={[".U70 > .imported_pcb_port_329", "net.AUDIO_DAC_L"]}/>
    <trace path={[".U70 > .imported_pcb_port_330", "net.AUDIO_VCCL"]}/>
    <trace path={[".U70 > .imported_pcb_port_331", "net.GND"]}/>
    <trace path={[".U70 > .imported_pcb_port_332", "net.AUDIO_VCCR"]}/>
    <trace path={[".U70 > .imported_pcb_port_333", "net.AUDIO_DAC_R"]}/>
    <trace path={[".U70 > .imported_pcb_port_334", "net.AUDIO_VCCP"]}/>
    <trace path={[".U70 > .imported_pcb_port_335", "net.AUDIO_VCCP"]}/>
    <trace path={[".U70 > .imported_pcb_port_336", "net.GND"]}/>
    <trace path={[".U70 > .imported_pcb_port_337", "net.AUDIO_VCCP"]}/>
    <trace path={[".U70 > .imported_pcb_port_338", "net.AUDIO_VCCP"]}/>
    <trace path={[".U70 > .imported_pcb_port_339", "net.GND"]}/>
    <trace path={[".U70 > .imported_pcb_port_340", "net.AUDIO_ACTIVE"]}/>
    <trace path={[".U70 > .imported_pcb_port_341", "net.AUDIO_MIC_MUTE"]}/>
    <trace path={[".U70 > .imported_pcb_port_342", "net.AUDIO_RECORD_N"]}/>
    <trace path={[".U70 > .imported_pcb_port_343", "net.AUDIO_PLAY_N"]}/>
    <trace path={[".U71 > .imported_pcb_port_344", "net.GND"]}/>
    <trace path={[".U71 > .imported_pcb_port_345", "net.SPEAKER_L_P"]}/>
    <trace path={[".U71 > .imported_pcb_port_346", "net.SYS_5V"]}/>
    <trace path={[".U71 > .imported_pcb_port_347", "net.GND"]}/>
    <trace path={[".U71 > .imported_pcb_port_348", "net.SPEAKER_L_N"]}/>
    <trace path={[".U71 > .imported_pcb_port_350", "net.AUDIO_AMP_ENABLE"]}/>
    <trace path={[".U71 > .imported_pcb_port_351", "net.AUDIO_AMP_ENABLE"]}/>
    <trace path={[".U71 > .imported_pcb_port_352", "net.SYS_5V"]}/>
    <trace path={[".U71 > .imported_pcb_port_354", "net.SPEAKER_R_N"]}/>
    <trace path={[".U71 > .imported_pcb_port_355", "net.GND"]}/>
    <trace path={[".U71 > .imported_pcb_port_356", "net.SYS_5V"]}/>
    <trace path={[".U71 > .imported_pcb_port_357", "net.SPEAKER_R_P"]}/>
    <trace path={[".U71 > .imported_pcb_port_358", "net.GND"]}/>
    <trace path={[".U71 > .imported_pcb_port_359", "net.AUDIO_AMP_R_P"]}/>
    <trace path={[".U71 > .imported_pcb_port_360", "net.AUDIO_AMP_R_N"]}/>
    <trace path={[".U71 > .imported_pcb_port_361", "net.GND"]}/>
    <trace path={[".U71 > .imported_pcb_port_362", "net.AUDIO_AMP_L_N"]}/>
    <trace path={[".U71 > .imported_pcb_port_363", "net.AUDIO_AMP_L_P"]}/>
    <trace path={[".U71 > .imported_pcb_port_364", "net.GND"]}/>
    <trace path={[".C700 > .imported_pcb_port_365", "net.AUDIO_VDD"]}/>
    <trace path={[".C700 > .imported_pcb_port_366", "net.GND"]}/>
    <trace path={[".C701 > .imported_pcb_port_367", "net.AUDIO_VCCA"]}/>
    <trace path={[".C701 > .imported_pcb_port_368", "net.GND"]}/>
    <trace path={[".C702 > .imported_pcb_port_369", "net.AUDIO_VCCL"]}/>
    <trace path={[".C702 > .imported_pcb_port_370", "net.GND"]}/>
    <trace path={[".C703 > .imported_pcb_port_371", "net.AUDIO_VCCR"]}/>
    <trace path={[".C703 > .imported_pcb_port_372", "net.GND"]}/>
    <trace path={[".C704 > .imported_pcb_port_373", "net.AUDIO_VCCP"]}/>
    <trace path={[".C704 > .imported_pcb_port_374", "net.GND"]}/>
    <trace path={[".C705 > .imported_pcb_port_375", "net.USB_PORT3_VBUS"]}/>
    <trace path={[".C705 > .imported_pcb_port_376", "net.GND"]}/>
    <trace path={[".C740 > .imported_pcb_port_377", "net.AUDIO_DAC_L"]}/>
    <trace path={[".C740 > .imported_pcb_port_378", "net.AUDIO_AMP_L_N"]}/>
    <trace path={[".C741 > .imported_pcb_port_379", "net.GND"]}/>
    <trace path={[".C741 > .imported_pcb_port_380", "net.AUDIO_AMP_L_P"]}/>
    <trace path={[".C742 > .imported_pcb_port_381", "net.AUDIO_DAC_R"]}/>
    <trace path={[".C742 > .imported_pcb_port_382", "net.AUDIO_AMP_R_N"]}/>
    <trace path={[".C743 > .imported_pcb_port_383", "net.GND"]}/>
    <trace path={[".C743 > .imported_pcb_port_384", "net.AUDIO_AMP_R_P"]}/>
    <trace path={[".C744 > .imported_pcb_port_385", "net.SYS_5V"]}/>
    <trace path={[".C744 > .imported_pcb_port_386", "net.GND"]}/>
    <trace path={[".C745 > .imported_pcb_port_387", "net.SYS_5V"]}/>
    <trace path={[".C745 > .imported_pcb_port_388", "net.GND"]}/>
    <trace path={[".C746 > .imported_pcb_port_389", "net.SYS_5V"]}/>
    <trace path={[".C746 > .imported_pcb_port_390", "net.GND"]}/>
    <trace path={[".C747 > .imported_pcb_port_391", "net.SYS_5V"]}/>
    <trace path={[".C747 > .imported_pcb_port_392", "net.GND"]}/>
    <trace path={[".R740 > .imported_pcb_port_393", "net.AUDIO_AMP_ENABLE"]}/>
    <trace path={[".R740 > .imported_pcb_port_394", "net.GND"]}/>
    <trace path={[".C706 > .imported_pcb_port_395", "net.AUDIO_VCOM1"]}/>
    <trace path={[".C706 > .imported_pcb_port_396", "net.GND"]}/>
    <trace path={[".C707 > .imported_pcb_port_397", "net.AUDIO_VCOM2"]}/>
    <trace path={[".C707 > .imported_pcb_port_398", "net.GND"]}/>
    <trace path={[".C708 > .imported_pcb_port_399", "net.AUDIO_FL"]}/>
    <trace path={[".C708 > .imported_pcb_port_400", "net.GND"]}/>
    <trace path={[".C709 > .imported_pcb_port_401", "net.AUDIO_FR"]}/>
    <trace path={[".C709 > .imported_pcb_port_402", "net.GND"]}/>
    <trace path={[".R700 > .imported_pcb_port_403", "net.USB_PORT3_N"]}/>
    <trace path={[".R700 > .imported_pcb_port_404", "net.AUDIO_USB_N"]}/>
    <trace path={[".R701 > .imported_pcb_port_405", "net.USB_PORT3_P"]}/>
    <trace path={[".R701 > .imported_pcb_port_406", "net.AUDIO_USB_P"]}/>
    <trace path={[".R702 > .imported_pcb_port_407", "net.AUDIO_VDD"]}/>
    <trace path={[".R702 > .imported_pcb_port_408", "net.USB_PORT3_P"]}/>
    <trace path={[".R703 > .imported_pcb_port_409", "net.AUDIO_XTO"]}/>
    <trace path={[".R703 > .imported_pcb_port_410", "net.AUDIO_XTI"]}/>
    <trace path={[".R704 > .imported_pcb_port_411", "net.AUDIO_MIC_MUTE"]}/>
    <trace path={[".R704 > .imported_pcb_port_412", "net.GND"]}/>
    <trace path={[".Y70 > .imported_pcb_port_413", "net.AUDIO_XTO"]}/>
    <trace path={[".Y70 > .imported_pcb_port_414", "net.AUDIO_XTI"]}/>
    <trace path={[".C710 > .imported_pcb_port_415", "net.AUDIO_XTO"]}/>
    <trace path={[".C710 > .imported_pcb_port_416", "net.GND"]}/>
    <trace path={[".C711 > .imported_pcb_port_417", "net.AUDIO_XTI"]}/>
    <trace path={[".C711 > .imported_pcb_port_418", "net.GND"]}/>
    <trace path={[".R720 > .imported_pcb_port_419", "net.AUDIO_DAC_L"]}/>
    <trace path={[".R720 > .imported_pcb_port_420", "net.GND"]}/>
    <trace path={[".R721 > .imported_pcb_port_421", "net.AUDIO_DAC_R"]}/>
    <trace path={[".R721 > .imported_pcb_port_422", "net.GND"]}/>
    <trace path={[".R722 > .imported_pcb_port_423", "net.HEADPHONE_L"]}/>
    <trace path={[".R722 > .imported_pcb_port_424", "net.GND"]}/>
    <trace path={[".R723 > .imported_pcb_port_425", "net.HEADPHONE_R"]}/>
    <trace path={[".R723 > .imported_pcb_port_426", "net.GND"]}/>
    <trace path={[".C722 > .imported_pcb_port_427", "net.AUDIO_DAC_L"]}/>
    <trace path={[".C722 > .imported_pcb_port_428", "net.AUDIO_DAMP_L"]}/>
    <trace path={[".C723 > .imported_pcb_port_429", "net.AUDIO_DAC_R"]}/>
    <trace path={[".C723 > .imported_pcb_port_430", "net.AUDIO_DAMP_R"]}/>
    <trace path={[".R724 > .imported_pcb_port_431", "net.AUDIO_DAMP_L"]}/>
    <trace path={[".R724 > .imported_pcb_port_432", "net.GND"]}/>
    <trace path={[".R725 > .imported_pcb_port_433", "net.AUDIO_DAMP_R"]}/>
    <trace path={[".R725 > .imported_pcb_port_434", "net.GND"]}/>
    <trace path={[".R730 > .imported_pcb_port_435", "net.AUDIO_MBIAS"]}/>
    <trace path={[".R730 > .imported_pcb_port_436", "net.MIC_BIASED_INPUT"]}/>
    <trace path={[".C730 > .imported_pcb_port_437", "net.MIC_BIASED_INPUT"]}/>
    <trace path={[".C730 > .imported_pcb_port_438", "net.AUDIO_MIC_AC"]}/>
    <trace path={[".C731 > .imported_pcb_port_439", "net.AUDIO_MBIAS"]}/>
    <trace path={[".C731 > .imported_pcb_port_440", "net.GND"]}/>
    <trace path={[".U72 > .imported_pcb_port_441", "net.GND"]}/>
    <trace path={[".U72 > .imported_pcb_port_442", "net.HP_R_NEG"]}/>
    <trace path={[".U72 > .imported_pcb_port_443", "net.HP_R_OUT"]}/>
    <trace path={[".U72 > .imported_pcb_port_444", "net.GND"]}/>
    <trace path={[".U72 > .imported_pcb_port_445", "net.HP_UNMUTE"]}/>
    <trace path={[".U72 > .imported_pcb_port_446", "net.HP_VSS"]}/>
    <trace path={[".U72 > .imported_pcb_port_447", "net.HP_CN"]}/>
    <trace path={[".U72 > .imported_pcb_port_448", "net.HP_CP"]}/>
    <trace path={[".U72 > .imported_pcb_port_449", "net.HP_3V3"]}/>
    <trace path={[".U72 > .imported_pcb_port_450", "net.GND"]}/>
    <trace path={[".U72 > .imported_pcb_port_452", "net.HP_L_OUT"]}/>
    <trace path={[".U72 > .imported_pcb_port_453", "net.HP_L_NEG"]}/>
    <trace path={[".U72 > .imported_pcb_port_454", "net.GND"]}/>
    <trace path={[".U73 > .imported_pcb_port_455", "net.USB_PORT3_VBUS"]}/>
    <trace path={[".U73 > .imported_pcb_port_456", "net.GND"]}/>
    <trace path={[".U73 > .imported_pcb_port_457", "net.HP_LDO_EN"]}/>
    <trace path={[".U73 > .imported_pcb_port_459", "net.HP_3V3"]}/>
    <trace path={[".C720 > .imported_pcb_port_460", "net.AUDIO_DAC_L"]}/>
    <trace path={[".C720 > .imported_pcb_port_461", "net.HP_L_AC"]}/>
    <trace path={[".C721 > .imported_pcb_port_462", "net.AUDIO_DAC_R"]}/>
    <trace path={[".C721 > .imported_pcb_port_463", "net.HP_R_AC"]}/>
    <trace path={[".R750 > .imported_pcb_port_464", "net.HP_L_AC"]}/>
    <trace path={[".R750 > .imported_pcb_port_465", "net.HP_L_NEG"]}/>
    <trace path={[".R751 > .imported_pcb_port_466", "net.HP_R_AC"]}/>
    <trace path={[".R751 > .imported_pcb_port_467", "net.HP_R_NEG"]}/>
    <trace path={[".R752 > .imported_pcb_port_468", "net.HP_L_OUT"]}/>
    <trace path={[".R752 > .imported_pcb_port_469", "net.HP_L_NEG"]}/>
    <trace path={[".R753 > .imported_pcb_port_470", "net.HP_R_OUT"]}/>
    <trace path={[".R753 > .imported_pcb_port_471", "net.HP_R_NEG"]}/>
    <trace path={[".R754 > .imported_pcb_port_472", "net.HP_L_OUT"]}/>
    <trace path={[".R754 > .imported_pcb_port_473", "net.HEADPHONE_L"]}/>
    <trace path={[".R755 > .imported_pcb_port_474", "net.HP_R_OUT"]}/>
    <trace path={[".R755 > .imported_pcb_port_475", "net.HEADPHONE_R"]}/>
    <trace path={[".R756 > .imported_pcb_port_476", "net.HP_UNMUTE"]}/>
    <trace path={[".R756 > .imported_pcb_port_477", "net.GND"]}/>
    <trace path={[".C750 > .imported_pcb_port_478", "net.HP_CP"]}/>
    <trace path={[".C750 > .imported_pcb_port_479", "net.HP_CN"]}/>
    <trace path={[".C751 > .imported_pcb_port_480", "net.HP_VSS"]}/>
    <trace path={[".C751 > .imported_pcb_port_481", "net.GND"]}/>
    <trace path={[".C752 > .imported_pcb_port_482", "net.HP_3V3"]}/>
    <trace path={[".C752 > .imported_pcb_port_483", "net.GND"]}/>
    <trace path={[".C753 > .imported_pcb_port_484", "net.USB_PORT3_VBUS"]}/>
    <trace path={[".C753 > .imported_pcb_port_485", "net.GND"]}/>
    <trace path={[".C754 > .imported_pcb_port_486", "net.HP_3V3"]}/>
    <trace path={[".C754 > .imported_pcb_port_487", "net.GND"]}/>
    <trace path={[".C755 > .imported_pcb_port_488", "net.HEADPHONE_L"]}/>
    <trace path={[".C755 > .imported_pcb_port_489", "net.GND"]}/>
    <trace path={[".C756 > .imported_pcb_port_490", "net.HEADPHONE_R"]}/>
    <trace path={[".C756 > .imported_pcb_port_491", "net.GND"]}/>
    <trace path={[".R757 > .imported_pcb_port_492", "net.AUDIO_ACTIVE"]}/>
    <trace path={[".R757 > .imported_pcb_port_493", "net.HP_LDO_EN"]}/>
    <trace path={[".R758 > .imported_pcb_port_494", "net.HP_LDO_EN"]}/>
    <trace path={[".R758 > .imported_pcb_port_495", "net.GND"]}/>
    <trace path={[".J98 > .imported_pcb_port_496", "net.LIPO_1S_POS_ISOLATED"]}/>
    <trace path={[".J98 > .imported_pcb_port_497", "net.LIPO_1S_NEG_ISOLATED"]}/>
    <trace path={[".U10 > .imported_pcb_port_516", "net.GND"]}/>
    <trace path={[".U10 > .imported_pcb_port_562", "net.GND"]}/>
    <trace path={[".U10 > .imported_pcb_port_522", "net.HUB_1V8_CORE"]}/>
    <trace path={[".U10 > .imported_pcb_port_559", "net.HUB_1V8_PLL"]}/>
    <trace path={[".U10 > .imported_pcb_port_555", "net.HUB_UPSTREAM_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_556", "net.HUB_UPSTREAM_P"]}/>
    <trace path={[".U10 > .imported_pcb_port_557", "net.HUB_XTAL2"]}/>
    <trace path={[".U10 > .imported_pcb_port_558", "net.HUB_XTAL1"]}/>
    <trace path={[".U10 > .imported_pcb_port_560", "net.HUB_RBIAS"]}/>
    <trace path={[".U10 > .imported_pcb_port_540", "net.HUB_RESET_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_541", "net.HUB_ATTACH_ENABLE"]}/>
    <trace path={[".U10 > .imported_pcb_port_502", "net.HUB_3V3"]}/>
    <trace path={[".U10 > .imported_pcb_port_507", "net.HUB_3V3"]}/>
    <trace path={[".U10 > .imported_pcb_port_521", "net.HUB_3V3"]}/>
    <trace path={[".U10 > .imported_pcb_port_543", "net.HUB_3V3"]}/>
    <trace path={[".U10 > .imported_pcb_port_549", "net.HUB_3V3"]}/>
    <trace path={[".U10 > .imported_pcb_port_554", "net.HUB_3V3"]}/>
    <trace path={[".U10 > .imported_pcb_port_561", "net.HUB_3V3"]}/>
    <trace path={[".U10 > .imported_pcb_port_498", "net.USB_PORT1_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_499", "net.USB_PORT1_P"]}/>
    <trace path={[".U10 > .imported_pcb_port_526", "net.USB_PORT1_POWER_EN"]}/>
    <trace path={[".U10 > .imported_pcb_port_525", "net.USB_PORT1_OVERCURRENT_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_500", "net.USB_PORT2_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_501", "net.USB_PORT2_P"]}/>
    <trace path={[".U10 > .imported_pcb_port_523", "net.USB_PORT2_POWER_EN"]}/>
    <trace path={[".U10 > .imported_pcb_port_524", "net.USB_PORT2_OVERCURRENT_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_503", "net.USB_PORT3_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_504", "net.USB_PORT3_P"]}/>
    <trace path={[".U10 > .imported_pcb_port_520", "net.USB_PORT3_POWER_EN"]}/>
    <trace path={[".U10 > .imported_pcb_port_519", "net.USB_PORT3_OVERCURRENT_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_505", "net.USB_PORT4_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_506", "net.USB_PORT4_P"]}/>
    <trace path={[".U10 > .imported_pcb_port_517", "net.USB_PORT4_POWER_EN"]}/>
    <trace path={[".U10 > .imported_pcb_port_518", "net.USB_PORT4_OVERCURRENT_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_508", "net.USB_PORT5_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_509", "net.USB_PORT5_P"]}/>
    <trace path={[".U10 > .imported_pcb_port_527", "net.USB_PORT5_POWER_EN"]}/>
    <trace path={[".U10 > .imported_pcb_port_532", "net.USB_PORT5_OVERCURRENT_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_550", "net.USB_PORT6_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_551", "net.USB_PORT6_P"]}/>
    <trace path={[".U10 > .imported_pcb_port_536", "net.USB_PORT6_POWER_EN"]}/>
    <trace path={[".U10 > .imported_pcb_port_535", "net.USB_PORT6_OVERCURRENT_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_552", "net.USB_PORT7_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_553", "net.USB_PORT7_P"]}/>
    <trace path={[".U10 > .imported_pcb_port_533", "net.USB_PORT7_POWER_EN"]}/>
    <trace path={[".U10 > .imported_pcb_port_534", "net.USB_PORT7_OVERCURRENT_N"]}/>
    <trace path={[".U10 > .imported_pcb_port_510", "net.HUB_STRAP_13"]}/>
    <trace path={[".U10 > .imported_pcb_port_538", "net.HUB_STRAP_41"]}/>
    <trace path={[".U10 > .imported_pcb_port_539", "net.HUB_STRAP_42"]}/>
    <trace path={[".U10 > .imported_pcb_port_548", "net.HUB_STRAP_51"]}/>
    <trace path={[".U10 > .imported_pcb_port_546", "net.HUB_STRAP_49"]}/>
    <trace path={[".U10 > .imported_pcb_port_544", "net.HUB_STRAP_47"]}/>
    <trace path={[".U10 > .imported_pcb_port_530", "net.HUB_STRAP_33"]}/>
    <trace path={[".U10 > .imported_pcb_port_528", "net.HUB_STRAP_31"]}/>
    <trace path={[".U10 > .imported_pcb_port_514", "net.HUB_STRAP_17"]}/>
    <trace path={[".U10 > .imported_pcb_port_512", "net.HUB_STRAP_15"]}/>
    <trace path={[".U10 > .imported_pcb_port_547", "net.HUB_STRAP_50"]}/>
    <trace path={[".U10 > .imported_pcb_port_545", "net.HUB_STRAP_48"]}/>
    <trace path={[".U10 > .imported_pcb_port_531", "net.HUB_STRAP_34"]}/>
    <trace path={[".U10 > .imported_pcb_port_537", "net.HUB_STRAP_40"]}/>
    <trace path={[".U10 > .imported_pcb_port_542", "net.HUB_STRAP_45"]}/>
    <trace path={[".C100 > .imported_pcb_port_563", "net.HUB_3V3"]}/>
    <trace path={[".C100 > .imported_pcb_port_564", "net.GND"]}/>
    <trace path={[".C101 > .imported_pcb_port_565", "net.HUB_3V3"]}/>
    <trace path={[".C101 > .imported_pcb_port_566", "net.GND"]}/>
    <trace path={[".C102 > .imported_pcb_port_567", "net.HUB_3V3"]}/>
    <trace path={[".C102 > .imported_pcb_port_568", "net.GND"]}/>
    <trace path={[".C103 > .imported_pcb_port_569", "net.HUB_3V3"]}/>
    <trace path={[".C103 > .imported_pcb_port_570", "net.GND"]}/>
    <trace path={[".C104 > .imported_pcb_port_571", "net.HUB_3V3"]}/>
    <trace path={[".C104 > .imported_pcb_port_572", "net.GND"]}/>
    <trace path={[".C105 > .imported_pcb_port_573", "net.HUB_3V3"]}/>
    <trace path={[".C105 > .imported_pcb_port_574", "net.GND"]}/>
    <trace path={[".C106 > .imported_pcb_port_575", "net.HUB_3V3"]}/>
    <trace path={[".C106 > .imported_pcb_port_576", "net.GND"]}/>
    <trace path={[".C107 > .imported_pcb_port_577", "net.HUB_1V8_CORE"]}/>
    <trace path={[".C107 > .imported_pcb_port_578", "net.GND"]}/>
    <trace path={[".C108 > .imported_pcb_port_579", "net.HUB_1V8_PLL"]}/>
    <trace path={[".C108 > .imported_pcb_port_580", "net.GND"]}/>
    <trace path={[".C109 > .imported_pcb_port_581", "net.HUB_3V3"]}/>
    <trace path={[".C109 > .imported_pcb_port_582", "net.GND"]}/>
    <trace path={[".R100 > .imported_pcb_port_583", "net.HUB_RBIAS"]}/>
    <trace path={[".R100 > .imported_pcb_port_584", "net.GND"]}/>
    <trace path={[".R101 > .imported_pcb_port_585", "net.HUB_3V3"]}/>
    <trace path={[".R101 > .imported_pcb_port_586", "net.HUB_RESET_N"]}/>
    <trace path={[".R110 > .imported_pcb_port_587", "net.HUB_STRAP_13"]}/>
    <trace path={[".R110 > .imported_pcb_port_588", "net.GND"]}/>
    <trace path={[".R111 > .imported_pcb_port_589", "net.HUB_STRAP_41"]}/>
    <trace path={[".R111 > .imported_pcb_port_590", "net.GND"]}/>
    <trace path={[".R112 > .imported_pcb_port_591", "net.HUB_STRAP_42"]}/>
    <trace path={[".R112 > .imported_pcb_port_592", "net.GND"]}/>
    <trace path={[".R113 > .imported_pcb_port_593", "net.HUB_STRAP_51"]}/>
    <trace path={[".R113 > .imported_pcb_port_594", "net.GND"]}/>
    <trace path={[".R114 > .imported_pcb_port_595", "net.HUB_STRAP_49"]}/>
    <trace path={[".R114 > .imported_pcb_port_596", "net.GND"]}/>
    <trace path={[".R115 > .imported_pcb_port_597", "net.HUB_STRAP_47"]}/>
    <trace path={[".R115 > .imported_pcb_port_598", "net.GND"]}/>
    <trace path={[".R116 > .imported_pcb_port_599", "net.HUB_STRAP_33"]}/>
    <trace path={[".R116 > .imported_pcb_port_600", "net.GND"]}/>
    <trace path={[".R117 > .imported_pcb_port_601", "net.HUB_STRAP_31"]}/>
    <trace path={[".R117 > .imported_pcb_port_602", "net.GND"]}/>
    <trace path={[".R118 > .imported_pcb_port_603", "net.HUB_STRAP_17"]}/>
    <trace path={[".R118 > .imported_pcb_port_604", "net.GND"]}/>
    <trace path={[".R119 > .imported_pcb_port_605", "net.HUB_STRAP_15"]}/>
    <trace path={[".R119 > .imported_pcb_port_606", "net.GND"]}/>
    <trace path={[".R120 > .imported_pcb_port_607", "net.HUB_STRAP_50"]}/>
    <trace path={[".R120 > .imported_pcb_port_608", "net.GND"]}/>
    <trace path={[".R121 > .imported_pcb_port_609", "net.HUB_STRAP_48"]}/>
    <trace path={[".R121 > .imported_pcb_port_610", "net.GND"]}/>
    <trace path={[".R122 > .imported_pcb_port_611", "net.HUB_STRAP_34"]}/>
    <trace path={[".R122 > .imported_pcb_port_612", "net.GND"]}/>
    <trace path={[".R123 > .imported_pcb_port_613", "net.HUB_STRAP_40"]}/>
    <trace path={[".R123 > .imported_pcb_port_614", "net.HUB_3V3"]}/>
    <trace path={[".R124 > .imported_pcb_port_615", "net.HUB_STRAP_45"]}/>
    <trace path={[".R124 > .imported_pcb_port_616", "net.HUB_3V3"]}/>
    <trace path={[".Y10 > .imported_pcb_port_617", "net.HUB_XTAL1"]}/>
    <trace path={[".Y10 > .imported_pcb_port_619", "net.HUB_XTAL2"]}/>
    <trace path={[".Y10 > .imported_pcb_port_618", "net.GND"]}/>
    <trace path={[".Y10 > .imported_pcb_port_620", "net.GND"]}/>
    <trace path={[".C110 > .imported_pcb_port_621", "net.HUB_XTAL1"]}/>
    <trace path={[".C110 > .imported_pcb_port_622", "net.GND"]}/>
    <trace path={[".C111 > .imported_pcb_port_623", "net.HUB_XTAL2"]}/>
    <trace path={[".C111 > .imported_pcb_port_624", "net.GND"]}/>
    <trace path={[".U50 > .imported_pcb_port_625", "net.HUB_UPSTREAM_P"]}/>
    <trace path={[".U50 > .imported_pcb_port_626", "net.HUB_UPSTREAM_N"]}/>
    <trace path={[".U50 > .imported_pcb_port_627", "net.RECOVERY_USB_P"]}/>
    <trace path={[".U50 > .imported_pcb_port_628", "net.RECOVERY_USB_N"]}/>
    <trace path={[".U50 > .imported_pcb_port_629", "net.GND"]}/>
    <trace path={[".U50 > .imported_pcb_port_630", "net.USB_MUX_OE_N"]}/>
    <trace path={[".U50 > .imported_pcb_port_631", "net.USB_HOST_N"]}/>
    <trace path={[".U50 > .imported_pcb_port_632", "net.USB_HOST_P"]}/>
    <trace path={[".U50 > .imported_pcb_port_633", "net.USB_MUX_SELECT_RECOVERY"]}/>
    <trace path={[".U50 > .imported_pcb_port_634", "net.MODULE_3V3"]}/>
    <trace path={[".C500 > .imported_pcb_port_635", "net.MODULE_3V3"]}/>
    <trace path={[".C500 > .imported_pcb_port_636", "net.GND"]}/>
    <trace path={[".R500 > .imported_pcb_port_637", "net.MODULE_3V3"]}/>
    <trace path={[".R500 > .imported_pcb_port_638", "net.USB_MUX_OE_N"]}/>
    <trace path={[".R501 > .imported_pcb_port_639", "net.USB_MUX_SELECT_RECOVERY"]}/>
    <trace path={[".R501 > .imported_pcb_port_640", "net.GND"]}/>
    <trace path={[".U15 > .imported_pcb_port_641", "net.GND"]}/>
    <trace path={[".U15 > .imported_pcb_port_642", "net.SYS_5V"]}/>
    <trace path={[".U15 > .imported_pcb_port_643", "net.HUB_SUPPLY_EN"]}/>
    <trace path={[".U15 > .imported_pcb_port_644", "net.GND"]}/>
    <trace path={[".U15 > .imported_pcb_port_645", "net.GND"]}/>
    <trace path={[".U15 > .imported_pcb_port_646", "net.HUB_3V3"]}/>
    <trace path={[".U15 > .imported_pcb_port_647", "net.HUB_BUCK_SW"]}/>
    <trace path={[".U15 > .imported_pcb_port_648", "net.HUB_POWER_GOOD"]}/>
    <trace path={[".U15 > .imported_pcb_port_649", "net.GND"]}/>
    <trace path={[".L15 > .imported_pcb_port_650", "net.HUB_BUCK_SW"]}/>
    <trace path={[".L15 > .imported_pcb_port_651", "net.HUB_3V3"]}/>
    <trace path={[".C150 > .imported_pcb_port_652", "net.SYS_5V"]}/>
    <trace path={[".C150 > .imported_pcb_port_653", "net.GND"]}/>
    <trace path={[".C151 > .imported_pcb_port_654", "net.SYS_5V"]}/>
    <trace path={[".C151 > .imported_pcb_port_655", "net.GND"]}/>
    <trace path={[".C152 > .imported_pcb_port_656", "net.HUB_3V3"]}/>
    <trace path={[".C152 > .imported_pcb_port_657", "net.GND"]}/>
    <trace path={[".R150 > .imported_pcb_port_658", "net.HUB_SUPPLY_EN"]}/>
    <trace path={[".R150 > .imported_pcb_port_659", "net.GND"]}/>
    <trace path={[".R151 > .imported_pcb_port_660", "net.HUB_POWER_GOOD"]}/>
    <trace path={[".R151 > .imported_pcb_port_661", "net.HUB_3V3"]}/>
    <trace path={[".U20 > .imported_pcb_port_662", "net.GND"]}/>
    <trace path={[".U20 > .imported_pcb_port_666", "net.GND"]}/>
    <trace path={[".U20 > .imported_pcb_port_663", "net.SYS_5V"]}/>
    <trace path={[".U20 > .imported_pcb_port_667", "net.SYS_5V"]}/>
    <trace path={[".U20 > .imported_pcb_port_664", "net.USB_PORT1_POWER_EN"]}/>
    <trace path={[".U20 > .imported_pcb_port_676", "net.USB_PORT1_VBUS"]}/>
    <trace path={[".U20 > .imported_pcb_port_677", "net.USB_PORT1_OVERCURRENT_N"]}/>
    <trace path={[".U20 > .imported_pcb_port_665", "net.USB_PORT2_POWER_EN"]}/>
    <trace path={[".U20 > .imported_pcb_port_675", "net.USB_PORT2_VBUS"]}/>
    <trace path={[".U20 > .imported_pcb_port_674", "net.USB_PORT2_OVERCURRENT_N"]}/>
    <trace path={[".U20 > .imported_pcb_port_668", "net.USB_PORT3_POWER_EN"]}/>
    <trace path={[".U20 > .imported_pcb_port_672", "net.USB_PORT3_VBUS"]}/>
    <trace path={[".U20 > .imported_pcb_port_673", "net.USB_PORT3_OVERCURRENT_N"]}/>
    <trace path={[".U20 > .imported_pcb_port_669", "net.USB_PORT4_POWER_EN"]}/>
    <trace path={[".U20 > .imported_pcb_port_671", "net.USB_PORT4_VBUS"]}/>
    <trace path={[".U20 > .imported_pcb_port_670", "net.USB_PORT4_OVERCURRENT_N"]}/>
    <trace path={[".U21 > .imported_pcb_port_678", "net.GND"]}/>
    <trace path={[".U21 > .imported_pcb_port_682", "net.GND"]}/>
    <trace path={[".U21 > .imported_pcb_port_679", "net.SYS_5V"]}/>
    <trace path={[".U21 > .imported_pcb_port_683", "net.SYS_5V"]}/>
    <trace path={[".U21 > .imported_pcb_port_680", "net.USB_PORT5_POWER_EN"]}/>
    <trace path={[".U21 > .imported_pcb_port_692", "net.USB_PORT5_VBUS"]}/>
    <trace path={[".U21 > .imported_pcb_port_693", "net.USB_PORT5_OVERCURRENT_N"]}/>
    <trace path={[".U21 > .imported_pcb_port_681", "net.USB_PORT6_POWER_EN"]}/>
    <trace path={[".U21 > .imported_pcb_port_691", "net.USB_PORT6_VBUS"]}/>
    <trace path={[".U21 > .imported_pcb_port_690", "net.USB_PORT6_OVERCURRENT_N"]}/>
    <trace path={[".U21 > .imported_pcb_port_684", "net.USB_PORT7_POWER_EN"]}/>
    <trace path={[".U21 > .imported_pcb_port_688", "net.USB_PORT7_VBUS"]}/>
    <trace path={[".U21 > .imported_pcb_port_689", "net.USB_PORT7_OVERCURRENT_N"]}/>
    <trace path={[".U21 > .imported_pcb_port_685", "net.GND"]}/>
    <trace path={[".C200 > .imported_pcb_port_694", "net.SYS_5V"]}/>
    <trace path={[".C200 > .imported_pcb_port_695", "net.GND"]}/>
    <trace path={[".C201 > .imported_pcb_port_696", "net.SYS_5V"]}/>
    <trace path={[".C201 > .imported_pcb_port_697", "net.GND"]}/>
    <trace path={[".C202 > .imported_pcb_port_698", "net.SYS_5V"]}/>
    <trace path={[".C202 > .imported_pcb_port_699", "net.GND"]}/>
    <trace path={[".C203 > .imported_pcb_port_700", "net.SYS_5V"]}/>
    <trace path={[".C203 > .imported_pcb_port_701", "net.GND"]}/>
    <trace path={[".R200 > .imported_pcb_port_702", "net.USB_PORT1_POWER_EN"]}/>
    <trace path={[".R200 > .imported_pcb_port_703", "net.GND"]}/>
    <trace path={[".R210 > .imported_pcb_port_704", "net.USB_PORT1_OVERCURRENT_N"]}/>
    <trace path={[".R210 > .imported_pcb_port_705", "net.HUB_3V3"]}/>
    <trace path={[".C210 > .imported_pcb_port_706", "net.USB_PORT1_VBUS"]}/>
    <trace path={[".C210 > .imported_pcb_port_707", "net.GND"]}/>
    <trace path={[".R201 > .imported_pcb_port_708", "net.USB_PORT2_POWER_EN"]}/>
    <trace path={[".R201 > .imported_pcb_port_709", "net.GND"]}/>
    <trace path={[".R211 > .imported_pcb_port_710", "net.USB_PORT2_OVERCURRENT_N"]}/>
    <trace path={[".R211 > .imported_pcb_port_711", "net.HUB_3V3"]}/>
    <trace path={[".C211 > .imported_pcb_port_712", "net.USB_PORT2_VBUS"]}/>
    <trace path={[".C211 > .imported_pcb_port_713", "net.GND"]}/>
    <trace path={[".R202 > .imported_pcb_port_714", "net.USB_PORT3_POWER_EN"]}/>
    <trace path={[".R202 > .imported_pcb_port_715", "net.GND"]}/>
    <trace path={[".R212 > .imported_pcb_port_716", "net.USB_PORT3_OVERCURRENT_N"]}/>
    <trace path={[".R212 > .imported_pcb_port_717", "net.HUB_3V3"]}/>
    <trace path={[".C212 > .imported_pcb_port_718", "net.USB_PORT3_VBUS"]}/>
    <trace path={[".C212 > .imported_pcb_port_719", "net.GND"]}/>
    <trace path={[".R203 > .imported_pcb_port_720", "net.USB_PORT4_POWER_EN"]}/>
    <trace path={[".R203 > .imported_pcb_port_721", "net.GND"]}/>
    <trace path={[".R213 > .imported_pcb_port_722", "net.USB_PORT4_OVERCURRENT_N"]}/>
    <trace path={[".R213 > .imported_pcb_port_723", "net.HUB_3V3"]}/>
    <trace path={[".C213 > .imported_pcb_port_724", "net.USB_PORT4_VBUS"]}/>
    <trace path={[".C213 > .imported_pcb_port_725", "net.GND"]}/>
    <trace path={[".R204 > .imported_pcb_port_726", "net.USB_PORT5_POWER_EN"]}/>
    <trace path={[".R204 > .imported_pcb_port_727", "net.GND"]}/>
    <trace path={[".R214 > .imported_pcb_port_728", "net.USB_PORT5_OVERCURRENT_N"]}/>
    <trace path={[".R214 > .imported_pcb_port_729", "net.HUB_3V3"]}/>
    <trace path={[".C214 > .imported_pcb_port_730", "net.USB_PORT5_VBUS"]}/>
    <trace path={[".C214 > .imported_pcb_port_731", "net.GND"]}/>
    <trace path={[".R205 > .imported_pcb_port_732", "net.USB_PORT6_POWER_EN"]}/>
    <trace path={[".R205 > .imported_pcb_port_733", "net.GND"]}/>
    <trace path={[".R215 > .imported_pcb_port_734", "net.USB_PORT6_OVERCURRENT_N"]}/>
    <trace path={[".R215 > .imported_pcb_port_735", "net.HUB_3V3"]}/>
    <trace path={[".C215 > .imported_pcb_port_736", "net.USB_PORT6_VBUS"]}/>
    <trace path={[".C215 > .imported_pcb_port_737", "net.GND"]}/>
    <trace path={[".R206 > .imported_pcb_port_738", "net.USB_PORT7_POWER_EN"]}/>
    <trace path={[".R206 > .imported_pcb_port_739", "net.GND"]}/>
    <trace path={[".R216 > .imported_pcb_port_740", "net.USB_PORT7_OVERCURRENT_N"]}/>
    <trace path={[".R216 > .imported_pcb_port_741", "net.HUB_3V3"]}/>
    <trace path={[".C216 > .imported_pcb_port_742", "net.USB_PORT7_VBUS"]}/>
    <trace path={[".C216 > .imported_pcb_port_743", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_744", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_745", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_750", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_751", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_756", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_757", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_765", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_766", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_775", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_776", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_785", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_786", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_795", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_796", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_802", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_803", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_808", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_809", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_814", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_817", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_820", "net.MODULE_5V"]}/>
    <trace path={[".J1 > .imported_pcb_port_821", "net.MODULE_3V3"]}/>
    <trace path={[".J1 > .imported_pcb_port_822", "net.MODULE_5V"]}/>
    <trace path={[".J1 > .imported_pcb_port_823", "net.DISPLAY_I2C_SCL"]}/>
    <trace path={[".J1 > .imported_pcb_port_824", "net.MODULE_5V"]}/>
    <trace path={[".J1 > .imported_pcb_port_825", "net.DISPLAY_I2C_SDA"]}/>
    <trace path={[".J1 > .imported_pcb_port_826", "net.MODULE_5V"]}/>
    <trace path={[".J1 > .imported_pcb_port_827", "net.MODULE_3V3"]}/>
    <trace path={[".J1 > .imported_pcb_port_828", "net.MODULE_5V"]}/>
    <trace path={[".J1 > .imported_pcb_port_829", "net.MODULE_3V3"]}/>
    <trace path={[".J1 > .imported_pcb_port_830", "net.MODULE_5V"]}/>
    <trace path={[".J1 > .imported_pcb_port_836", "net.RECOVERY_GROUND_ONLY"]}/>
    <trace path={[".J1 > .imported_pcb_port_841", "net.GND"]}/>
    <trace path={[".J1 > .imported_pcb_port_842", "net.GLOBAL_EN_OPEN_DRAIN"]}/>
    <trace path={[".J2 > .imported_pcb_port_844", "net.USB_HOST_ID"]}/>
    <trace path={[".J2 > .imported_pcb_port_845", "net.PCIE_CLKREQ_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_846", "net.USB_HOST_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_848", "net.USB_HOST_P"]}/>
    <trace path={[".J2 > .imported_pcb_port_850", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_851", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_852", "net.PCIE_PERST_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_853", "net.PCIE_REFCLK_P"]}/>
    <trace path={[".J2 > .imported_pcb_port_855", "net.PCIE_REFCLK_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_856", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_857", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_859", "net.PCIE_HOST_RX_P"]}/>
    <trace path={[".J2 > .imported_pcb_port_861", "net.PCIE_HOST_RX_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_862", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_863", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_865", "net.PCIE_HOST_TX_P"]}/>
    <trace path={[".J2 > .imported_pcb_port_867", "net.PCIE_HOST_TX_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_868", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_869", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_874", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_875", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_880", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_881", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_887", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_893", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_894", "net.HDMI_CEC"]}/>
    <trace path={[".J2 > .imported_pcb_port_896", "net.HDMI_HPD"]}/>
    <trace path={[".J2 > .imported_pcb_port_898", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_899", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_904", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_905", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_910", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_911", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_913", "net.HDMI_D2_P"]}/>
    <trace path={[".J2 > .imported_pcb_port_915", "net.HDMI_D2_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_916", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_917", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_918", "net.DSI1_D0_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_919", "net.HDMI_D1_P"]}/>
    <trace path={[".J2 > .imported_pcb_port_920", "net.DSI1_D0_P"]}/>
    <trace path={[".J2 > .imported_pcb_port_921", "net.HDMI_D1_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_922", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_923", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_924", "net.DSI1_D1_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_925", "net.HDMI_D0_P"]}/>
    <trace path={[".J2 > .imported_pcb_port_926", "net.DSI1_D1_P"]}/>
    <trace path={[".J2 > .imported_pcb_port_927", "net.HDMI_D0_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_928", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_929", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_930", "net.DSI1_CLK_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_931", "net.HDMI_CLK_P"]}/>
    <trace path={[".J2 > .imported_pcb_port_932", "net.DSI1_CLK_P"]}/>
    <trace path={[".J2 > .imported_pcb_port_933", "net.HDMI_CLK_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_934", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_935", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_936", "net.DSI1_D2_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_937", "net.DSI1_D3_N"]}/>
    <trace path={[".J2 > .imported_pcb_port_938", "net.DSI1_D2_P"]}/>
    <trace path={[".J2 > .imported_pcb_port_939", "net.DSI1_D3_P"]}/>
    <trace path={[".J2 > .imported_pcb_port_940", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_941", "net.GND"]}/>
    <trace path={[".J2 > .imported_pcb_port_942", "net.HDMI_DDC_SDA"]}/>
    <trace path={[".J2 > .imported_pcb_port_943", "net.HDMI_DDC_SCL"]}/>
    <trace path={[".C1100 > .imported_pcb_port_944", "net.GND"]}/>
    <trace path={[".C1100 > .imported_pcb_port_945", "net.SYS_5V"]}/>
    <trace path={[".C1101 > .imported_pcb_port_946", "net.GND"]}/>
    <trace path={[".C1101 > .imported_pcb_port_947", "net.CTRL_SYS_5V"]}/>
    <trace path={[".C1103 > .imported_pcb_port_948", "net.GND"]}/>
    <trace path={[".C1103 > .imported_pcb_port_949", "net.CTRL_3V3"]}/>
    <trace path={[".C1104 > .imported_pcb_port_950", "net.GND"]}/>
    <trace path={[".C1104 > .imported_pcb_port_951", "net.CTRL_3V3"]}/>
    <trace path={[".C612 > .imported_pcb_port_952", "net.GND"]}/>
    <trace path={[".C612 > .imported_pcb_port_953", "net.CTRL_3V3"]}/>
    <trace path={[".C613 > .imported_pcb_port_954", "net.GND"]}/>
    <trace path={[".C613 > .imported_pcb_port_955", "net.CTRL_XIN"]}/>
    <trace path={[".C614 > .imported_pcb_port_956", "net.GND"]}/>
    <trace path={[".C614 > .imported_pcb_port_957", "net.CTRL_XTAL_OUT"]}/>
    <trace path={[".C620 > .imported_pcb_port_958", "net.GND"]}/>
    <trace path={[".C620 > .imported_pcb_port_959", "net.CTRL_ADC_LEFT_X"]}/>
    <trace path={[".C621 > .imported_pcb_port_960", "net.GND"]}/>
    <trace path={[".C621 > .imported_pcb_port_961", "net.CTRL_ADC_LEFT_Y"]}/>
    <trace path={[".C622 > .imported_pcb_port_962", "net.GND"]}/>
    <trace path={[".C622 > .imported_pcb_port_963", "net.CTRL_ADC_RIGHT_X"]}/>
    <trace path={[".C623 > .imported_pcb_port_964", "net.GND"]}/>
    <trace path={[".C623 > .imported_pcb_port_965", "net.CTRL_ADC_RIGHT_Y"]}/>
    <trace path={[".C624 > .imported_pcb_port_966", "net.GND"]}/>
    <trace path={[".C624 > .imported_pcb_port_967", "net.CTRL_3V3"]}/>
    <trace path={[".C625 > .imported_pcb_port_968", "net.GND"]}/>
    <trace path={[".C625 > .imported_pcb_port_969", "net.CTRL_3V3"]}/>
    <trace path={[".C630 > .imported_pcb_port_970", "net.GND"]}/>
    <trace path={[".C630 > .imported_pcb_port_971", "net.CTRL_SYS_5V"]}/>
    <trace path={[".C631 > .imported_pcb_port_972", "net.GND"]}/>
    <trace path={[".C631 > .imported_pcb_port_973", "net.HAPTIC_3V3"]}/>
    <trace path={[".C632 > .imported_pcb_port_974", "net.GND"]}/>
    <trace path={[".C632 > .imported_pcb_port_975", "net.HAPTIC_LEFT_REG"]}/>
    <trace path={[".C633 > .imported_pcb_port_976", "net.GND"]}/>
    <trace path={[".C633 > .imported_pcb_port_977", "net.HAPTIC_3V3"]}/>
    <trace path={[".C634 > .imported_pcb_port_978", "net.GND"]}/>
    <trace path={[".C634 > .imported_pcb_port_979", "net.HAPTIC_RIGHT_REG"]}/>
    <trace path={[".C635 > .imported_pcb_port_980", "net.GND"]}/>
    <trace path={[".C635 > .imported_pcb_port_981", "net.HAPTIC_3V3"]}/>
    <trace path={[".C636 > .imported_pcb_port_982", "net.GND"]}/>
    <trace path={[".C636 > .imported_pcb_port_983", "net.CTRL_3V3"]}/>
    <trace path={[".C637 > .imported_pcb_port_984", "net.GND"]}/>
    <trace path={[".C637 > .imported_pcb_port_985", "net.CTRL_3V3"]}/>
    <trace path={[".C638 > .imported_pcb_port_986", "net.GND"]}/>
    <trace path={[".C638 > .imported_pcb_port_987", "net.HAPTIC_3V3"]}/>
    <trace path={[".C639 > .imported_pcb_port_988", "net.GND"]}/>
    <trace path={[".C639 > .imported_pcb_port_989", "net.HAPTIC_3V3"]}/>
    <trace path={[".C640 > .imported_pcb_port_990", "net.GND"]}/>
    <trace path={[".C640 > .imported_pcb_port_991", "net.CTRL_3V3"]}/>
    <trace path={[".C641 > .imported_pcb_port_992", "net.GND"]}/>
    <trace path={[".C641 > .imported_pcb_port_993", "net.CTRL_3V3"]}/>
    <trace path={[".C642 > .imported_pcb_port_994", "net.GND"]}/>
    <trace path={[".C642 > .imported_pcb_port_995", "net.HAPTIC_3V3"]}/>
    <trace path={[".C643 > .imported_pcb_port_996", "net.GND"]}/>
    <trace path={[".C643 > .imported_pcb_port_997", "net.HAPTIC_3V3"]}/>
    <trace path={[".C644 > .imported_pcb_port_998", "net.GND"]}/>
    <trace path={[".C644 > .imported_pcb_port_999", "net.CTRL_3V3"]}/>
    <trace path={[".C645 > .imported_pcb_port_1000", "net.GND"]}/>
    <trace path={[".C645 > .imported_pcb_port_1001", "net.HAPTIC_3V3"]}/>
    <trace path={[".C646 > .imported_pcb_port_1002", "net.GND"]}/>
    <trace path={[".C646 > .imported_pcb_port_1003", "net.HAPTIC_3V3"]}/>
    <trace path={[".C647 > .imported_pcb_port_1004", "net.GND"]}/>
    <trace path={[".C647 > .imported_pcb_port_1005", "net.HAPTIC_3V3"]}/>
    <trace path={[".C930 > .imported_pcb_port_1006", "net.GND"]}/>
    <trace path={[".C930 > .imported_pcb_port_1007", "net.AON_3V3"]}/>
    <trace path={[".C931 > .imported_pcb_port_1008", "net.GND"]}/>
    <trace path={[".C931 > .imported_pcb_port_1009", "net.AON_3V3"]}/>
    <trace path={[".C932 > .imported_pcb_port_1010", "net.GND"]}/>
    <trace path={[".C932 > .imported_pcb_port_1011", "net.AON_3V3"]}/>
    <trace path={[".C933 > .imported_pcb_port_1012", "net.GND"]}/>
    <trace path={[".C933 > .imported_pcb_port_1013", "net.AON_3V3"]}/>
    <trace path={[".C934 > .imported_pcb_port_1014", "net.GND"]}/>
    <trace path={[".C934 > .imported_pcb_port_1015", "net.AON_3V3"]}/>
    <trace path={[".C935 > .imported_pcb_port_1016", "net.GND"]}/>
    <trace path={[".C935 > .imported_pcb_port_1017", "net.AON_3V3"]}/>
    <trace path={[".C936 > .imported_pcb_port_1018", "net.GND"]}/>
    <trace path={[".C936 > .imported_pcb_port_1019", "net.AON_3V3"]}/>
    <trace path={[".C937 > .imported_pcb_port_1020", "net.GND"]}/>
    <trace path={[".C937 > .imported_pcb_port_1021", "net.AON_FAULT_N"]}/>
    <trace path={[".C938 > .imported_pcb_port_1022", "net.GND"]}/>
    <trace path={[".C938 > .imported_pcb_port_1023", "net.POWER_NTC_ADC"]}/>
    <trace path={[".C939 > .imported_pcb_port_1024", "net.GND"]}/>
    <trace path={[".C939 > .imported_pcb_port_1025", "net.POWER_BUTTON_N"]}/>
    <trace path={[".R1100 > .imported_pcb_port_1026", "net.CTRL_SYS_FAULT_N"]}/>
    <trace path={[".R1100 > .imported_pcb_port_1027", "net.CTRL_3V3"]}/>
    <trace path={[".R1103 > .imported_pcb_port_1028", "net.CTRL_USB_DISABLE"]}/>
    <trace path={[".R1103 > .imported_pcb_port_1029", "net.CTRL_3V3"]}/>
    <trace path={[".R2520 > .imported_pcb_port_1030", "net.POWER_USB_VBUS_SENSE"]}/>
    <trace path={[".R2520 > .imported_pcb_port_1031", "net.USB_PORT7_VBUS"]}/>
    <trace path={[".R2521 > .imported_pcb_port_1032", "net.GND"]}/>
    <trace path={[".R2521 > .imported_pcb_port_1033", "net.POWER_USB_VBUS_SENSE"]}/>
    <trace path={[".R610 > .imported_pcb_port_1034", "net.CTRL_ADC_LEFT_X"]}/>
    <trace path={[".R610 > .imported_pcb_port_1035", "net.STICK_LEFT_X_RAW"]}/>
    <trace path={[".R611 > .imported_pcb_port_1036", "net.CTRL_ADC_LEFT_Y"]}/>
    <trace path={[".R611 > .imported_pcb_port_1037", "net.STICK_LEFT_Y_RAW"]}/>
    <trace path={[".R612 > .imported_pcb_port_1038", "net.CTRL_ADC_RIGHT_X"]}/>
    <trace path={[".R612 > .imported_pcb_port_1039", "net.STICK_RIGHT_X_RAW"]}/>
    <trace path={[".R613 > .imported_pcb_port_1040", "net.CTRL_ADC_RIGHT_Y"]}/>
    <trace path={[".R613 > .imported_pcb_port_1041", "net.STICK_RIGHT_Y_RAW"]}/>
    <trace path={[".R630 > .imported_pcb_port_1042", "net.CTRL_IMU_SDA"]}/>
    <trace path={[".R630 > .imported_pcb_port_1043", "net.CTRL_3V3"]}/>
    <trace path={[".R631 > .imported_pcb_port_1044", "net.CTRL_IMU_SCL"]}/>
    <trace path={[".R631 > .imported_pcb_port_1045", "net.CTRL_3V3"]}/>
    <trace path={[".R632 > .imported_pcb_port_1046", "net.CTRL_HAPTIC_RIGHT_SDA"]}/>
    <trace path={[".R632 > .imported_pcb_port_1047", "net.CTRL_3V3"]}/>
    <trace path={[".R633 > .imported_pcb_port_1048", "net.CTRL_HAPTIC_RIGHT_SCL"]}/>
    <trace path={[".R633 > .imported_pcb_port_1049", "net.CTRL_3V3"]}/>
    <trace path={[".R634 > .imported_pcb_port_1050", "net.GND"]}/>
    <trace path={[".R634 > .imported_pcb_port_1051", "net.CTRL_HAPTIC_ENABLE"]}/>
    <trace path={[".R635 > .imported_pcb_port_1052", "net.GND"]}/>
    <trace path={[".R635 > .imported_pcb_port_1053", "net.HAPTIC_DRIVER_ENABLE"]}/>
    <trace path={[".R930 > .imported_pcb_port_1054", "net.GND"]}/>
    <trace path={[".R930 > .imported_pcb_port_1055", "net.POWER_MCU_BOOT0"]}/>
    <trace path={[".R931 > .imported_pcb_port_1056", "net.POWER_BUTTON_N"]}/>
    <trace path={[".R931 > .imported_pcb_port_1057", "net.AON_3V3"]}/>
    <trace path={[".R932 > .imported_pcb_port_1058", "net.POWER_NTC_ADC"]}/>
    <trace path={[".R932 > .imported_pcb_port_1059", "net.PACK_NTC_CONDITIONED"]}/>
    <trace path={[".R933 > .imported_pcb_port_1060", "net.PACK_MCU_SCL"]}/>
    <trace path={[".R933 > .imported_pcb_port_1061", "net.AON_3V3"]}/>
    <trace path={[".R934 > .imported_pcb_port_1062", "net.PACK_MCU_SDA"]}/>
    <trace path={[".R934 > .imported_pcb_port_1063", "net.AON_3V3"]}/>
    <trace path={[".U110 > .imported_pcb_port_1064", "net.SYS_5V"]}/>
    <trace path={[".U110 > .imported_pcb_port_1065", "net.SYS_5V"]}/>
    <trace path={[".U110 > .imported_pcb_port_1066", "net.CTRL_SYS_FAULT_N"]}/>
    <trace path={[".U110 > .imported_pcb_port_1067", "net.GND"]}/>
    <trace path={[".U110 > .imported_pcb_port_1068", "net.CTRL_SYS_5V"]}/>
    <trace path={[".U112 > .imported_pcb_port_1069", "net.CTRL_3V3"]}/>
    <trace path={[".U112 > .imported_pcb_port_1070", "net.CTRL_USB_DISABLE"]}/>
    <trace path={[".U112 > .imported_pcb_port_1071", "net.GND"]}/>
    <trace path={[".U112 > .imported_pcb_port_1072", "net.CTRL_RUN"]}/>
    <trace path={[".U113 > .imported_pcb_port_1074", "net.USB_PORT2_P"]}/>
    <trace path={[".U113 > .imported_pcb_port_1075", "net.USB_PORT2_N"]}/>
    <trace path={[".U113 > .imported_pcb_port_1078", "net.GND"]}/>
    <trace path={[".U113 > .imported_pcb_port_1079", "net.CTRL_USB_DISABLE"]}/>
    <trace path={[".U113 > .imported_pcb_port_1080", "net.CTRL_SWITCH_USB_N"]}/>
    <trace path={[".U113 > .imported_pcb_port_1081", "net.CTRL_SWITCH_USB_P"]}/>
    <trace path={[".U113 > .imported_pcb_port_1082", "net.GND"]}/>
    <trace path={[".U113 > .imported_pcb_port_1083", "net.CTRL_3V3"]}/>
    <trace path={[".U61 > .imported_pcb_port_1084", "net.CTRL_QSPI_CSN"]}/>
    <trace path={[".U61 > .imported_pcb_port_1085", "net.CTRL_QSPI_SD1"]}/>
    <trace path={[".U61 > .imported_pcb_port_1086", "net.CTRL_QSPI_SD2"]}/>
    <trace path={[".U61 > .imported_pcb_port_1087", "net.GND"]}/>
    <trace path={[".U61 > .imported_pcb_port_1088", "net.CTRL_3V3"]}/>
    <trace path={[".U61 > .imported_pcb_port_1089", "net.CTRL_QSPI_SD3"]}/>
    <trace path={[".U61 > .imported_pcb_port_1090", "net.CTRL_QSPI_SCLK"]}/>
    <trace path={[".U61 > .imported_pcb_port_1091", "net.CTRL_QSPI_SD0"]}/>
    <trace path={[".U63 > .imported_pcb_port_1092", "net.GND"]}/>
    <trace path={[".U63 > .imported_pcb_port_1093", "net.GND"]}/>
    <trace path={[".U63 > .imported_pcb_port_1094", "net.GND"]}/>
    <trace path={[".U63 > .imported_pcb_port_1095", "net.CTRL_IMU_INTERRUPT"]}/>
    <trace path={[".U63 > .imported_pcb_port_1096", "net.CTRL_3V3"]}/>
    <trace path={[".U63 > .imported_pcb_port_1097", "net.GND"]}/>
    <trace path={[".U63 > .imported_pcb_port_1098", "net.GND"]}/>
    <trace path={[".U63 > .imported_pcb_port_1099", "net.CTRL_3V3"]}/>
    <trace path={[".U63 > .imported_pcb_port_1103", "net.CTRL_3V3"]}/>
    <trace path={[".U63 > .imported_pcb_port_1104", "net.CTRL_IMU_SCL"]}/>
    <trace path={[".U63 > .imported_pcb_port_1105", "net.CTRL_IMU_SDA"]}/>
    <trace path={[".U64 > .imported_pcb_port_1106", "net.HAPTIC_LEFT_REG"]}/>
    <trace path={[".U64 > .imported_pcb_port_1107", "net.HAPTIC_LEFT_SCL"]}/>
    <trace path={[".U64 > .imported_pcb_port_1108", "net.HAPTIC_LEFT_SDA"]}/>
    <trace path={[".U64 > .imported_pcb_port_1109", "net.GND"]}/>
    <trace path={[".U64 > .imported_pcb_port_1110", "net.HAPTIC_DRIVER_ENABLE"]}/>
    <trace path={[".U64 > .imported_pcb_port_1111", "net.HAPTIC_3V3"]}/>
    <trace path={[".U64 > .imported_pcb_port_1112", "net.HAPTIC_LEFT_OUT_P"]}/>
    <trace path={[".U64 > .imported_pcb_port_1113", "net.GND"]}/>
    <trace path={[".U64 > .imported_pcb_port_1114", "net.HAPTIC_LEFT_OUT_N"]}/>
    <trace path={[".U64 > .imported_pcb_port_1115", "net.HAPTIC_3V3"]}/>
    <trace path={[".U65 > .imported_pcb_port_1116", "net.HAPTIC_RIGHT_REG"]}/>
    <trace path={[".U65 > .imported_pcb_port_1117", "net.HAPTIC_RIGHT_SCL"]}/>
    <trace path={[".U65 > .imported_pcb_port_1118", "net.HAPTIC_RIGHT_SDA"]}/>
    <trace path={[".U65 > .imported_pcb_port_1119", "net.GND"]}/>
    <trace path={[".U65 > .imported_pcb_port_1120", "net.HAPTIC_DRIVER_ENABLE"]}/>
    <trace path={[".U65 > .imported_pcb_port_1121", "net.HAPTIC_3V3"]}/>
    <trace path={[".U65 > .imported_pcb_port_1122", "net.HAPTIC_RIGHT_OUT_P"]}/>
    <trace path={[".U65 > .imported_pcb_port_1123", "net.GND"]}/>
    <trace path={[".U65 > .imported_pcb_port_1124", "net.HAPTIC_RIGHT_OUT_N"]}/>
    <trace path={[".U65 > .imported_pcb_port_1125", "net.HAPTIC_3V3"]}/>
    <trace path={[".U66 > .imported_pcb_port_1126", "net.HAPTIC_3V3"]}/>
    <trace path={[".U66 > .imported_pcb_port_1128", "net.GND"]}/>
    <trace path={[".U66 > .imported_pcb_port_1129", "net.CTRL_HAPTIC_ENABLE"]}/>
    <trace path={[".U66 > .imported_pcb_port_1131", "net.CTRL_SYS_5V"]}/>
    <trace path={[".U66 > .imported_pcb_port_1132", "net.GND"]}/>
    <trace path={[".U67 > .imported_pcb_port_1133", "net.CTRL_3V3"]}/>
    <trace path={[".U67 > .imported_pcb_port_1134", "net.CTRL_IMU_SCL"]}/>
    <trace path={[".U67 > .imported_pcb_port_1135", "net.CTRL_IMU_SDA"]}/>
    <trace path={[".U67 > .imported_pcb_port_1136", "net.GND"]}/>
    <trace path={[".U67 > .imported_pcb_port_1137", "net.HAPTIC_3V3"]}/>
    <trace path={[".U67 > .imported_pcb_port_1138", "net.HAPTIC_LEFT_SCL"]}/>
    <trace path={[".U67 > .imported_pcb_port_1139", "net.HAPTIC_LEFT_SDA"]}/>
    <trace path={[".U67 > .imported_pcb_port_1140", "net.CTRL_3V3"]}/>
    <trace path={[".U68 > .imported_pcb_port_1141", "net.CTRL_3V3"]}/>
    <trace path={[".U68 > .imported_pcb_port_1142", "net.CTRL_HAPTIC_RIGHT_SCL"]}/>
    <trace path={[".U68 > .imported_pcb_port_1143", "net.CTRL_HAPTIC_RIGHT_SDA"]}/>
    <trace path={[".U68 > .imported_pcb_port_1144", "net.GND"]}/>
    <trace path={[".U68 > .imported_pcb_port_1145", "net.HAPTIC_3V3"]}/>
    <trace path={[".U68 > .imported_pcb_port_1146", "net.HAPTIC_RIGHT_SCL"]}/>
    <trace path={[".U68 > .imported_pcb_port_1147", "net.HAPTIC_RIGHT_SDA"]}/>
    <trace path={[".U68 > .imported_pcb_port_1148", "net.CTRL_3V3"]}/>
    <trace path={[".U69 > .imported_pcb_port_1149", "net.CTRL_3V3"]}/>
    <trace path={[".U69 > .imported_pcb_port_1150", "net.GND"]}/>
    <trace path={[".U69 > .imported_pcb_port_1151", "net.CTRL_HAPTIC_ENABLE"]}/>
    <trace path={[".U69 > .imported_pcb_port_1152", "net.HAPTIC_DRIVER_ENABLE"]}/>
    <trace path={[".U69 > .imported_pcb_port_1153", "net.CTRL_3V3"]}/>
    <trace path={[".U69 > .imported_pcb_port_1154", "net.HAPTIC_3V3"]}/>
    <trace path={[".U97 > .imported_pcb_port_1155", "net.AON_3V3"]}/>
    <trace path={[".U97 > .imported_pcb_port_1161", "net.AON_FAULT_N"]}/>
    <trace path={[".U97 > .imported_pcb_port_1162", "net.GND"]}/>
    <trace path={[".U97 > .imported_pcb_port_1163", "net.AON_3V3"]}/>
    <trace path={[".U97 > .imported_pcb_port_1164", "net.POWER_BUTTON_N"]}/>
    <trace path={[".U97 > .imported_pcb_port_1165", "net.POWER_NTC_ADC"]}/>
    <trace path={[".U97 > .imported_pcb_port_1166", "net.MCU_CHARGE_PERMIT"]}/>
    <trace path={[".U97 > .imported_pcb_port_1167", "net.MCU_CHARGE_ARM"]}/>
    <trace path={[".U97 > .imported_pcb_port_1168", "net.PD_RESET"]}/>
    <trace path={[".U97 > .imported_pcb_port_1169", "net.PD_ALERT_N"]}/>
    <trace path={[".U97 > .imported_pcb_port_1170", "net.PD_ATTACH_N"]}/>
    <trace path={[".U97 > .imported_pcb_port_1171", "net.CHARGE_ARMED"]}/>
    <trace path={[".U97 > .imported_pcb_port_1174", "net.AON_HEARTBEAT"]}/>
    <trace path={[".U97 > .imported_pcb_port_1175", "net.PACK_MCU_SCL"]}/>
    <trace path={[".U97 > .imported_pcb_port_1176", "net.PACK_MCU_SDA"]}/>
    <trace path={[".U97 > .imported_pcb_port_1177", "net.GND"]}/>
    <trace path={[".U97 > .imported_pcb_port_1178", "net.AON_3V3"]}/>
    <trace path={[".U97 > .imported_pcb_port_1179", "net.PACK_BUS_EN"]}/>
    <trace path={[".U97 > .imported_pcb_port_1180", "net.MCU_INPUT_PERMIT"]}/>
    <trace path={[".U97 > .imported_pcb_port_1181", "net.MCU_INPUT_ARM"]}/>
    <trace path={[".U97 > .imported_pcb_port_1182", "net.PD_INPUT_ARMED"]}/>
    <trace path={[".U97 > .imported_pcb_port_1183", "net.AON_FAULT_N"]}/>
    <trace path={[".U97 > .imported_pcb_port_1184", "net.PD_INPUT_FAULT_N"]}/>
    <trace path={[".U97 > .imported_pcb_port_1185", "net.POWER_USB_VBUS_SENSE"]}/>
    <trace path={[".U97 > .imported_pcb_port_1186", "net.USB_PORT7_N"]}/>
    <trace path={[".U97 > .imported_pcb_port_1187", "net.USB_PORT7_P"]}/>
    <trace path={[".U97 > .imported_pcb_port_1188", "net.POWER_SWDIO"]}/>
    <trace path={[".U97 > .imported_pcb_port_1189", "net.GND"]}/>
    <trace path={[".U97 > .imported_pcb_port_1190", "net.AON_3V3"]}/>
    <trace path={[".U97 > .imported_pcb_port_1191", "net.POWER_SWCLK"]}/>
    <trace path={[".U97 > .imported_pcb_port_1196", "net.PD_SCL"]}/>
    <trace path={[".U97 > .imported_pcb_port_1197", "net.PD_SDA"]}/>
    <trace path={[".U97 > .imported_pcb_port_1198", "net.POWER_MCU_BOOT0"]}/>
    <trace path={[".U97 > .imported_pcb_port_1201", "net.GND"]}/>
    <trace path={[".U97 > .imported_pcb_port_1202", "net.AON_3V3"]}/>
    <trace path={[".Y60 > .imported_pcb_port_1203", "net.CTRL_XIN"]}/>
    <trace path={[".Y60 > .imported_pcb_port_1204", "net.GND"]}/>
    <trace path={[".Y60 > .imported_pcb_port_1205", "net.CTRL_XTAL_OUT"]}/>
    <trace path={[".Y60 > .imported_pcb_port_1206", "net.GND"]}/>
    <chip name="ImportedBoard" noSchematicRepresentation obstructsWithinBounds={false} footprint={<footprint>
            <hole pcbX="-56.5mm" pcbY="24mm" diameter="2.7mm"/>
    <hole pcbX="-23.5mm" pcbY="24mm" diameter="2.7mm"/>
    <hole pcbX="-56.5mm" pcbY="-24mm" diameter="2.7mm"/>
    <hole pcbX="-23.5mm" pcbY="-24mm" diameter="2.7mm"/>
    <pcbnotetext pcbX={-100} pcbY={-10.3} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="UP"/>
    <pcbnotetext pcbX={-100} pcbY={-29.3} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="DOWN"/>
    <pcbnotetext pcbX={-109.5} pcbY={-19.8} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="LEFT"/>
    <pcbnotetext pcbX={-90.5} pcbY={-19.8} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="RIGHT"/>
    <pcbnotetext pcbX={109.5} pcbY={14.2} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="A"/>
    <pcbnotetext pcbX={100} pcbY={4.7} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="B"/>
    <pcbnotetext pcbX={100} pcbY={23.7} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="X"/>
    <pcbnotetext pcbX={90.5} pcbY={14.2} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="Y"/>
    <pcbnotetext pcbX={-106} pcbY={37.2} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="L"/>
    <pcbnotetext pcbX={106} pcbY={37.2} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="R"/>
    <pcbnotetext pcbX={-94} pcbY={37.2} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="ZL"/>
    <pcbnotetext pcbX={94} pcbY={37.2} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="ZR"/>
    <pcbnotetext pcbX={88} pcbY={29.2} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="PLUS"/>
    <pcbnotetext pcbX={-88} pcbY={29.2} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="MINUS"/>
    <pcbnotetext pcbX={104} pcbY={-40.8} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="HOME"/>
    <pcbnotetext pcbX={-104} pcbY={-40.8} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="CAPTURE"/>
    <pcbnotetext pcbX={46} pcbY={41.9} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="VOL UP"/>
    <pcbnotetext pcbX={58} pcbY={41.9} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="VOL DOWN"/>
    <pcbnotetext pcbX={74} pcbY={41.9} anchorAlignment="center" font="tscircuit2024" fontSize={0.95} text="POWER"/>
    <pcbnotetext pcbX={-100} pcbY={19} anchorAlignment="center" font="tscircuit2024" fontSize={1} text="STICK: MATE PENDING"/>
    <pcbnotetext pcbX={100} pcbY={-16} anchorAlignment="center" font="tscircuit2024" fontSize={1} text="STICK: MATE PENDING"/>
    <pcbnotetext pcbX={0} pcbY={29} anchorAlignment="center" font="tscircuit2024" fontSize={1.3} text="USB2517: recovery / reset sequencing pending"/>
    <pcbnotetext pcbX={22} pcbY={38} anchorAlignment="center" font="tscircuit2024" fontSize={1.1} text="HUB 3V3: enable / reset sequencing pending"/>
    <pcbnotetext pcbX={57} pcbY={34} anchorAlignment="center" font="tscircuit2024" fontSize={1.2} text="USB POWER: bulk caps / endpoint load budget pending"/>
    <pcbnotetext pcbX={-88} pcbY={-35} anchorAlignment="center" font="tscircuit2024" fontSize={1.4} text="SPK L J70"/>
    <pcbnotetext pcbX={88} pcbY={-35} anchorAlignment="center" font="tscircuit2024" fontSize={1.4} text="SPK R J71"/>
    <pcbnotetext pcbX={-10} pcbY={31} anchorAlignment="center" font="tscircuit2024" fontSize={1.8} text="HDMI J80"/>
    <pcbnotetext pcbX={20} pcbY={35} anchorAlignment="center" font="tscircuit2024" fontSize={1.8} text="USB-C PD J90 - TOP EDGE"/>
    <pcbnotetext pcbX={-75} pcbY={27} anchorAlignment="center" font="tscircuit2024" fontSize={1.8} text="microSD J140"/>
    <pcbnotetext pcbX={40} pcbY={-37} anchorAlignment="center" font="tscircuit2024" fontSize={1.6} text="Battery: rear / bottom compartment"/>
    <pcbnotetext pcbX={-40} pcbY={34} anchorAlignment="center" font="tscircuit2024" fontSize={1.8} text="MODULE: actual 40 x 55 mm outline"/>
    <pcbnotetext pcbX={0} pcbY={-36} anchorAlignment="center" font="tscircuit2024" fontSize={1.1} text="DISPLAY ENVELOPE — touch unresolved"/>
    <pcbnotetext pcbX={-65} pcbY={-35} anchorAlignment="center" font="tscircuit2024" fontSize={1.2} text="2-PIN LIPO J98"/>
    <pcbnotetext pcbX={-72.5} pcbY={20} anchorAlignment="center" font="tscircuit2024" fontSize={1.5} text="SSD 2230 - seating pending"/>
    <pcbnotetext pcbX={100} pcbY={0} anchorAlignment="center" font="tscircuit2024" fontSize={1.5} text="ABXY / RIGHT STICK"/>
    <pcbnotetext pcbX={-100} pcbY={0} anchorAlignment="center" font="tscircuit2024" fontSize={1.5} text="LEFT CONTROLS"/>
    <pcbnotetext pcbX={48} pcbY={-44} anchorAlignment="center" font="tscircuit2024" fontSize={1.1} text="DRAFT — UNROUTED / NOT FOR FABRICATION"/>
    <pcbnoterect pcbX={-100} pcbY={19} width={22} height={22} strokeWidth={0.1} isFilled={false} hasStroke={true} isStrokeDashed={true} color="#58a6ff"/>
    <pcbnoterect pcbX={100} pcbY={-16} width={22} height={22} strokeWidth={0.1} isFilled={false} hasStroke={true} isStrokeDashed={true} color="#58a6ff"/>
    <pcbnoterect pcbX={-40} pcbY={0} width={40} height={55} strokeWidth={0.1} isFilled={false} hasStroke={true} isStrokeDashed={false} color="#d29922"/>
    <pcbnoterect pcbX={0} pcbY={0} width={162.45} height={94.9} strokeWidth={0.1} isFilled={false} hasStroke={true} isStrokeDashed={true} color="#a371f7"/>
    <pcbnoterect pcbX={-72.5} pcbY={2} width={22} height={30} strokeWidth={0.1} isFilled={false} hasStroke={true} isStrokeDashed={true} color="#58a6ff"/>
    <pcbnoterect pcbX={100} pcbY={0} width={30} height={70} strokeWidth={0.1} isFilled={false} hasStroke={true} isStrokeDashed={true} color="#58a6ff"/>
    <pcbnoterect pcbX={-100} pcbY={0} width={30} height={70} strokeWidth={0.1} isFilled={false} hasStroke={true} isStrokeDashed={true} color="#58a6ff"/>
          </footprint>}/>
  
    {/* RESTORED_BUTTON_PULLUPS_BEGIN */}
<resistor name="R650" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={-94} pcbY={-5.5} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_DPAD_UP_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R651" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={-94} pcbY={-24.5} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_DPAD_DOWN_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R652" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={-109.5} pcbY={-9} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_DPAD_LEFT_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R653" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={-90.5} pcbY={-21} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_DPAD_RIGHT_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R654" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={109.5} pcbY={25} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_A_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R655" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={94} pcbY={9.5} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_B_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R656" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={94} pcbY={28.5} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_X_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R657" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={84.5} pcbY={19} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_Y_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R658" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={-106} pcbY={36} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_L_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R659" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={106} pcbY={36} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_R_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R660" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={-94} pcbY={36} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_ZL_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R661" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={94} pcbY={36} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_ZR_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R662" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={-94} pcbY={19} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_LEFT_STICK_CLICK_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R663" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={94} pcbY={-15} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_RIGHT_STICK_CLICK_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R664" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={82} pcbY={34} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_PLUS_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R665" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={-88} pcbY={28} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_MINUS_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R666" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={98} pcbY={-36} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_HOME_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R667" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={-98} pcbY={-36} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_CAPTURE_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R668" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={46} pcbY={40.5} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_VOLUME_UP_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
<resistor name="R669" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{"jlcpcb":["C25792"]}} pcbX={58} pcbY={40.5} connections={{"pin1":"net.CTRL_3V3","pin2":"net.CTRL_BTN_VOLUME_DOWN_N"}} footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-0.432816mm" pcbY="0mm" width="0.565658mm" height="0.540004mm" shape="rect" />
<silkscreenpath route={[{"x":-0.22621240000012222,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":-0.4986020000000053},{"x":-0.9442450000001372,"y":0.498602000000119},{"x":-0.22621240000012222,"y":0.498602000000119}]} />
<silkscreenpath route={[{"x":0.22621240000000853,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":-0.4986020000000053},{"x":0.9442449999999099,"y":0.498602000000119},{"x":0.22621240000000853,"y":0.498602000000119}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.508mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-0.9656450000001087,"y":0.5200019999999768},{"x":0.965644999999995,"y":0.5200019999999768},{"x":0.965644999999995,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":-0.5200019999999768},{"x":-0.9656450000001087,"y":0.5200019999999768}]} />
      </footprint>} />
    {/* RESTORED_BUTTON_PULLUPS_END */}



    {/* DISPLAY_CONNECTORS_BEGIN */}
<chip name="J120" noSchematicRepresentation pcbX={-1.45} pcbY={-22} layer="bottom" manufacturerPartNumber="HC-FPC-0.5-50P-CSH20" supplierPartNumbers={{"jlcpcb":["C19273957"]}} pinLabels={{"pin1": ["LCD_LED_A", "pin1"], "pin2": ["LCD_LED_A", "pin2"], "pin3": ["LCD_LED_K", "pin3"], "pin4": ["LCD_LED_K", "pin4"], "pin5": ["GND", "pin5"], "pin6": ["LCD_VCOM", "pin6"], "pin7": ["LCD_DVDD", "pin7"], "pin8": ["LCD_MODE", "pin8"], "pin9": ["LCD_DE", "pin9"], "pin10": ["LCD_VSYNC", "pin10"], "pin11": ["LCD_HSYNC", "pin11"], "pin12": ["LCD_B7", "pin12"], "pin13": ["LCD_B6", "pin13"], "pin14": ["LCD_B5", "pin14"], "pin15": ["LCD_B4", "pin15"], "pin16": ["LCD_B3", "pin16"], "pin17": ["LCD_B2", "pin17"], "pin18": ["LCD_B1", "pin18"], "pin19": ["LCD_B0", "pin19"], "pin20": ["LCD_G7", "pin20"], "pin21": ["LCD_G6", "pin21"], "pin22": ["LCD_G5", "pin22"], "pin23": ["LCD_G4", "pin23"], "pin24": ["LCD_G3", "pin24"], "pin25": ["LCD_G2", "pin25"], "pin26": ["LCD_G1", "pin26"], "pin27": ["LCD_G0", "pin27"], "pin28": ["LCD_R7", "pin28"], "pin29": ["LCD_R6", "pin29"], "pin30": ["LCD_R5", "pin30"], "pin31": ["LCD_R4", "pin31"], "pin32": ["LCD_R3", "pin32"], "pin33": ["LCD_R2", "pin33"], "pin34": ["LCD_R1", "pin34"], "pin35": ["LCD_R0", "pin35"], "pin36": ["GND", "pin36"], "pin37": ["LCD_DCLK", "pin37"], "pin38": ["GND", "pin38"], "pin39": ["LCD_LR", "pin39"], "pin40": ["LCD_UD", "pin40"], "pin41": ["LCD_VGH", "pin41"], "pin42": ["LCD_VGL", "pin42"], "pin43": ["LCD_AVDD", "pin43"], "pin44": ["LCD_RESET_N", "pin44"], "pin45": ["NC_45", "pin45"], "pin46": ["LCD_VCOM", "pin46"], "pin47": ["LCD_DITHB", "pin47"], "pin48": ["GND", "pin48"], "pin49": ["NC_49", "pin49"], "pin50": ["NC_50", "pin50"], "pin51": ["MOUNT_51", "pin51"], "pin52": ["MOUNT_52", "pin52"]}} connections={{"pin1": "net.LCD_LED_A", "pin2": "net.LCD_LED_A", "pin3": "net.LCD_LED_K", "pin4": "net.LCD_LED_K", "pin5": "net.GND", "pin6": "net.LCD_VCOM", "pin7": "net.LCD_DVDD", "pin8": "net.LCD_MODE", "pin9": "net.LCD_DE", "pin10": "net.LCD_VSYNC", "pin11": "net.LCD_HSYNC", "pin36": "net.GND", "pin37": "net.LCD_DCLK", "pin38": "net.GND", "pin39": "net.LCD_LR", "pin40": "net.LCD_UD", "pin41": "net.LCD_VGH", "pin42": "net.LCD_VGL", "pin43": "net.LCD_AVDD", "pin44": "net.LCD_RESET_N", "pin46": "net.LCD_VCOM", "pin47": "net.LCD_DITHB", "pin48": "net.GND", "pin12": "net.LCD_B7", "pin13": "net.LCD_B6", "pin14": "net.LCD_B5", "pin15": "net.LCD_B4", "pin16": "net.LCD_B3", "pin17": "net.LCD_B2", "pin18": "net.LCD_B1", "pin19": "net.LCD_B0", "pin20": "net.LCD_G7", "pin21": "net.LCD_G6", "pin22": "net.LCD_G5", "pin23": "net.LCD_G4", "pin24": "net.LCD_G3", "pin25": "net.LCD_G2", "pin26": "net.LCD_G1", "pin27": "net.LCD_G0", "pin28": "net.LCD_R7", "pin29": "net.LCD_R6", "pin30": "net.LCD_R5", "pin31": "net.LCD_R4", "pin32": "net.LCD_R3", "pin33": "net.LCD_R2", "pin34": "net.LCD_R1", "pin35": "net.LCD_R0"}} footprint={<footprint>
        <smtpad portHints={["pin52"]} pcbX="14.199997mm" pcbY="-0.5999607mm" width="2.499995mm" height="3.1999936mm" shape="rect" />
<smtpad portHints={["pin51"]} pcbX="-14.199997mm" pcbY="-0.5999607mm" width="2.499995mm" height="3.1999936mm" shape="rect" />
<smtpad portHints={["pin50"]} pcbX="-12.249785mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin49"]} pcbX="-11.749913mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin48"]} pcbX="-11.249787mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin47"]} pcbX="-10.749915mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin46"]} pcbX="-10.249789mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin45"]} pcbX="-9.749917mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin44"]} pcbX="-9.249791mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin43"]} pcbX="-8.749919mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin42"]} pcbX="-8.249793mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin41"]} pcbX="-7.749921mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin40"]} pcbX="-7.249795mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin39"]} pcbX="-6.749923mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin38"]} pcbX="-6.249797mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin37"]} pcbX="-5.749925mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin36"]} pcbX="-5.249799mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin35"]} pcbX="-4.749927mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin34"]} pcbX="-4.249801mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin33"]} pcbX="-3.749929mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin32"]} pcbX="-3.249803mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin31"]} pcbX="-2.749931mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin30"]} pcbX="-2.249805mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin29"]} pcbX="-1.749933mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin28"]} pcbX="-1.249807mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin27"]} pcbX="-0.749935mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin26"]} pcbX="-0.249809mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin25"]} pcbX="0.250063mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin24"]} pcbX="0.750189mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin23"]} pcbX="1.250061mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin22"]} pcbX="1.750187mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin21"]} pcbX="2.250059mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin20"]} pcbX="2.750185mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin19"]} pcbX="3.250057mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin18"]} pcbX="3.750183mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin17"]} pcbX="4.250055mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin16"]} pcbX="4.750181mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin15"]} pcbX="5.250053mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin14"]} pcbX="5.750179mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin13"]} pcbX="6.250051mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin12"]} pcbX="6.750177mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin11"]} pcbX="7.250049mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin10"]} pcbX="7.750175mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin9"]} pcbX="8.250047mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin8"]} pcbX="8.750173mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin7"]} pcbX="9.250045mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin6"]} pcbX="9.750171mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin5"]} pcbX="10.250043mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin4"]} pcbX="10.750169mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin3"]} pcbX="11.250041mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="11.750167mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="12.250039mm" pcbY="1.2999593mm" width="0.35mm" height="1.7999964mm" shape="rect" />
<silkscreenpath route={[{"x":-15.493847599999981,"y":-3.5869752999998354},{"x":-15.493847599999981,"y":-2.426855699999919}]} />
<silkscreenpath route={[{"x":15.494101600000022,"y":-3.5869752999998354},{"x":-15.493847599999981,"y":-3.5869752999998354}]} />
<silkscreenpath route={[{"x":15.494101600000022,"y":-2.426855699999919},{"x":15.494101600000022,"y":-3.5869752999998354}]} />
<silkscreentext text="J120" pcbX="0.000127mm" pcbY="3.2041993mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-15.699994499999889,"y":2.4499574999999822},{"x":15.699994500000003,"y":2.4499574999999822},{"x":15.699994500000003,"y":-4.124960499999929},{"x":-15.699994499999889,"y":-4.124960499999929},{"x":-15.699994499999889,"y":2.4499574999999822}]} />
      </footprint>} cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C19273957.obj?uuid=43726f44426f467281ee1d6fd2637565",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C19273957.step?uuid=43726f44426f467281ee1d6fd2637565",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: -0.00012700000002041634, y: 0.6999725999998647, z: -1 },
      }} />
<chip name="J121" noSchematicRepresentation pcbX={71.57} pcbY={-4} layer="top" manufacturerPartNumber="HC-FPC-0.5-10P-FHH10" supplierPartNumbers={{"jlcpcb":["C49166976"]}} pinLabels={{"pin1": ["GND", "pin1"], "pin2": ["CTP_SDA", "pin2"], "pin3": ["CTP_SCL", "pin3"], "pin4": ["CTP_RESET", "pin4"], "pin5": ["CTP_INT", "pin5"], "pin6": ["NC_6", "pin6"], "pin7": ["CTP_VDD", "pin7"], "pin8": ["CTP_VDD", "pin8"], "pin9": ["GND", "pin9"], "pin10": ["GND", "pin10"], "pin11": ["MOUNT_11", "pin11"], "pin12": ["MOUNT_12", "pin12"]}} connections={{"pin1": "net.GND", "pin2": "net.CTP_SDA", "pin3": "net.CTP_SCL", "pin4": "net.CTP_RESET", "pin5": "net.CTP_INT", "pin7": "net.CTP_VDD", "pin8": "net.CTP_VDD", "pin9": "net.GND", "pin10": "net.GND"}} footprint={<footprint>
        <smtpad portHints={["pin10"]} pcbX="2.249551mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin9"]} pcbX="1.749679mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin8"]} pcbX="1.249553mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin7"]} pcbX="0.749681mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin6"]} pcbX="0.249555mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin5"]} pcbX="-0.250317mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin4"]} pcbX="-0.750443mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin3"]} pcbX="-1.250315mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="-1.750441mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-2.250313mm" pcbY="1.249934mm" width="0.299974mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin11"]} pcbX="3.194939mm" pcbY="-1.249934mm" width="0.350012mm" height="0.7999984mm" shape="rect" />
<smtpad portHints={["pin12"]} pcbX="-3.194939mm" pcbY="-1.249934mm" width="0.350012mm" height="0.7999984mm" shape="rect" />
<silkscreenpath route={[{"x":-2.8424123999999438,"y":-1.7969991999999593},{"x":2.7999690000001465,"y":-1.7969991999999593}]} />
<silkscreenpath route={[{"x":2.630779599999869,"y":1.102995000000078},{"x":3.499967599999991,"y":1.102995000000078},{"x":3.499967599999991,"y":-0.597001599999885}]} />
<silkscreenpath route={[{"x":-3.5000184000000445,"y":-0.6594093999999586},{"x":-3.5000184000000445,"y":1.102995000000078},{"x":-2.631338400000004,"y":1.102995000000078}]} />
<silkscreentext text="J121" pcbX="-0.012827mm" pcbY="2.679448mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-3.754996799999958,"y":1.9269842000001063},{"x":3.7549713999999312,"y":1.9269842000001063},{"x":3.7549713999999312,"y":-2.0730087999999114},{"x":-3.754996799999958,"y":-2.0730087999999114},{"x":-3.754996799999958,"y":1.9269842000001063}]} />
      </footprint>} cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C49166976.obj?uuid=4bb78557183641219d7160c83a1a41ab",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C49166976.step?uuid=4bb78557183641219d7160c83a1a41ab",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: 0.005012700000070147, y: -0.07698770000004052, z: -0.02 },
      }} />
    {/* DISPLAY_CONNECTORS_END */}

    {/* ROUTING_PHASES_BEGIN */}
    <autoroutingphase name="hub-straps" phaseIndex={0} connections={[".R110 > .pin1", ".U10 > .pin13", ".R119 > .pin1", ".U10 > .pin15", ".R118 > .pin1", ".U10 > .pin17", ".R117 > .pin1", ".U10 > .pin31", ".R116 > .pin1", ".U10 > .pin33", ".R122 > .pin1", ".U10 > .pin34", ".R123 > .pin1", ".U10 > .pin40", ".R111 > .pin1", ".U10 > .pin41", ".R112 > .pin1", ".U10 > .pin42", ".R124 > .pin1", ".U10 > .pin45", ".R115 > .pin1", ".U10 > .pin47", ".R121 > .pin1", ".U10 > .pin48", ".R114 > .pin1", ".U10 > .pin49", ".R120 > .pin1", ".U10 > .pin50", ".R113 > .pin1", ".U10 > .pin51", ".R100 > .pin1", ".U10 > .pin63", ".R101 > .pin2", ".U10 > .pin43"]} />
    <autoroutingphase name="local-haptic-control" phaseIndex={1} connections={[".C632 > .pin1", ".U64 > .pin1", ".C634 > .pin1", ".U65 > .pin1", ".U64 > .pin2", ".U67 > .pin7", ".U64 > .pin3", ".U67 > .pin6", ".U65 > .pin2", ".U68 > .pin7", ".U65 > .pin3", ".U68 > .pin6"]} />
    <autoroutingphase name="headphone-local-feedback" phaseIndex={2} connections={[".C750 > .pin2", ".U72 > .pin7", ".C750 > .pin1", ".U72 > .pin8", ".C720 > .pin2", ".R750 > .pin1", ".R750 > .pin2", ".R752 > .pin2", ".U72 > .pin13", ".R752 > .pin1", ".R754 > .pin1", ".U72 > .pin12", ".C721 > .pin2", ".R751 > .pin1", ".R751 > .pin2", ".R753 > .pin2", ".U72 > .pin2", ".R753 > .pin1", ".R755 > .pin1", ".U72 > .pin3", ".R756 > .pin1", ".U72 > .pin5", ".C751 > .pin1", ".U72 > .pin6", ".R757 > .pin2", ".R758 > .pin1", ".U73 > .pin3"]} />
    <autoroutingphase name="control-buttons-1" phaseIndex={3} connections={[".R654 > .pin2", ".SW604 > .pin1", ".SW604 > .pin3", ".U60 > .pin6", ".R655 > .pin2", ".SW605 > .pin1", ".SW605 > .pin3", ".U60 > .pin7", ".R667 > .pin2", ".SW617 > .pin1", ".SW617 > .pin3", ".U60 > .pin28", ".R651 > .pin2", ".SW601 > .pin1", ".SW601 > .pin3", ".U60 > .pin3", ".R652 > .pin2", ".SW602 > .pin1", ".SW602 > .pin3", ".U60 > .pin4", ".R653 > .pin2", ".SW603 > .pin1", ".SW603 > .pin3", ".U60 > .pin5"]} />
    <autoroutingphase name="control-buttons-2" phaseIndex={4} connections={[".R650 > .pin2", ".SW600 > .pin1", ".SW600 > .pin3", ".U60 > .pin2", ".R666 > .pin2", ".SW616 > .pin1", ".SW616 > .pin3", ".U60 > .pin27", ".R658 > .pin2", ".SW608 > .pin1", ".SW608 > .pin3", ".U60 > .pin11", ".R665 > .pin2", ".SW615 > .pin1", ".SW615 > .pin3", ".U60 > .pin18", ".R664 > .pin2", ".SW614 > .pin1", ".SW614 > .pin3", ".U60 > .pin17", ".R659 > .pin2", ".SW609 > .pin1", ".SW609 > .pin3", ".U60 > .pin12"]} />
    <autoroutingphase name="control-buttons-3" phaseIndex={5} connections={[".R669 > .pin2", ".SW619 > .pin1", ".U60 > .pin30", ".R668 > .pin2", ".SW618 > .pin1", ".U60 > .pin29", ".R656 > .pin2", ".SW606 > .pin1", ".SW606 > .pin3", ".U60 > .pin8", ".R657 > .pin2", ".SW607 > .pin1", ".SW607 > .pin3", ".U60 > .pin9", ".R660 > .pin2", ".SW610 > .pin1", ".SW610 > .pin3", ".U60 > .pin13", ".R661 > .pin2", ".SW611 > .pin1", ".SW611 > .pin3", ".U60 > .pin14"]} />
    <autoroutingphase name="display-connector-local-ties" phaseIndex={6} connections={[".J120 > .pin1", ".J120 > .pin2", ".J120 > .pin3", ".J120 > .pin4", ".J120 > .pin6", ".J120 > .pin46", ".J121 > .pin7", ".J121 > .pin8"]} />
    {/* ROUTING_PHASES_END */}
</board>);
export default HandheldCarrierReconstructed;
