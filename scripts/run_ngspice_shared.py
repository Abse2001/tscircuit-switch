"""Run one SPICE deck using libngspice; no ngspice executable is required."""
import ctypes as C
import ctypes.util
import sys
import os
from pathlib import Path

messages=[]
@C.CFUNCTYPE(C.c_int,C.c_char_p,C.c_int,C.c_void_p)
def output(text,ident,user):
    messages.append(text.decode(errors='replace'))
    return 0
@C.CFUNCTYPE(C.c_int,C.c_int,C.c_bool,C.c_bool,C.c_int,C.c_void_p)
def stopped(status,immediate,quit_exit,ident,user):
    messages.append('controlled_exit '+str(status))
    return 0
lib=C.CDLL(C.util.find_library('ngspice')or'libngspice.so.0')
lib.ngSpice_Init.argtypes=[C.c_void_p]*7
lib.ngSpice_Init.restype=C.c_int
lib.ngSpice_Command.argtypes=[C.c_char_p]
lib.ngSpice_Command.restype=C.c_int
assert lib.ngSpice_Init(C.cast(output,C.c_void_p),C.cast(output,C.c_void_p),C.cast(stopped,C.c_void_p),None,None,None,None)==0
models=Path(os.environ.get('NGSPICE_CODEMODELS','/workspace/task-private/ngspice44/usr/lib/x86_64-linux-gnu/ngspice'))
for name in ['analog.cm','table.cm','spice2poly.cm','xtradev.cm']:
    path=models/name
    if path.exists():lib.ngSpice_Command(('codemodel '+str(path)).encode())
lib.ngSpice_Command(b'set ngbehavior=ps')
deck=Path(sys.argv[1]).resolve()
assert deck.exists()
assert not any(x.isspace()for x in str(deck)), 'Use a deck path without whitespace'
status=lib.ngSpice_Command(('source '+str(deck)).encode())
print('\n'.join(messages))
if status or any('Error:'in line or 'error:'in line or 'controlled_exit'in line for line in messages):
    raise SystemExit(1)
