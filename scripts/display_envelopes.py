"""Nominal panel-vs-PCB envelope study; not an enclosure or collision check."""
import json,html
from pathlib import Path
root=Path(__file__).resolve().parents[1]
board=next(x for x in json.loads((root/'dist/reconstructed.circuit.json').read_text()) if x['type']=='pcb_board')
panels=[
 dict(part='ER-TFT070-6',width=164.86,height=99.96,price=15.53,interface='RGB 50-pin',brightness=400,contrast='500:1',url='https://www.buydisplay.com/7-inch-50-pin-lcd-display-1024x600-optl-capacitive-touch-panel-rgb'),
 dict(part='ER-TFT070A2-6',width=164.90,height=100.00,price=18.33,interface='RGB 50-pin IPS',brightness=600,contrast='800:1',url='https://www.buydisplay.com/7-inch-1024x600-ips-tft-lcd-display-high-brightness-full-viewing-angle'),
 dict(part='ER-TFT6.95-1',width=162.45,height=94.90,price=19.99,interface='MIPI DSI IPS',brightness=300,contrast='800:1',url='https://www.buydisplay.com/6-95-inch-ips-tft-lcd-display-1024x600-pixels-with-mipi-interface')]
for p in panels:
 p['centered_vertical_margin_mm']=round((board['height']-p['height'])/2,3)
 p['centered_horizontal_margin_mm']=round((board['width']-p['width'])/2,3)
report={'project':'tscircuit-switch','status':'nominal unqualified envelope comparison','source_date':'2026-12-04','source_basis':'Vendor indexed listings retrieved 2026-12-04; crawled 2-3 months earlier. Live checkout and exact mechanical drawings unverified.','board_mm':{'width':board['width'],'height':board['height']},'panels':panels,'limitations':['Centered placement is illustrative, not accepted placement.','Panel can overhang a PCB; taller panel does not by itself require a larger PCB. Enclosure must accommodate it.','Flex tail, touch glass, mounting, dimensional tolerances, component and control collisions, thickness and cooling are not qualified.','RGB and MIPI are different interfaces. No shared CM4/RK3566 display implementation has passed validation.','Prices are bare base listings excluding optional touch, connector, interface circuitry and shipping.']}
(root/'dist/display-envelope-study.json').write_text(json.dumps(report,indent=2)+'\n')
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 1180" role="img" aria-label="Three nominal screen outlines over the 236 by 96 millimeter PCB"><rect width="960" height="1180" fill="#0b1119"/><style>text{font-family:Arial,sans-serif;fill:#e7eef6}.small{font-size:16px}.title{font-size:24px;font-weight:bold}</style><text x="36" y="42" class="title">tscircuit Switch — nominal screen envelopes</text><text x="36" y="71" class="small">Same scale for all panels. PCB outline in blue; panel outline in amber.</text>']
for i,p in enumerate(panels):
 y=120+i*330
 s.append(f'<text x="36" y="{y}" class="title">{p["part"]} · {p["width"]:.2f} × {p["height"]:.2f} mm</text>')
 points=' '.join(f'{480+v["x"]*3},{y+170-v["y"]*3}' for v in board['outline'])
 s.append(f'<polygon points="{points}" fill="#133448" stroke="#78cfff" stroke-width="2"/>')
 s.append(f'<rect x="{480-p["width"]*1.5}" y="{y+170-p["height"]*1.5}" width="{p["width"]*3}" height="{p["height"]*3}" fill="#f2b45e" fill-opacity=".13" stroke="#f2b45e" stroke-width="2"/>')
 m=p['centered_vertical_margin_mm']
 msg=f'{abs(m):.2f} mm '+('panel overhang' if m<0 else 'PCB margin')+' at each top/bottom edge when centered'
 s.append(f'<text x="480" y="{y+170}" text-anchor="middle" class="small">{html.escape(msg)}</text>')
s+=['<text x="36" y="1130" class="small">Panel overhang can be valid above a PCB. Enclosure, flex and controls still need checking.</text><text x="36" y="1156" class="small">Dimensions from vendor listings; no accepted assembly placement or mechanical fit is implied.</text></svg>']
(root/'dist/display-envelope-study.svg').write_text(''.join(s))
print(json.dumps({'vertical_margins_mm':{p['part']:p['centered_vertical_margin_mm'] for p in panels}}))
