"""Chunk the Peer Review (portal2_dlc1) subtitles into work/dlc1_NNN.txt (key<TAB>body)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import prep
G = sys.argv[1] if len(sys.argv) > 1 else r'D:\SteamLibrary\steamapps\common\Portal 2'
done = prep.done_keys()
items = []
for k, v in prep.tok(os.path.join(G, 'portal2_dlc1', 'resource', 'subtitles_english.txt')):
    if k.lower() == 'language' or k.lower() in done: continue
    tags, spk, body = prep.split(v)
    if body.strip(): items.append((k, ('[%s] ' % spk if spk else '') + body))
print('dlc1 chunks', prep.write_chunks('dlc1', items, 105), len(items))
