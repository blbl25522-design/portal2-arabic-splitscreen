"""Filter work/ui_basemodui_*.txt down to tokens the game actually references
(.res/.txt/.nut in the VPKs and loose files, plus strings in the DLLs). Rewrites
work/ui_basemodui_*.txt in place as work/uiu_basemodui_NNN.txt chunks."""
import os, sys, re, glob
sys.path.insert(0, os.path.dirname(__file__))
import vpk
G = r'D:\SteamLibrary\steamapps\common\Portal 2'
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(HERE, 'work')

blob = []
for d in ['portal2', 'portal2_dlc1', 'portal2_dlc2', 'update']:
    p = os.path.join(G, d, 'pak01_dir.vpk')
    if not os.path.exists(p): continue
    ents, dend, fh = vpk.read_dir(p)
    for n, (arch, off, ln, pre) in ents.items():
        if not (n.endswith(('.res', '.nut')) or (n.startswith('scripts/') and n.endswith('.txt'))):
            continue
        if arch == 0x7fff:
            fh.seek(dend + off); data = pre + fh.read(ln)
        else:
            with open(p.replace('_dir.vpk', '_%03d.vpk' % arch), 'rb') as g:
                g.seek(off); data = pre + g.read(ln)
        blob.append(data.decode('latin-1').lower())
for f in glob.glob(os.path.join(G, '**', '*.res'), recursive=True):
    blob.append(open(f, encoding='latin-1').read().lower())
for f in glob.glob(os.path.join(G, 'bin', '*.dll')) + glob.glob(os.path.join(G, 'portal2', 'bin', '*.dll')):
    blob.append(open(f, 'rb').read().decode('latin-1').lower())
text = '\n'.join(blob)
print('corpus bytes', len(text))

rows = []
for f in sorted(glob.glob(os.path.join(WORK, 'ui_basemodui_0*.txt'))):
    rows += [l.split('\t', 1) for l in open(f, encoding='utf-8').read().splitlines() if '\t' in l]
keep = [r for r in rows if r[0].lower() in text]
print('basemodui tokens', len(rows), 'referenced', len(keep))
for f in glob.glob(os.path.join(WORK, 'uiu_basemodui_*.txt')): os.remove(f)
CH = 160
for i in range(0, len(keep), CH):
    with open(os.path.join(WORK, 'uiu_basemodui_%03d.txt' % (i // CH)), 'w', encoding='utf-8') as fo:
        for k, v in keep[i:i + CH]: fo.write('%s\t%s\n' % (k, v))
