// @ts-nocheck
import {assembly} from '@tscircuit/core';
// The real supplier assembly in its original flat-tail pose. This is a CAD
// review asset, not a qualified folded installation or a replacement panel.
export default () => <board width="190mm" height="170mm" routingDisabled>
  <assembly.subassembly name="LCD_SUPPLIER_FLAT_REVIEW"
    displayName="ER-TFT070-6 original supplier CAD — unfolded review"
    cadModel={{objUrl:'https://raw.githubusercontent.com/Abse2001/tscircuit-switch/main/mechanical/ER-TFT070-6-supplier.obj',modelOriginPosition:{x:0,y:0,z:0},modelUnitToMmScale:1}}/>
</board>;
