# Current JLC four-layer stackup parameters — not impedance acceptance

Public parameter queries captured on 2026-12-05 without account credentials, cookies, or an order. `public-parameters.json` contains four selected stackups, outer differential model parameters, copper/mask configurations, query arguments and full response hashes. Only physical/model fields and public model/stack identifiers are retained; raw responses are not committed.

Primary public sources:

- [Current stackup page](https://jlcpcb.com/impedance)
- [Current calculator](https://jlcpcb.com/pcb-impedance-calculator)
- [Calculator guide, updated November 10, 2026](https://jlcpcb.com/help/article/user-guide-to-the-jlcpcb-impedance-calculator)

The current public API identifies `JLC04161H-7628` as Standard, finished thickness 1.59 mm ±10%, in the nominal 1.6 mm / 1 oz outer / 0.5 oz inner selection. Its outer-to-adjacent-plane prepreg is **0.2104 mm, Er4.4**, symmetric above and below the core. The 3313 and 1080 options instead show 0.0994 mm/Er4.1 and 0.0764 mm/Er3.91. A generic “1.6 mm FR4” setting does not distinguish these. No order stackup or quote has been selected; the existing nominal 1.6 mm board geometry is unchanged.

There is a current **parameter discrepancy**. The guide/static model defaults use 1.2/0.6/1.2 mil mask and a 0.7 mil base-to-top width reduction. The live configuration returned by the public API, selected using the current frontend's rules, gives **1.0/0.6/1.0 mil mask, 0.5 mil width reduction and 1.6 mil conductor thickness** for 1 oz outer copper with preferred 0.5 oz base. The generic page says core Er4.6; the selected 7628 API stack shows Er4.38 for its core. The external differential pair's immediate dielectric is the prepreg, not that core. Record these distinctions rather than silently mixing models.

Current frontend selection was inspected in public asset `https://assets.jlcpcb.com/web-resources/ssr/js/5fb037102da81c1b1e81.js`: match system copper weight and outer/inner layer type, then prefer the 0.5 oz base entry if several match; obtain thickness/taper and mask values from those configurations. The same frontend uses `DiffEdgeCoupledCoatedMicrostrip1B` for a coated noncoplanar outer pair. This is observed calculator behavior, not a fabrication contract or a result for our board.

A result-channel connection to the frontend's advertised `wss://tools.jlc.com/jlcTools/webSocket/` endpoint failed with **HTTP503, upstream connection timeout**. The trial stopped before submitting any calculation request. No impedance result was received, and there is no 90 Ω claim for the existing 0.30 mm / 0.15 mm local codec pair or any longer USB pair. A future calculation must also account for actual same-layer nearby copper and reference boundaries; a uniform infinite-plane model alone does not validate the bounded local GND patch or via transitions. No user login is needed for the independent routing work.

Reproduce public parameter capture (network read-only; refreshes this dated evidence):

```sh
/workspace/switch-python/bin/python scripts/capture_jlc_stackup.py
```

The earlier `evidence/fabrication-profile.json` remains a working cost target, not a verified reference-board recovery, selected controlled-impedance stackup, fabrication quote, or order acceptance. No electrical, mechanical, channel, hardware, or order-ready status changed.
