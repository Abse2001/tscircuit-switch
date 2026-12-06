// Isolated candidate: PD controls EN; OVLO independently senses raw input.
import React,{Children,cloneElement,isValidElement}from'react';import Base from'./pd-input-enable';
import{A_0402WGF4701TCE as R4k7}from'../imports/models/C25900';import{A_0402WGF1002TCE as R10k}from'../imports/models/C25744';
import{SN74AUP1G04DBVR}from'../imports/SN74AUP1G04DBVR';import{A_0603WAF1000T5E as R100}from'../imports/R0603_100_1pct';import{ARG03BTC1004 as R1M}from'../imports/ARG03BTC1004';import{RT0603BRD0757K6L as R57k6}from'../imports/RT0603BRD0757K6L';import{A_0402WGF1003TCE as R100k}from'../imports/models/C25741';import{CL05B104KO5NNNC as C100n}from'../imports/models/C1525';
export default()=>{
 let removed=0,changed=0;const b=Base()as React.ReactElement<any>;
 const children=Children.toArray(b.props.children).flatMap((v:any)=>{if(!isValidElement(v))return[v];const e=v as React.ReactElement<any>,q=e.props;
  if(['R1987','R1988'].includes(q.name)){removed++;return[];}
  if(q.name==='U198'){changed++;return[cloneElement(e,{connections:{...q.connections,pin1:'net.INPUT_CONTROL_EN',pin2:'net.INPUT_OV_SENSE'}})];}
  return[e];
 });if(removed!==2||changed!==1)throw Error('Unexpected parent power fixture');
 return cloneElement(b,{height:'40mm'},...children,
 <R4k7 name="R2010" pcbX={-17} pcbY={13} schX={-17} schY={13} connections={{pin1:'net.RAW_VBUS_BOUNDARY',pin2:'net.INPUT_BIAS_MID_C'}}/>,
 <R4k7 name="R2011" pcbX={-12} pcbY={13} schX={-12} schY={13} connections={{pin1:'net.INPUT_BIAS_MID_C',pin2:'net.INPUT_BIAS_1V41_REVIEW'}}/>,
 <R10k name="R2012" pcbX={13} pcbY={8} schX={13} schY={8} connections={{pin1:'net.INPUT_BIAS_1V41_REVIEW',pin2:'net.PD_SINK_GATE_N_BOUNDARY'}}/>,
 <SN74AUP1G04DBVR name="U200" pcbX={-1} pcbY={-10} schX={-1} schY={-10} connections={{pin2:'net.PD_SINK_GATE_N_BOUNDARY',pin3:'net.GND',pin4:'net.INPUT_CONTROL_EN',pin5:'net.INPUT_LOGIC_VCC'}}/>,
 <R100 name="R2000" pcbX={-9} pcbY={-9} schX={-9} schY={-9} connections={{pin1:'net.INPUT_BIAS_1V41_REVIEW',pin2:'net.INPUT_LOGIC_VCC'}}/>,
 <C100n name="C2000" pcbX={-1} pcbY={-15} schX={-1} schY={-15} connections={{pin1:'net.INPUT_LOGIC_VCC',pin2:'net.GND'}}/>,
 <R100k name="R2001" pcbX={9} pcbY={-9} schX={9} schY={-9} connections={{pin1:'net.INPUT_CONTROL_EN',pin2:'net.GND'}}/>,
 <R1M name="R2002" pcbX={18} pcbY={1} schX={18} schY={1} connections={{pin1:'net.RAW_VBUS_BOUNDARY',pin2:'net.INPUT_OV_SENSE'}}/>,
 <R57k6 name="R2003" pcbX={18} pcbY={-4} schX={18} schY={-4} connections={{pin1:'net.INPUT_OV_SENSE',pin2:'net.GND'}}/>);
};
