import {cloneElement} from 'react';
import Placement from './usb-pd-placement';
export default()=>{const base=Placement();return cloneElement(base,{},base.props.children,
<autoroutingphase key="pd-cc1" name="pd-cc1" phaseIndex={44} connections={[".J90 > .pin6", ".U90 > .pin1", ".U90 > .pin2"]}/>,
<autoroutingphase key="pd-cc2" name="pd-cc2" phaseIndex={45} connections={[".J90 > .pin12", ".U90 > .pin4", ".U90 > .pin5"]}/>,
<autoroutingphase key="pd-reg1v2" name="pd-reg1v2" phaseIndex={46} connections={[".U90 > .pin21", ".C1902 > .pin1"]}/>,
<autoroutingphase key="pd-reg2v7" name="pd-reg2v7" phaseIndex={47} connections={[".U90 > .pin23", ".C1903 > .pin1"]}/>,
);};
