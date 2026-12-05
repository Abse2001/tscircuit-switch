import React, {Children, cloneElement} from "react";
import {readFileSync, existsSync} from "node:fs";
import Board from "./control-reconstruction";
export default () => { const base=Board(); return cloneElement(base, {}, ...Children.toArray(base.props.children),
<autoroutingphase name="reconstructed-hdmi-ddc-scl" phaseIndex={65} connections={[".J80 > .pin15", ".J2 > .pin100"]} pcbTracePaths={existsSync("dist/hdmi-reconstruction/checkpoints/reconstructed-hdmi-ddc-scl.paths.json") ? JSON.parse(readFileSync("dist/hdmi-reconstruction/checkpoints/reconstructed-hdmi-ddc-scl.paths.json", "utf8")) : undefined}/>,
<autoroutingphase name="reconstructed-hdmi-ddc-sda" phaseIndex={66} connections={[".J80 > .pin16", ".J2 > .pin99"]} pcbTracePaths={existsSync("dist/hdmi-reconstruction/checkpoints/reconstructed-hdmi-ddc-sda.paths.json") ? JSON.parse(readFileSync("dist/hdmi-reconstruction/checkpoints/reconstructed-hdmi-ddc-sda.paths.json", "utf8")) : undefined}/>,
<autoroutingphase name="reconstructed-hdmi-hpd" phaseIndex={67} connections={[".J80 > .pin19", ".J2 > .pin53"]} pcbTracePaths={existsSync("dist/hdmi-reconstruction/checkpoints/reconstructed-hdmi-hpd.paths.json") ? JSON.parse(readFileSync("dist/hdmi-reconstruction/checkpoints/reconstructed-hdmi-hpd.paths.json", "utf8")) : undefined}/>,
); };
