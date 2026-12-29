import struct,sys,os
def read_dir(path):
    f=open(path,'rb'); sig,ver,treesize=struct.unpack('<III',f.read(12))
    if ver==2: f.read(16)
    hdr=f.tell(); ents={}
    def rs():
        b=b''
        while (c:=f.read(1))!=b'\0': b+=c
        return b.decode('latin1')
    while (ext:=rs()):
        while (d:=rs()):
            while (n:=rs()):
                crc,pre,arch,off,ln,term=struct.unpack('<IHHIIH',f.read(18))
                predata=f.read(pre)
                p=(d.strip()+'/' if d.strip() else '')+n+'.'+ext
                ents[p.lower()]=(arch,off,ln,predata)
    return ents,hdr+treesize,f
def extract(dirpath,name):
    ents,dend,f=read_dir(dirpath); arch,off,ln,pre=ents[name.lower()]
    if arch==0x7fff: f.seek(dend+off); return pre+f.read(ln)
    a=dirpath.replace('_dir.vpk','_%03d.vpk'%arch)
    with open(a,'rb') as g: g.seek(off); return pre+g.read(ln)
if __name__=='__main__':
    ents,_,_=read_dir(sys.argv[1])
    for k in ents:
        if sys.argv[2] in k: print(k)
