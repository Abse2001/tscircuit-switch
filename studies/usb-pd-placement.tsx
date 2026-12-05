import React,{Children,cloneElement,isValidElement} from 'react';
import Main from './baselines/1.0.11';
import Controller from './usb-pd-controller';
// Isolated placement study; no promotion until circuit/power-path and complete-layout checks.
export const locations:Record<string,[number,number]>={"U90": [5.3, 41], "C1900": [0.8, 38.5], "C1901": [0.8, 41.5], "C1902": [0.8, 43], "C1903": [0.8, 40], "R1900": [10, 39], "R1901": [10, 41], "R1902": [10, 43], "R1903": [10, 45], "R1904": [5, 45.5]};
export const rotations:Record<string,number>={"U90": 0, "C1900": 180, "C1901": 180, "C1902": 180, "C1903": 180, "R1900": 180, "R1901": 180, "R1902": 180, "R1903": 180, "R1904": 0};
export default()=>{const base=Main();const additions=Children.toArray(Controller().props.children).map(child=>{
 if(!isValidElement(child))return child;const element=child as React.ReactElement<any>;const pos=locations[element.props.name];
 if(!pos)throw Error('Unspecified PD placement '+element.props.name);
 return cloneElement(element,{key:`pd-study-${element.props.name}`,pcbX:pos[0],pcbY:pos[1],pcbRotation:rotations[element.props.name],noSchematicRepresentation:true});
 });return cloneElement(base,{},...Children.toArray(base.props.children),...additions);
};
