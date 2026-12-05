import React,{Children,cloneElement} from "react";
import Board from "./controller-ground-repair";
const moves={"C605": {"pcbX": -5.024936, "pcbY": -14.299929, "pcbRotation": 180}, "C609": {"pcbX": 2.999948, "pcbY": -23.325063, "pcbRotation": 0}};
export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children).map((child:any)=>moves[child.props?.name as keyof typeof moves]?cloneElement(child,moves[child.props.name as keyof typeof moves]):child));};
