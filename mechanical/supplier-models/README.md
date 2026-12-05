# Verified supplier geometry

These 37 OBJ files are exact copies of the engineering meshes identified by the supplier receipts in `evidence/cad-recovery/supplier-load-verification.json` and `additional-model.json`. The 71 receipt records reuse 37 distinct supplier UUIDs. `evidence/cad-recovery/bundled-supplier-geometry.json` records every local path, supplier URL, byte count and SHA256. Total geometry size: 15,005,606 bytes.

The bundle contains design geometry only. It contains no account credentials, cookies, tokens or other session state. CAD verification scripts resolve the existing design's supplier references to these local files and assert the original hashes before loading them. The separate exact Bourns SRN3015 model is in `mechanical/SRN3015-bourns.obj`; the manufacturer panel geometry is retained separately.

This makes the currently available meshes reproducible after a workspace reset. It does not repair or verify remote viewer/CDN delivery. J30/APCI0146-P001A/C841645 remains missing; no substitute model is included or counted. Model loading alone does not qualify folded cables, enclosure fit, STEP roundtrip or hardware acceptance.
