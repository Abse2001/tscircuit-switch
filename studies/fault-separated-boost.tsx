// Isolated retune; separates normal/fault criteria, installs no protection or carrier source.
import React,{Children,cloneElement,isValidElement}from'react';
import Base from './precision-boost-5v';
import {RT0603BRD075K76L}from'../imports/RT0603BRD075K76L';
function replace(v:React.ReactNode):React.ReactNode{
 if(!isValidElement(v))return v;const e=v as React.ReactElement<any>;
 if(e.props.name==='R1941')return <RT0603BRD075K76L {...e.props}/>;
 return cloneElement(e,{},...Children.toArray(e.props.children).map(replace));
}
export default()=>replace(Base());
