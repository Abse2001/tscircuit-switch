import React, {Children, cloneElement, isValidElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from '../index';

const plan = JSON.parse(readFileSync('evidence/fabrication-rework/via-moves.json', 'utf8'));
function movePoint(point: any) {
  const move = plan.moves.find((m: any) => point.x === m.old_xy[0] && point.y === m.old_xy[1]);
  return move ? {...point, x: move.new_xy[0], y: move.new_xy[1]} : point;
}
function expand(value: React.ReactNode): React.ReactNode {
  if (!isValidElement(value)) return value;
  const element = value as React.ReactElement<any>;
  if (typeof element.type === 'function') return expand((element.type as any)(element.props));
  const props = {...element.props};
  if (element.type === 'via') {
    const moved = movePoint({x: props.pcbX, y: props.pcbY});
    props.pcbX = moved.x;
    props.pcbY = moved.y;
  }
  if (element.type === 'autoroutingphase' && props.pcbTracePaths) {
    props.pcbTracePaths = props.pcbTracePaths.map((path: any) => ({...path, route: path.route.map(movePoint)}));
  }
  return cloneElement(element, props, ...Children.toArray(props.children).map(expand));
}
export default () => expand(<Board/>);
