// @ts-nocheck
import React from 'react';
import {TPS2553DBVR} from '../../../../imports/TPS2553DBVR';
import {A_0402WGF4702TCE as R47k} from '../../../../imports/models/C25792';
import {A_0402WGF1202TCE as R12k} from '../../../../imports/models/C25752';
import {CL05B104KO5NNNC as C100n} from '../../../../imports/models/C1525';
import {CL21A106KAYNNNE as C10u} from '../../../../imports/models/C15850';

// Native SD storage: CM4 Lite or RK3566 SDMMC0. No external 3.3 V data
// pull-ups: those would prevent a later, qualified 1.8 V signalling mode.
// Module/firmware must supply the documented CMD/DAT biasing.
export const SdPower = () => <>
  <TPS2553DBVR name="U140" pcbX={-72} pcbY={29} layer="top"
    pinAttributes={{pin1:{requiresPower:true},IN:{requiresPower:true},pin2:{requiresGround:true},GND:{requiresGround:true},pin3:{isInput:true},EN:{isInput:true},pin4:{isOutput:true,canUseOpenDrain:true,isUsingOpenDrain:true,doNotConnect:true},FAULT:{isOutput:true,canUseOpenDrain:true,isUsingOpenDrain:true,doNotConnect:true},pin5:{isOutput:true},ILIM:{isOutput:true},pin6:{isOutput:true},OUT:{isOutput:true}}}/>
  <R12k name="R1400" pcbX={-68} pcbY={29.8}/>
  <R47k name="R1401" pcbX={-75} pcbY={26.1}/>
  <R12k name="R1402" pcbX={-77.3} pcbY={26.1}/>
  <C100n name="C1400" pcbX={-68} pcbY={27.8}/>
  <C10u name="C1401" pcbX={-77.5} pcbY={28.5}/>
  <net name="MICROSD_PWR_ON"/>
  <net name="MICROSD_ILIM"/>
  <net name="MICROSD_ILIM_MID"/>
  <trace thickness="0.4mm" from=".U140 > .pin1" to="net.MODULE_3V3"/>
  <trace thickness="0.4mm" from=".U140 > .pin2" to="net.GND"/>
  <trace from=".U140 > .pin3" to="net.MICROSD_PWR_ON"/>
  <trace from=".U140 > .pin5" to="net.MICROSD_ILIM"/>
  <trace thickness="0.4mm" from=".U140 > .pin6" to="net.MICROSD_VDD"/>
  <trace from=".R1400 > .pin1" to="net.MICROSD_PWR_ON"/>
  <trace from=".R1400 > .pin2" to="net.MODULE_3V3"/>
  <trace from=".R1401 > .pin2" to="net.MICROSD_ILIM"/>
  <trace from=".R1401 > .pin1" to="net.MICROSD_ILIM_MID"/>
  <trace from=".R1402 > .pin2" to="net.MICROSD_ILIM_MID"/>
  <trace from=".R1402 > .pin1" to="net.GND"/>
  <trace thickness="0.4mm" from=".C1400 > .pin1" to="net.MODULE_3V3"/>
  <trace thickness="0.4mm" from=".C1400 > .pin2" to="net.GND"/>
  <trace thickness="0.4mm" from=".C1401 > .pin2" to="net.MICROSD_VDD"/>
  <trace thickness="0.4mm" from=".C1401 > .pin1" to="net.GND"/>
  <trace from=".J1 > .pin57" to="net.MICROSD_CLK"/>
  <trace from=".J1 > .pin61" to="net.MICROSD_DAT3"/>
  <trace from=".J1 > .pin62" to="net.MICROSD_CMD"/>
  <trace from=".J1 > .pin63" to="net.MICROSD_DAT0"/>
  <trace from=".J1 > .pin67" to="net.MICROSD_DAT1"/>
  <trace from=".J1 > .pin69" to="net.MICROSD_DAT2"/>
  <trace from=".J1 > .pin75" to="net.MICROSD_PWR_ON"/>
</>;
