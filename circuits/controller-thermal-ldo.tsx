// TI DYD0005A land pattern, drawing 4228946/C (06/2026), datasheet p38.
// Orientation matches the carrier's existing U62: pin1 is lower-right.
// JLC C28642215 supplies the actual part; its library footprint is retained separately.
export const thermalLdoPinLabels={pin1:['IN'],pin2:['GND'],pin3:['EN'],pin4:['NC'],pin5:['OUT'],pin6:['EP']} as const;
export const thermalLdoPinAttributes={pin2:{requiresGround:true},pin4:{doNotConnect:true},pin6:{requiresGround:true}};
export const ThermalLdoFootprint=()=> <footprint>
 <smtpad portHints={['pin1']} pcbX={1.2825} pcbY={-.95} width={.865} height={.6} shape="rect"/>
 <smtpad portHints={['pin2']} pcbX={1.2825} pcbY={0} width={.865} height={.6} shape="rect"/>
 <smtpad portHints={['pin3']} pcbX={1.2825} pcbY={.95} width={.865} height={.6} shape="rect"/>
 <smtpad portHints={['pin4']} pcbX={-1.2825} pcbY={.95} width={.865} height={.6} shape="rect"/>
 <smtpad portHints={['pin5']} pcbX={-1.2825} pcbY={-.95} width={.865} height={.6} shape="rect"/>
 <smtpad portHints={['pin6']} pcbX={-.207} pcbY={0} shape="polygon" points={[{x:.467,y:-.85},{x:-.181,y:-.85},{x:-.467,y:-.275},{x:-.467,y:.275},{x:-.181,y:.85},{x:.467,y:.85}]}/>
 <courtyardoutline outline={[{x:-1.965,y:-1.775},{x:1.965,y:-1.775},{x:1.965,y:1.775},{x:-1.965,y:1.775},{x:-1.965,y:-1.775}]}/>
</footprint>;
