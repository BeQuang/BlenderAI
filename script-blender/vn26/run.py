import sys,importlib,traceback
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from kit import *
bpy.context.preferences.filepaths.save_version=0
args=sys.argv[sys.argv.index('--')+1:]
for module in args[0].split(','): importlib.import_module(module).register()
errors=[]
for key in jobs:
    if len(args)>1 and not any(q in key for q in args[1:]):continue
    print('START',key,flush=True)
    try:
        for far in (False,True):build(key,far)
        print('OK',key,flush=True)
    except Exception:
        traceback.print_exc()
        errors.append(key)
print('ERRORS',errors,flush=True)
if errors:raise RuntimeError(errors)
