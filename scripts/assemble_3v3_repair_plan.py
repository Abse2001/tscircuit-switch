import json
from pathlib import Path
R=Path(__file__).resolve().parents[1];d=R/'evidence/controller';w=json.load(open(d/'ctrl-3v3-west-rework-paths.json'));h=json.load(open(d/'ctrl-3v3-haptic-rework-paths.json'));assert w['status']==h['status']=='JOINT_GEOMETRY_NATIVE_CHECKS_PENDING' and w['baseline_sha256']==h['baseline_sha256'];w['paths']+=h['paths'];w['signal_changes']+=h['signal_changes'];w['trace_id_prefix']='signal_repair_ctrl_3v3';(d/'ctrl-3v3-signal-repair-paths.json').write_text(json.dumps(w,indent=2)+'\n')
