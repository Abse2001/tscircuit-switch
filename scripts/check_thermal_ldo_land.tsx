import {Circuit} from '@tscircuit/core';
import {writeFileSync,mkdirSync} from 'node:fs';
import {ThermalLdoFootprint,thermalLdoPinLabels,thermalLdoPinAttributes} from '../circuits/controller-thermal-ldo';
const c=new Circuit();c.schematicDisabled=true;
c.add(<board width="10mm" height="8mm" layers={4} routeRemaining={false}>
 <chip name="U62" footprint={<ThermalLdoFootprint/>} pinLabels={thermalLdoPinLabels} pinAttributes={thermalLdoPinAttributes} manufacturerPartNumber="TLV75533PDYDR" supplierPartNumbers={{jlcpcb:['C28642215']}}/>
 <net name="GND" connectsTo={['.U62 > .pin2','.U62 > .pin6']}/><net name="VIN" connectsTo={['.U62 > .pin1','.U62 > .pin3']}/><net name="VOUT" connectsTo={['.U62 > .pin5']}/>
</board>);await c.renderUntilSettled();mkdirSync('evidence/controller/thermal-ldo',{recursive:true});writeFileSync('evidence/controller/thermal-ldo/land-probe.circuit.json',JSON.stringify(c.getCircuitJson(),null,2));console.log(JSON.stringify(c.getCircuitJson().filter(x=>x.type==='pcb_smtpad'||x.type==='pcb_port')));
