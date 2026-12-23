"""Bộ kiểm tất định dạng gọi được cho MỘT cạnh đề xuất A->B (prototype hướng 3, 2026-12-23).

Không sửa build_gt.py: module này chạy build_gt.py bằng runpy trên một config dẫn xuất
(bỏ các lượt LLM, answer key, luật SAD; chỉ giữ repo, goldstandard, pcm, channels, ejbconfig,
sink_components, ownership_extra), ghi output tạm vào scratchpad, rồi lấy chỉ mục hit
(hits, hit_lines, cfg_lines, owner...) từ namespace. Logic status và kiểm evidence sao chép
đúng từ build_gt.py; khác biệt duy nhất: thêm lý do reverse_only và yêu cầu evidence đúng nội dung.

CLI:
  python3 verifier.py <project> --edge A->B --ev file:line [--ev file:line ...]
  python3 verifier.py <project> --batch proposals.json   # {"edges":[{"source","target","evidence":[{"file","line"}]}]}
Python: V = Verifier('mediastore'); V.check('Facade', 'MediaManagement', [{'file':..., 'line':...}])
"""
import os, sys, re, io, json, runpy, tempfile, contextlib, collections, argparse

HERE = os.path.dirname(os.path.abspath(__file__))
GTDIR = os.path.normpath(os.path.join(HERE, '../pilot/gt'))
KEEP = ('repo', 'goldstandard', 'pcm', 'channels', 'ejbconfig', 'sink_components', 'ownership_extra', 'languages')
TMP = os.environ.get('VERIFIER_TMP', '/private/tmp/claude-501/s/794563691079/scratchpad/verifier_tmp')


class Verifier:
    def __init__(self, proj, config=os.path.join(GTDIR, 'config.json')):
        full = json.load(open(config)); C = full[proj]; base = os.path.dirname(os.path.abspath(config))
        absp = lambda x: os.path.normpath(os.path.join(base, x))
        D = {k: (absp(v) if k in ('repo', 'goldstandard', 'pcm', 'ejbconfig') else v) for k, v in C.items() if k in KEEP}
        os.makedirs(TMP, exist_ok=True)
        cfgp = os.path.join(TMP, f'cfg_{proj}.json'); json.dump({proj: D}, open(cfgp, 'w'))
        argv = sys.argv; sys.argv = ['build_gt.py', cfgp, proj, os.path.join(TMP, 'out_' + proj)]
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                ns = runpy.run_path(os.path.join(GTDIR, 'build_gt.py'), run_name='build_gt_as_lib')
        finally:
            sys.argv = argv
        self.proj, self.ns = proj, ns
        for k in ('hits', 'hit_lines', 'cfg_lines', 'owner', 'files', 'comp_types', 'test_comps', 'sinks', 'code_comps', 'comps', 'repo'):
            setattr(self, k, ns[k])

    # --- status của cặp (A,B): sao chép logic hợp nhất của build_gt.py
    def status(self, a, b):
        H = self.hits.get((a, b), [])
        main = [h for h in H if not h[3] or a in self.test_comps]
        def exc_only(h):
            if h[2] == 'lib_import': return bool(re.search(r'\.\w+Exception\s*;', self.files.get(h[0], [''])[h[1] - 1]))
            if h[2] not in ('import', 'use'): return False
            l = self.files.get(h[0], [''])[h[1] - 1]; refs = {n for n in self.comp_types[b] if re.search(r'\b' + n + r'\b', l)}
            return bool(refs) and all(n.endswith('Exception') for n in refs)
        strong = [h for h in main if not exc_only(h)]
        if a in self.sinks: st = 'excluded_convention_sink'
        elif strong: st = 'verified'
        elif main: st = 'weak_exception_only'
        elif H: st = 'verified_test_only'
        elif a not in self.code_comps or b not in self.code_comps: st = 'no_code_owner'
        else: st = 'no_evidence'
        return st, (strong or main or H)

    # --- kiểm một evidence: sao chép khối "kiểm nội dung evidence" của build_gt.py
    def check_ev(self, a, b, f, ln):
        f = str(f).lstrip('./')
        try: ln = int(ln)
        except Exception: ln = 0
        if f not in self.files and not os.path.isfile(os.path.join(self.repo, f)): return 'wrong_location', None
        nl = len(self.files[f]) if f in self.files else len(open(os.path.join(self.repo, f), errors='ignore').read().splitlines())
        if not 1 <= ln <= nl: return 'wrong_location', None
        o = self.owner(f)
        near = any(abs(ln - x) <= 3 for x in self.hit_lines.get((f, b), ()))
        if any(cf == f and abs(ln - cl) <= 3 for cf, cl in self.cfg_lines.get((a, b), ())): o, near = a, True
        if o == a and near: return 'ok', o
        if o == a: return 'no_marker', o
        return 'wrong_subject', o

    def check(self, a, b, evidence):
        out = {'edge': f'{a}->{b}', 'verdict': 'reject', 'reasons': [], 'edge_status': None, 'evidence': [], 'hits': []}
        if a not in self.comps or b not in self.comps or a == b:
            out['reasons'] = ['unknown_component' if a != b else 'self_edge']; return out
        st, H = self.status(a, b); out['edge_status'] = st
        out['hits'] = [f'{h[0]}:{h[1]} ({h[2]}{", test" if h[3] else ""})' for h in H]
        for e in evidence or []:
            v, o = self.check_ev(a, b, e.get('file', ''), e.get('line'))
            out['evidence'].append({'file': e.get('file'), 'line': e.get('line'), 'check': v, 'file_owner': o})
        ok = [e for e in out['evidence'] if e['check'] == 'ok']
        if st == 'verified' and ok:
            out['verdict'] = 'accept'  # chỉ cần >=1 evidence đúng nội dung; evidence hỏng còn lại ghi vào warnings, không làm reject
            out['warnings'] = sorted({e['check'] for e in out['evidence'] if e['check'] != 'ok'}); return out
        R = {'excluded_convention_sink': 'convention_sink', 'weak_exception_only': 'exception_only', 'verified_test_only': 'test_only',
             'no_code_owner': 'no_code_owner', 'no_evidence': 'no_evidence'}
        if st != 'verified':
            rs, _ = self.status(b, a)
            out['reasons'].append('reverse_only' if st == 'no_evidence' and rs == 'verified' else R[st])
        if not evidence: out['reasons'].append('evidence_missing')
        elif not ok:  # mọi evidence đều hỏng: nêu loại lỗi evidence (theo thứ tự xuất hiện, không trùng)
            for e in out['evidence']:
                if e['check'] not in out['reasons']: out['reasons'].append(e['check'])
        return out


def feedback(v):
    """Phần trả cho agent: verdict, lý do, chẩn đoán từng evidence. KHÔNG kèm hits (tránh lộ đáp án)."""
    return {'edge': v['edge'], 'verdict': v['verdict'], 'reasons': v['reasons'],
            'evidence': [{k: e[k] for k in ('file', 'line', 'check', 'file_owner')} for e in v['evidence']]}


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('project'); ap.add_argument('--edge'); ap.add_argument('--ev', action='append', default=[])
    ap.add_argument('--batch'); ap.add_argument('--no-hits', action='store_true')
    A = ap.parse_args(); V = Verifier(A.project)
    if A.batch:
        E = json.load(open(A.batch))['edges']
        res = [V.check(e['source'].strip(), e['target'].strip(), e.get('evidence')) for e in E]
    else:
        a, b = [s.strip() for s in A.edge.split('->')]
        res = [V.check(a, b, [{'file': x.rsplit(':', 1)[0], 'line': x.rsplit(':', 1)[1]} for x in A.ev])]
    print(json.dumps([feedback(r) for r in res] if A.no_hits else res, indent=1, ensure_ascii=False))
