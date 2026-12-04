# Screen selection: price priority, 4 December 2026

User requested the cheapest screen fitting the handheld size with good resolution.

Current recovered candidate: EastRising ER-TFT6.95-1, 6.95-inch IPS MIPI DSI bare panel.
https://www.buydisplay.com/6-95-inch-ips-tft-lcd-display-1024x600-pixels-with-mipi-interface

Correction: landscape resolution is 1024 x 600, NOT 1600 x 1024. The indexed vendor page lists $19.99 single-unit, excluding shipping and optional connector. It lists 300 cd/m2, JD9365, no touch option and 31-pin 0.3mm FPC. The direct live page returned HTTP403, so current checkout price and stock are unconfirmed.

Landscape panel outline: 162.45 x 94.90mm. Active area: 152.37 x 89.28mm. The 236 x 96mm PCB outline leaves only1.10mm total vertical difference to the panel outline; this is NOT an accepted bezel/enclosure fit. Panel thickness, flex exit and bend radius, glass support and corner clearances require the exact drawing. 1024x600 is a budget-resolution compromise for a Linux desktop, not a claim of 720p.

Alternative indexed vendor listing: IPS7inch1024x600 with mini-HDMI board, $28.97 base, options and shipping extra:
https://www.buydisplay.com/ips-7-inch-1024x600-display-mini-hdmi-board-for-raspberry-pi

An HDMI kit consumes a display output and adds a board/cable/clearance requirement; it is not a drop-in substitute for the planned DSI path. External HDMI capability and simultaneous-display support require review. Bare-panel total cost must include display rails, backlight circuit, FPC, Linux initialization and any touchscreen overlay.

Decision: keep the low-cost6.95-inch candidate provisional while comparing near7-inch IPS options. Do not order or lock mechanical placement until DSI electrical compatibility, driver, dimensions and total cost are verified. No display circuitry changed in this recovery increment.

## Cheaper candidates found

- ER-TFT070-6: 7inch1024x600, RGB50pin, indexed base$15.53. https://www.buydisplay.com/7-inch-50-pin-lcd-display-1024x600-optl-capacitive-touch-panel-rgb
- ER-TFT070A2-6: 7inch1024x600IPS,600nits, RGB50pin, indexed base$18.33,164.90x100.00x3.5mm. https://www.buydisplay.com/7-inch-1024x600-ips-tft-lcd-display-high-brightness-full-viewing-angle

Prices exclude optional touch/connector/shipping and live checkout remains unverified. RGB panels are not drop-in DSI replacements. A common CM4/RK3566 interface bridge or HDMI board could erase the panel-price savings; exact bridge BOM, Linux driver and external-HDMI preservation remain open. The100mm panel height also exceeds the96mm carrier height. Do not silently select the cheaper panel or claim mechanical fit. Compare total system cost first.
