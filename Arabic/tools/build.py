"""Build the Portal 2 Arabic mod and install it as an extra DLC folder (portal2_dlc3).
usage: python -I tools/build.py [portal2 root]     (env P2AR_OUT overrides output dir)"""
import sys, os, re, json, struct, zlib
import arabic_reshaper
from bidi.algorithm import get_display
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import vpk
ROOT = sys.argv[1] if len(sys.argv)>1 else r"D:\SteamLibrary\steamapps\common\Portal 2"
OUT = os.environ.get("P2AR_OUT") or os.path.join(ROOT,"portal2_dlc3")
TR=os.path.abspath(os.path.join(HERE,'..','translations'))
if os.name=='nt' and not TR.startswith('\\\\?\\'): TR='\\\\?\\'+TR   # deep workspace paths exceed MAX_PATH
AR=re.compile('[\u0600-\u06FF]')
FONT='Tahoma'
LINE=48   # chars per caption line (Source wraps LTR, so we pre-wrap)
rs=arabic_reshaper.ArabicReshaper({'delete_harakat':False,'support_ligatures':True})

def vis(s):  # logical Arabic -> shaped visual (for an LTR, glyph-by-glyph renderer)
    return get_display(rs.reshape(s))

def wrap(s,n=LINE):
    out,cur=[], ''
    for w in s.split(' '):
        if cur and len(cur)+1+len(w)>n: out.append(cur); cur=w
        else: cur=(cur+' '+w) if cur else w
    if cur: out.append(cur)
    return out

TAG=re.compile(r'^((?:<[^>]*>)*)(.*)$', re.S)
def caption(s):
    if not AR.search(s): return s
    tags,body=TAG.match(s).groups()
    return tags+'<cr>'.join(vis(l) for l in wrap(body.replace('<cr>',' ')))

def ui(s):  # each \n-separated line is shaped on its own so line order stays top-to-bottom
    return '\\n'.join(vis(p) if AR.search(p) else p for p in s.split('\\n'))

def read_tokens(path):
    t=open(path,encoding='utf-16').read()
    return re.findall(r'^\s*"([^"]+)"\s+"((?:[^"\\]|\\.)*)"',t,re.M)

def compile_vccd(items, path):
    BS=8192; blocks=[bytearray()]; dirs=[]
    for k,v in items:
        data=(v+'\0').encode('utf-16le')
        if len(blocks[-1])+len(data)>BS: blocks.append(bytearray())
        b=blocks[-1]; dirs.append((zlib.crc32(k.lower().encode())&0xffffffff,len(blocks)-1,len(b),len(data))); b+=data
    hdr=24+12*len(dirs); do=(hdr+511)//512*512
    with open(path,'wb') as f:
        f.write(struct.pack('<4s5i',b'VCCD',1,len(blocks),BS,len(dirs),do))
        for d in dirs: f.write(struct.pack('<IiHH',*d))
        f.write(b'\0'*(do-hdr))
        for b in blocks: f.write(bytes(b)+b'\0'*(BS-len(b)))

def write_loc(tokens, lang, path):
    with open(path,'w',encoding='utf-16') as f:
        f.write('"lang"\n{\n"Language" "%s"\n"Tokens"\n{\n'%lang)
        for k,v in tokens: f.write('"%s"\t"%s"\n'%(k,v))
        f.write('}\n}\n')

from prep import split  # same tag/speaker splitter used to make the chunks
SPEAKER_AR={'GLaDOS':'جلادوس','Wheatley':'ويتلي','Defective Turret':'البرج المعيب','Turret':'البرج',
            'Core 1':'النواة 1','Core 2':'النواة 2','Core 3':'النواة 3','Announcer':'المذيع',
            'Cave Johnson':'كيف جونسون','Caroline':'كارولاين'}
res=os.path.join(OUT,'resource'); os.makedirs(res,exist_ok=True)
subs={}
for f in sorted(os.listdir(TR)):
    if f.startswith(('subs_','cc_')) and f.endswith('.json'):
        for k,v in json.load(open(os.path.join(TR,f),encoding='utf-8')).items():
            if v and v.strip(): subs[k.lower()]=v.strip()
def assemble(orig, body_ar):
    tags,spk,_=split(orig)
    return tags+((SPEAKER_AR.get(spk,spk)+': ') if spk else '')+body_ar
# --- captions: base game + DLC2 merged, both subtitle & closecaption variants
n=0
for name in ['subtitles','closecaption']:
    merged={}
    for d in ['portal2','portal2_dlc1','portal2_dlc2']:
        p=os.path.join(ROOT,d,'resource','%s_english.txt'%name)
        if os.path.exists(p):
            for k,v in read_tokens(p):
                if k.lower()!='language': merged[k]=v
    items=[]
    for k,v in merged.items():
        a=subs.get(k.lower())
        if a and name=='subtitles': n+=1
        items.append((k, caption(assemble(v,a)) if a else v))
    compile_vccd(items, os.path.join(res,'%s_english.dat'%name))
    if name=='subtitles': compile_vccd(items, os.path.join(res,'portal2dlc2_english.dat'))
# --- UI text
uij=json.load(open(os.path.join(TR,'ui.json'),encoding='utf-8'))
for f in sorted(os.listdir(TR)):   # ui_<file>_NNN.json, <file> = basemodui | portal2 | basemodui_tu
    m=re.match(r'ui_(.+)_\d{3}\.json$',f)
    if m: uij.setdefault(m.group(1),{}).update(json.load(open(os.path.join(TR,f),encoding='utf-8')))
upd_res=os.path.join(ROOT,'update','resource')
UI_FILES=[('basemodui','portal2_dlc2/resource/basemodui_english.txt',res),
          ('portal2','portal2_dlc2/resource/portal2_english.txt',res),
          # 'update' always outranks DLC folders, so this one is replaced in place (backup kept)
          ('basemodui_tu','update/resource/basemodui_tu_english.txt',upd_res)]
nui=0
for fname,src,dst in UI_FILES:
    tr={k.lower():v for k,v in uij.get(fname,{}).items() if v and v.strip()}
    if not tr: continue
    srcp=os.path.join(ROOT,src)
    if dst==upd_res:
        bak=srcp+'.bak_ar'
        if not os.path.exists(bak): open(bak,'wb').write(open(srcp,'rb').read())
        srcp=bak
    t=open(srcp,encoding='utf-16').read()
    def sub(m):
        global nui
        k=m.group(2).lower()
        if k not in tr: return m.group(0)
        nui+=1
        return m.group(1)+ui(tr[k]).replace('"',"'")+'"'
    t=re.sub(r'^(\s*"([^"]+)"\s+")((?:[^"\\]|\\.)*)"',sub,t,flags=re.M)  # keep file intact, swap values only
    open(os.path.join(dst,'%s_english.txt'%fname),'w',encoding='utf-16').write(t)
print('translated UI strings:',nui)
# --- fonts: swap Latin-only fonts for one with Arabic presentation forms
pak=os.path.join(ROOT,'portal2','pak01_dir.vpk')
for s in ['clientscheme.res','basemodui_scheme.res']:
    t=vpk.extract(pak,'resource/'+s).decode('utf-8','replace')
    t=re.sub(r'("name"\s+)"(UniversLTStd-[A-Za-z]+|Trade Gothic Bold|Verdana|Trebuchet MS)"', r'\1"%s"'%FONT, t)
    open(os.path.join(res,s),'w',encoding='utf-8').write(t)
gi=open(os.path.join(ROOT,'portal2_dlc2','gameinfo.txt'),encoding='utf-8').read()
open(os.path.join(OUT,'gameinfo.txt'),'w',encoding='utf-8').write(gi)
open(os.path.join(OUT,'steam.inf'),'w').write(open(os.path.join(ROOT,'portal2_dlc2','steam.inf')).read())
print('built',OUT,'translated captions:',n)
