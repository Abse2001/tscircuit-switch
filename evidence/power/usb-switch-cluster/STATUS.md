# Inactive, incomplete switch-control research

No board from this15-path study is accepted. Normal `studies/usb-switch-cluster.tsx` rendering requires all15paths and sixnets and refuses the incomplete plan. The accepted continuation is separately `studies/usb-audio-supply-clock.tsx`.

The first seven supply paths were found and saved as a hash-pinned seed. They are reused alongside six newly routed clock branches in that separate candidate; they are not presented here as a complete15-path board.

R205.1→U10.39 on USB_PORT6_POWER_EN did not complete in the tested top-only, two-via outer/inner-layer or four-via searches. The frozen logs retain exact layer sets, widths, node counts and search bounds/time. The local±4mm diagnostic found no one-via escape from U10.39 at.15mm or.10mm, while R205.1 could escape. These are bounded failures, not a proof that no route exists. Investigate the actual hub strap/bypass fanout and broader coordinated rework rather than applying partial control traces.

The second planner's receipt-writing path raised NameError after its failed search because no newly successful iteration had initialized `out`. That reporting bug is corrected in the retained planner; the failed search was not silently rerun or promoted. The four-via trial log records both failure and reporting exception. No existing board copper was changed by these research runs.

Unused, unexecuted full-board verification/plot skeletons were removed. The guarded study, geometric planner, frozen supply seed, incomplete paths, both search logs and local-escape diagnostic remain for useful future work. The proven parent is commit6509c7c, native SHA2561e9947d9813900e95ed9e5e440e2094ec45a5bc1676fc1f0d1f6957e5038a429.
