# Compila mar.hlsl a mar.ps y tormenta.ps con el compilador que trae Windows
import ctypes as C, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); s=open('mar.hlsl','rb').read(); d=C.WinDLL('d3dcompiler_47.dll')
class M(C.Structure): _fields_=[('n',C.c_char_p),('v',C.c_char_p)]
def lee(p):
    v=C.cast(C.cast(p,C.POINTER(C.c_void_p))[0],C.POINTER(C.c_void_p)); f=C.WINFUNCTYPE(C.c_void_p,C.c_void_p)(v[3])(p); n=C.WINFUNCTYPE(C.c_size_t,C.c_void_p)(v[4])(p); return C.string_at(f,n)
for sal,mac in (('mar.ps',None),('tormenta.ps',(M*2)(M(b'TORMENTA',b'1'),M(None,None)))):
    b=C.c_void_p(); e=C.c_void_p(); r=d.D3DCompile(s,C.c_size_t(len(s)),b'mar',mac,None,b'main',b'ps_3_0',1<<15,0,C.byref(b),C.byref(e))
    if e: print(lee(e).decode(errors='replace'))
    if r<0: raise SystemExit(1)
    open(sal,'wb').write(lee(b)); print(sal,len(lee(b)))
