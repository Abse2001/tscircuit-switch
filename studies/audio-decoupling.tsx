import {cloneElement} from "react";
import Board from "./baselines/1.0.13/index";
// Isolated five-net regulator/decoupling study; no USB/audio functional acceptance.
export default()=>{const base=Board();return cloneElement(base,{},base.props.children,
<autoroutingphase name="audio-vcca" phaseIndex={53} connections={[".C701 > .pin1", ".U70 > .pin15"]} minTraceWidth="0.2mm"/>,
<autoroutingphase name="audio-vccl" phaseIndex={54} connections={[".C702 > .pin1", ".U70 > .pin19"]} minTraceWidth="0.2mm"/>,
<autoroutingphase name="audio-vccr" phaseIndex={55} connections={[".C703 > .pin1", ".U70 > .pin21"]} minTraceWidth="0.2mm"/>,
<autoroutingphase name="audio-vccp" phaseIndex={56} connections={[".C704 > .pin1", ".U70 > .pin23", ".U70 > .pin24", ".U70 > .pin26", ".U70 > .pin27"]} minTraceWidth="0.2mm"/>,
<autoroutingphase name="audio-vdd" phaseIndex={57} connections={[".C700 > .pin1", ".R702 > .pin1", ".U70 > .pin5"]} minTraceWidth="0.2mm"/>,
);};
