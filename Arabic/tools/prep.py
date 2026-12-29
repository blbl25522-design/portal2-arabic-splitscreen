"""Split the English captions/UI into chunk files for translation.
Writes work/<kind>_NNN.txt with lines  key<TAB>english-body
(colour tags and the "Speaker:" prefix are stripped; build.py puts them back)."""
import sys, os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = sys.argv[1] if len(sys.argv) > 1 else r"D:\SteamLibrary\steamapps\common\Portal 2"
WORK = os.path.join(HERE, '..', 'work'); os.makedirs(WORK, exist_ok=True)
TR = os.path.abspath(os.path.join(HERE, '..', 'translations'))
if os.name == 'nt' and not TR.startswith('\\\\?\\'): TR = '\\\\?\\' + TR   # deep paths exceed MAX_PATH
TOK = re.compile(r'^\s*"([^"]+)"\s+"((?:[^"\\]|\\.)*)"', re.M)
SPEAKERS = ['Defective Turret', 'Cave Johnson', 'Announcer', 'Wheatley', 'Caroline', 'GLaDOS',
            'Core 1', 'Core 2', 'Core 3', 'Turret']
HEAD = re.compile(r'^((?:<[^>]*>)*)(?:(%s):\s+)?(.*)$' % '|'.join(SPEAKERS), re.S)

def tok(p):
    return TOK.findall(open(p, encoding='utf-16').read()) if os.path.exists(p) else []

def split(v):
    tags, spk, body = HEAD.match(v).groups()
    return tags, spk, body

def done_keys():
    d = set()
    for f in os.listdir(TR):
        if f.endswith('.json') and f.startswith(('subs_', 'cc_', 'ui_')):
            d |= {k.lower() for k in json.load(open(os.path.join(TR, f), encoding='utf-8'))}
    return d

def write_chunks(kind, items, size):
    for i in range(0, len(items), size):
        with open(os.path.join(WORK, '%s_%03d.txt' % (kind, i // size)), 'w', encoding='utf-8') as f:
            for k, b in items[i:i + size]:
                f.write('%s\t%s\n' % (k, b.replace('\n', ' ')))
    return (len(items) + size - 1) // size

if __name__ == '__main__':
    done = done_keys()
    subs = {}
    for d in ['portal2', 'portal2_dlc2']:
        for k, v in tok(os.path.join(ROOT, d, 'resource', 'subtitles_english.txt')):
            if k.lower() != 'language': subs[k] = v
    cc = {k: v for k, v in tok(os.path.join(ROOT, 'portal2', 'resource', 'closecaption_english.txt'))
          if k.lower() != 'language' and k not in subs}
    s_items = [(k, split(v)[2]) for k, v in subs.items() if k.lower() not in done and split(v)[2].strip()]
    c_items = [(k, split(v)[2]) for k, v in cc.items() if k.lower() not in done and split(v)[2].strip()]
    print('subs chunks', write_chunks('subs', s_items, 110), len(s_items))
    print('cc chunks', write_chunks('cc', c_items, 200), len(c_items))
    spk = {}
    for v in list(subs.values()) + list(cc.values()):
        s = split(v)[1]
        if s: spk[s] = spk.get(s, 0) + 1
    print(sorted(spk.items(), key=lambda x: -x[1]))
