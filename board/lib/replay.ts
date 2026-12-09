// A routing phase whose result is saved. The custom planners of this repo route through tscircuit's algorithmFn
// interface; in the checked build each handed tscircuit a list of traces (pcb_trace_id, source_trace_id, connection
// name, route). This gives the phase that same list again, so tscircuit lays the same copper with the same ids.
export const replay = (traces: any[]) => async (_input: any) => {
  const done: Array<(event: any) => void> = []
  return {
    on(event: string, cb: (event: any) => void) {
      if (event === "complete") done.push(cb)
    },
    start() {
      for (const cb of done) cb({ type: "complete", traces: structuredClone(traces) })
    },
    stop() {},
  }
}
