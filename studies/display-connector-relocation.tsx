import React, {Children, cloneElement, isValidElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from './fabrication-via-rework';
const plan = JSON.parse(readFileSync('evidence/display-relocation/placement-plan.json', 'utf8'));
const dx = plan.new_xy[0] - plan.old_xy[0];
const dy = plan.new_xy[1] - plan.old_xy[1];
export default () => {
  let components = 0, paths = 0, deferred = 0;
  function transform(value: React.ReactNode): React.ReactNode {
    if (!isValidElement(value)) return value;
    const e = value as React.ReactElement<any>;
    const props = {...e.props};
    if (props.name === 'J120' && e.type === 'chip') {
      if (props.layer !== 'bottom' || props.pcbY !== -22) throw new Error('Unexpected J120 baseline');
      props.pcbX += dx; props.pcbY += dy; components++;
    }
    if (e.type === 'autoroutingphase' && props.pcbTracePaths) {
      if (props.name === "display-connector-local-ties") {
        props.connections = props.connections.filter((c: string) => ![".J120 > .pin6", ".J120 > .pin46"].includes(c));
        props.pcbTracePaths = props.pcbTracePaths.filter((p: any) => {
          if (p.connection === ".J120 > .pin6") { deferred++; return false; }
          return true;
        });
      }
      props.pcbTracePaths = props.pcbTracePaths.map((p: any) => {
        if (!p.connection.startsWith('.J120 >')) return p;
        paths++;
        return {...p, route: p.route.map((v: any) => ({...v, x: v.x + dx, y: v.y + dy}))};
      });
    }
    return cloneElement(e, props, ...Children.toArray(props.children).map(transform));
  }
  const result = transform(Board()) as React.ReactElement<any>;
  if (components !== 1 || paths !== 2 || deferred !== 1) throw new Error(`Unexpected relocation scope: ${components} components, ${paths} paths`);
  return cloneElement(result, {}, ...Children.toArray(result.props.children),
    <autoroutingphase name="relocated-display-vcom" phaseIndex={68} connections={[".J120 > .pin6", ".J120 > .pin46"]} pcbTracePaths={JSON.parse(readFileSync("evidence/display-relocation/vcom-route.json", "utf8"))}/>);
};
