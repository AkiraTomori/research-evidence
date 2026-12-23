"""Kiểm tra từng cạnh PCM của BigBlueButton bằng dấu hiệu trong code của component nguồn (heuristic tất định, regex).
Dùng: python3 -I bbb_edge_markers.py <repo>  -> JSON. Bỏ dòng license ('redistribut')."""
import os, re, sys, json
repo = sys.argv[1]
REDIS = r'(?i)(\bredis(?!tribut)|jedis|lettuce|RedisStorage|RedisPub|RedisSub)'
C = {  # component -> thư mục (theo gold standard SAM->code)
 'Apps': ['akka-bbb-apps/src'], 'BBB web': ['bigbluebutton-web', 'bbb-common-web/src/main/java/org/bigbluebutton/web', 'bbb-common-web/src/main/java/org/bigbluebutton/api'],
 'FSESL': ['akka-bbb-fsesl/src', 'bbb-fsesl-client/src'], 'HTML5 Server': ['bigbluebutton-html5/server', 'bigbluebutton-html5/imports/startup/server', 'bigbluebutton-html5/imports/api'],
 'HTML5 Client': ['bigbluebutton-html5/imports/ui'], 'Presentation Conversion': ['bbb-common-web/src/main/java/org/bigbluebutton/presentation'],
 'Recording Service': ['bbb-recording-imex/src'], 'WebRTC-SFU': [], 'kurento': []}
CHECK = [  # (nguồn, đích, regex, trong PCM?)
 ('Apps', 'Redis PubSub', REDIS, 1), ('Apps', 'Redis DB', REDIS, 1), ('BBB web', 'Redis PubSub', REDIS, 1), ('FSESL', 'Redis PubSub', REDIS, 1),
 ('FSESL', 'FreeSWITCH', r'(?i)org\.freeswitch|esl', 1), ('HTML5 Client', 'HTML5 Server', r"Meteor\.(call|subscribe)|makeCall\(", 1),
 ('HTML5 Server', 'Redis PubSub', REDIS, 1), ('Presentation Conversion', 'BBB web', r'import org\.bigbluebutton\.(api|api2|web)\.', 1),
 ('Presentation Conversion', 'Redis PubSub', REDIS, 1), ('Recording Service', 'Redis DB', REDIS, 1), ('WebRTC-SFU', 'Redis PubSub', REDIS, 1), ('kurento', 'WebRTC-SFU', r'.', 1),
 ('BBB web', 'Redis DB', r'RedisStorageService', 0), ('HTML5 Client', 'WebRTC-SFU', r'\bSFU\b|sfu[A-Z_/.]|webrtc-sfu|SFU_', 0), ('Apps', 'FreeSWITCH', r'(?i)freeswitch|voiceConf', 0)]
res = []
for a, b, rx, inpcm in CHECK:
    n, ex = 0, None
    for d in C.get(a, []):
        for dp, _, fs in os.walk(os.path.join(repo, d)):
            for f in fs:
                if '/test' in dp: continue
                p = os.path.join(dp, f)
                try: L = open(p, errors='ignore').read().splitlines()
                except Exception: continue
                hit = [i for i, l in enumerate(L, 1) if re.search(rx, l) and 'redistribut' not in l.lower()]
                if hit: n += 1; ex = ex or f'{os.path.relpath(p, repo)}:{hit[0]}'
    res.append({'edge': f'{a} -> {b}', 'in_pcm': bool(inpcm), 'files_with_marker': n, 'example': ex, 'code_available': bool(C.get(a))})
print(json.dumps(res, indent=1))
