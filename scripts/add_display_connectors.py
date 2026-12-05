"""Place supplier-imported connectors for the user-selected RGB/CTP assembly.
Unimplemented bridge/bias nets remain explicit boundaries; no DSI-to-RGB shortcuts.
"""
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
lcd={1:'LCD_LED_A',2:'LCD_LED_A',3:'LCD_LED_K',4:'LCD_LED_K',5:'GND',6:'LCD_VCOM',7:'LCD_DVDD',8:'LCD_MODE',9:'LCD_DE',10:'LCD_VSYNC',11:'LCD_HSYNC',36:'GND',37:'LCD_DCLK',38:'GND',39:'LCD_LR',40:'LCD_UD',41:'LCD_VGH',42:'LCD_VGL',43:'LCD_AVDD',44:'LCD_RESET_N',46:'LCD_VCOM',47:'LCD_DITHB',48:'GND'}
for start,color in [(12,'B'),(20,'G'),(28,'R')]:
 for off in range(8):lcd[start+off]=f'LCD_{color}{7-off}'
touch={1:'GND',2:'CTP_SDA',3:'CTP_SCL',4:'CTP_RESET',5:'CTP_INT',7:'CTP_VDD',8:'CTP_VDD',9:'GND',10:'GND'}
entries=[('J120','HC_FPC_0_5_50P_CSH20','C19273957',-1.45,-22,50,lcd,[45,49,50]),('J121','HC_FPC_0_5_10P_FHH10','C49166976',71.57,-4,10,touch,[6])]
rows=[];manifest=[]
for ref,mpn,part,x,y,n,nets,nc in entries:
 src=(ROOT/f'imports/{mpn}.tsx').read_text();fp=src.split('footprint={',1)[1].split('      cadModel=',1)[0].strip();assert fp.endswith('}');fp=fp[:-1]
 # Supplier drawing specifies 0.35 +/-0.05 mm display lands; keep nominal rather than library minimum.
 if ref=='J120':fp=fp.replace('width="0.2999994mm"','width="0.35mm"')
 fp=fp.replace('text="{NAME}"',f'text="{ref}"')
 cad=src.split('cadModel={',1)[1].split('      {...props}',1)[0].strip();assert cad.endswith('}');cad=cad[:-1]
 labels={f'pin{i}':[nets.get(i,f'NC_{i}' if i<=n else f'MOUNT_{i}'),f'pin{i}'] for i in range(1,n+3)}
 connections={f'pin{i}':'net.'+net for i,net in nets.items()}
 layer='bottom' if ref=='J120' else 'top'
 rows.append(f'<chip name="{ref}" noSchematicRepresentation pcbX={{{x}}} pcbY={{{y}}} layer="{layer}" manufacturerPartNumber={json.dumps(mpn.replace("HC_FPC_0_5_50P_CSH20","HC-FPC-0.5-50P-CSH20").replace("HC_FPC_0_5_10P_FHH10","HC-FPC-0.5-10P-FHH10"))} supplierPartNumbers={{{{"jlcpcb":["{part}"]}}}} pinLabels={{{json.dumps(labels)}}} connections={{{json.dumps(connections)}}} footprint={{{fp}}} cadModel={{{cad}}} />')
 pads=[]
 for line in fp.splitlines():
  if '<smtpad ' not in line:continue
  get=lambda key:float(re.search(key+r'="([-\d.]+)mm"',line).group(1))
  pin=int(re.search(r'pin(\d+)',line).group(1));pads.append({'pin':pin,'local_x':get('pcbX'),'local_y':get('pcbY'),'width':get('width'),'height':get('height')})
 manifest.append({'name':ref,'jlcpcb':part,'mpn':mpn.replace('HC_FPC_0_5_50P_CSH20','HC-FPC-0.5-50P-CSH20').replace('HC_FPC_0_5_10P_FHH10','HC-FPC-0.5-10P-FHH10'),'x':x,'y':y,'layer':layer,'pins':n,'pin_nets':nets,'intentional_nc':nc,'mounting_pads_unassigned':[n+1,n+2],'pads':pads,'mechanical_status':'Provisional fold-back placement; mating/contact orientation and CAD assembly still unqualified'})
s=(ROOT/'index.tsx').read_text();start='    {/* DISPLAY_CONNECTORS_BEGIN */}';end='    {/* DISPLAY_CONNECTORS_END */}'
if start in s:s=s[:s.index(start)]+s[s.index(end)+len(end):]
block=start+'\n'+'\n'.join(rows)+'\n'+end+'\n';s=s.replace('    {/* ROUTING_PHASES_BEGIN */}',block+'    {/* ROUTING_PHASES_BEGIN */}')
(ROOT/'index.tsx').write_text(s)
(ROOT/'evidence/display/connector-placement.json').write_text(json.dumps({'selected_panel':'ER-TFT070-6 + ER-TPC070-6','source':'Supplier display page 9 and capacitive-touch drawing pin table','components':manifest,'hardware_accepted':False},indent=2)+'\n')
print('Added 50-pin RGB J120 and 10-pin capacitive-touch J121 with separate, unpowered interface nets')
