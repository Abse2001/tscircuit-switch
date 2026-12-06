// Independent higher-threshold backup for the bias reference, not an approval.
import React,{Children,cloneElement}from'react';import Base from'./pd-independent-control';import{TLV431AIDBZR}from'../imports/TLV431AIDBZR';import{A_0402WGF1003TCE as R100k}from'../imports/models/C25741';
export default()=>{const b=Base()as React.ReactElement<any>;return cloneElement(b,{},...Children.toArray(b.props.children),
 <TLV431AIDBZR name="U201" pcbX={-14} pcbY={-13} schX={-14} schY={-13} connections={{pin1:'net.INPUT_BACKUP_REF_SENSE',pin2:'net.INPUT_BIAS_1V41_REVIEW',pin3:'net.GND'}}/>,
 <R100k name="R2020" pcbX={-20} pcbY={-8} schX={-20} schY={-8} connections={{pin1:'net.INPUT_BIAS_1V41_REVIEW',pin2:'net.INPUT_BACKUP_REF_SENSE'}}/>,
 <R100k name="R2021" pcbX={-20} pcbY={-13} schX={-20} schY={-13} connections={{pin1:'net.INPUT_BACKUP_REF_SENSE',pin2:'net.GND'}}/>);};
