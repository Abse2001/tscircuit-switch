"""Inspect actual codec USB copper and the bounded inner2 reference change."""
import os,json
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR','/tmp/switch-matplotlib')
os.environ.setdefault('XDG_CACHE_HOME','/tmp/switch-font-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch,Circle
from matplotlib.path import Path as MP
from shapely.geometry import Polygon,LineString,box
from shapely.geometry.polygon import orient
from local_routing_context import pad_shape

R=Path(__file__).resolve().parents[1];D=R/'dist/audio-usb-pair'
j=json.loads((D/'circuit.json').read_text());ns={x['source_net_id']:x['name']for x in j if x['type']=='source_net'}
names={x['source_component_id']:x['name']for x in j if x['type']=='source_component'}
regions=[('Codec USB',(26,32,-11,-3))]

def fill(ax,g,color,z):
    if g.is_empty:return
    a,b,c,d=g.bounds
    if c<viewport.bounds[0]or a>viewport.bounds[2]or d<viewport.bounds[1]or b>viewport.bounds[3]:return
    if not viewport.covers(g):g=g.intersection(viewport)
    if g.is_empty:return
    if g.geom_type!='Polygon':
        for p in g.geoms:fill(ax,p,color,z)
        return
    g=orient(g,1);v=[];c=[]
    for ring in [g.exterior,*g.interiors]:
        a=list(ring.coords);v+=a;c+=[MP.MOVETO]+[MP.LINETO]*(len(a)-2)+[MP.CLOSEPOLY]
    ax.add_patch(PathPatch(MP(v,c),facecolor=color,edgecolor='none',zorder=z))

fig,axs=plt.subplots(3,1,figsize=(9,16),squeeze=False,layout='constrained')
for col,(name,(xmin,xmax,ymin,ymax))in enumerate(regions):
    for row,layer in enumerate(['top','inner2','bottom']):
        ax=axs[row,col]
        viewport=box(xmin,ymin,xmax,ymax)
        for x in j:
            if x['type']=='pcb_copper_pour'and x['layer']==layer and ns.get(x.get('source_net_id'))in ['GND','CTRL_3V3']:
                b=x['brep_shape'];fill(ax,Polygon([(p['x'],p['y'])for p in b['outer_ring']['vertices']],
                    [[(p['x'],p['y'])for p in h['vertices']]for h in b.get('inner_rings',[])]),'#e3f0e2'if ns[x['source_net_id']]=='GND'else'#ffe8d1',0)
            elif x['type'] in ['pcb_smtpad','pcb_plated_hole'] and layer in x.get('layers',[x.get('layer')]):
                fill(ax,pad_shape(x),'#858585',2)
            elif x['type']=='pcb_trace':
                added=x['pcb_trace_id'].startswith(('audio_pair_',))
                ground=False
                for a,b in zip(x['route'],x['route'][1:]):
                    if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']==layer and(a['x'],a['y'])!=(b['x'],b['y']):
                        fill(ax,LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2),'#438e4c'if ground else'#2171b5'if added else'#c8c8c8',4 if added else 1)
            elif x['type']=='pcb_via'and xmin-.5<=x['x']<=xmax+.5 and ymin-.5<=x['y']<=ymax+.5:
                added=x.get('pcb_trace_id','').startswith(('audio_pair_',))
                ground=ns.get(x.get('source_net_id'))=='GND'and x.get('source_net_id')is not None
                ax.add_patch(Circle((x['x'],x['y']),x['outer_diameter']/2,facecolor='#438e4c'if ground else'#2171b5'if added else'#bbb',zorder=5))
                ax.add_patch(Circle((x['x'],x['y']),x['hole_diameter']/2,facecolor='white',zorder=6))
        for p in j:
            if p['type']=='pcb_component' and p['source_component_id']in names and p['layer']==layer and xmin<=p['center']['x']<=xmax and ymin<=p['center']['y']<=ymax:
                ax.text(p['center']['x'],p['center']['y'],names[p['source_component_id']],fontsize=7,ha='center',zorder=10,bbox={'facecolor':'white','alpha':.8,'edgecolor':'none','pad':.3})
        if layer=='inner2':
            cfg=json.loads((R/'evidence/controller/audio-usb/pair-plan.json').read_text())['candidate']
            for sign in [-1,1]:
                x=cfg['core_center_x_mm']+sign*cfg['coupled_center_pitch_mm']/2
                ax.plot([x,x],cfg['coupled_core_y_mm'],'--',color='#2171b5',linewidth=1,zorder=8)
        ax.set(xlim=(xmin,xmax),ylim=(ymin,ymax),title=name+' — '+layer,xlabel='x (mm)',ylabel='y (mm)')
        ax.set_aspect('equal');ax.grid(alpha=.15)
fig.suptitle('Codec USB local pair — actual native copper and connected GND reference',fontsize=15)
fig.supxlabel('Blue: new USB. Green: GND. Orange: CTRL 3V3. Gray: prior copper. Dashed: bottom pair projection. Impedance/USB compliance unqualified.',fontsize=9)
fig.savefig(D/'audio-usb-reference-layers.png',dpi=170)
fig.savefig(D/'audio-usb-reference-layers.svg')
p=D/'audio-usb-reference-layers.svg';p.write_text('\n'.join(s.rstrip()for s in p.read_text().splitlines())+'\n')
plt.close(fig)
