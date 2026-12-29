"""Dump user-visible UI tokens into work/ui_<file>_NNN.txt chunks (key<TAB>value).
usage: python -I tools/prep_ui.py [portal2 root] [--count]"""
import re, sys, os
G = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else r'D:\SteamLibrary\steamapps\common\Portal 2'
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(HERE, 'work')
SRC = {
    'basemodui': 'portal2_dlc2/resource/basemodui_english.txt',
    'portal2': 'portal2_dlc2/resource/portal2_english.txt',
    'basemodui_tu': 'update/resource/basemodui_tu_english.txt',
}
TOK = re.compile(r'^\s*"([^"]+)"\s+"((?:[^"\\]|\\.)*)"(.*)$', re.M)
CONSOLE = ('$X360', '$PS3', '$GAMECONSOLE', '$OSX')

def visible(path):
    t = open(path, encoding='utf-16').read()
    out, seen = [], set()
    for k, v, rest in TOK.findall(t):
        kl = k.lower()
        if kl.startswith('[english]') or kl in ('language',) or kl in seen:
            continue
        if any(c in rest for c in CONSOLE) and '!' not in rest:
            continue
        if not re.search('[A-Za-z]', v):
            continue
        seen.add(kl)
        out.append((k, v.replace('\t', ' ')))
    return out

if __name__ == '__main__':
    count = '--count' in sys.argv
    CH = 150
    for name, rel in SRC.items():
        p = os.path.join(G, rel)
        if not os.path.exists(p):
            print('missing', rel); continue
        toks = visible(p)
        print(name, len(toks), 'tokens', sum(len(v) for _, v in toks), 'chars')
        if count: continue
        for i in range(0, len(toks), CH):
            with open(os.path.join(WORK, 'ui_%s_%03d.txt' % (name, i // CH)), 'w', encoding='utf-8') as f:
                for k, v in toks[i:i + CH]:
                    f.write('%s\t%s\n' % (k, v.replace('\n', ' ')))
