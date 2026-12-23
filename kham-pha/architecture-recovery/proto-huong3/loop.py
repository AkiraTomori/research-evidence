"""Vòng lặp một agent <-> bộ kiểm tất định (prototype hướng 3, chỉ tập DEV).
Agent: claude -p --model sonnet, tool Read/Grep/Glob, chạy trong bản copy repo ở scratchpad.
Vòng 0: agent đề xuất cạnh + evidence. Bộ kiểm (verifier.py) chấm từng cạnh.
Vòng k>=1: cạnh bị reject gửi lại kèm lý do (không kèm hit của bộ kiểm); agent đưa evidence mới hoặc rút cạnh.
Dùng: python3 loop.py <project> <out_dir> [--repairs 2] [--dry]
Ngân sách: runs/budget.json đếm số lượt claude -p; dừng nếu vượt MAX_CALLS."""
import os, sys, re, json, time, shutil, subprocess, tempfile, argparse, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from verifier import Verifier, feedback
MAX_CALLS = 6; BUDGET = os.path.join(HERE, 'runs/budget.json')
SCRATCH = '/private/tmp/claude-501/s/794563691079/scratchpad'
FLAGS = ['-p', '--model', 'sonnet', '--output-format', 'json', '--no-session-persistence', '--strict-mcp-config', '--setting-sources', '',
         '--tools', 'Read,Grep,Glob', '--allowedTools', 'Read,Grep,Glob']

R0 = """You are recovering the component-level dependency graph of a software system from its source code.
The repository is in the current working directory. Explore it with your tools (Read, Grep, Glob) before answering.

The architecture has exactly these components. The code location of each component is fixed by a file->component mapping (given below when available); files outside the mapping belong to no component.
{comps}

Task: find every directed edge A -> B between these components.
Rules:
- A -> B means component A calls or depends on component B (A is the caller/user, B is the callee/provider).
- For a data store (e.g. a component named DB) only edges X -> DB count, never DB -> X.
- Each edge MUST cite at least one evidence location (file path relative to repo root + line number). The evidence must be a line inside the code of the SOURCE component A that references B (an import, a call, a field/variable of B's type, or a wiring/configuration entry that connects A to B). Do not invent locations.
- Do not propose edges you cannot support with evidence.
Return ONLY one JSON object, no prose:
{{"edges":[{{"source":str,"target":str,"evidence":[{{"file":str,"line":int}}],"rationale":str}}]}}"""

RK = """You are recovering the component-level dependency graph of a software system from its source code.
The repository is in the current working directory. Explore it with your tools (Read, Grep, Glob) before answering.

Components (fixed file->component mapping; files outside it belong to no component):
{comps}

Rules: A -> B means A calls or depends on B (caller -> callee). For a data store (DB) only X -> DB counts. Evidence must be a line inside the code of the SOURCE component A that references B (import, call, field/variable of B's type, or a wiring/configuration entry connecting A to B).

You proposed edges earlier. A deterministic checker accepted these (no action needed):
{accepted}

The checker REJECTED these edges. For each one, the reasons and the per-evidence diagnosis are given:
{rejected}

Meaning of the reason codes:
- wrong_subject: the cited file does not belong to the source component (see file_owner; null = no component).
- no_marker: the cited file belongs to the source component, but no reference to the target was found within +-3 lines of the cited line.
- wrong_location: the file does not exist or the line number is out of range.
- no_evidence: the checker found no reference from the source's code to the target's code at all.
- reverse_only: references exist only in the opposite direction (target -> source).
- exception_only: the source only references exception types declared in the target.
- test_only: references only in test code.
- no_code_owner: the source or target component has no code location.
- convention_sink: edges out of a data store are not counted (only X -> DB).
- evidence_missing: no evidence was given.

For each rejected edge, either (a) re-propose it with NEW evidence that addresses the reasons, or (b) withdraw it if you now think it does not exist. You may also flip the direction if the code shows it.
Return ONLY one JSON object, no prose:
{{"edges":[{{"source":str,"target":str,"evidence":[{{"file":str,"line":int}}],"rationale":str}}],
 "withdrawn":[{{"edge":"A->B","why":str}}]}}"""


def budget(inc=0):
    b = json.load(open(BUDGET)) if os.path.exists(BUDGET) else {'calls': 0, 'log': []}
    if inc:
        if b['calls'] + inc > MAX_CALLS: sys.exit(f'Dừng: vượt ngân sách {MAX_CALLS} lượt claude -p (đã dùng {b["calls"]}).')
        b['calls'] += inc; json.dump(b, open(BUDGET, 'w'), indent=1)
    return b


def parse(res):
    m = re.search(r'\{.*\}', res or '', re.S)
    try: return json.loads(m.group(0)) if m else None
    except Exception: return None


def call(prompt, work, outd, tag):
    budget(1)
    open(os.path.join(outd, f'{tag}_prompt.txt'), 'w').write(prompt)
    t0 = time.time()
    p = subprocess.run(['claude', *FLAGS, '--', prompt], cwd=work, capture_output=True, text=True, timeout=1800)
    dt = round(time.time() - t0, 1)
    open(os.path.join(outd, f'{tag}_raw.json'), 'w').write(p.stdout); open(os.path.join(outd, f'{tag}_stderr.txt'), 'w').write(p.stderr)
    try: d = json.loads(p.stdout)
    except Exception: d = {'is_error': True, 'result': p.stdout}
    meta = {'tag': tag, 'rc': p.returncode, 'seconds': dt, 'num_turns': d.get('num_turns'), 'usage': d.get('usage'),
            'total_cost_usd_list_price': d.get('total_cost_usd'), 'is_error': d.get('is_error'), 'date': time.strftime('%Y-%m-%dT%H:%M:%S')}
    b = budget(); b['log'].append({'out': outd, **{k: meta[k] for k in ('tag', 'seconds', 'rc')}}); json.dump(b, open(BUDGET, 'w'), indent=1)
    return parse(d.get('result')), meta


def merge(edges):
    m = collections.OrderedDict()
    for e in edges or []:
        k = (str(e.get('source', '')).strip(), str(e.get('target', '')).strip())
        m.setdefault(k, {'source': k[0], 'target': k[1], 'evidence': [], 'rationale': e.get('rationale', '')})['evidence'] += e.get('evidence') or []
    return list(m.values())


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('project'); ap.add_argument('out'); ap.add_argument('--repairs', type=int, default=2); ap.add_argument('--dry', action='store_true')
    ap.add_argument('--names-only', action='store_true', help='chỉ đưa tên component, không đưa vị trí code (gần điều kiện B2 hơn)')
    A = ap.parse_args(); V = Verifier(A.project); os.makedirs(A.out, exist_ok=True)
    pref = collections.defaultdict(list)
    for p, c in V.ns['pref']: pref[c].append(p)
    comps = '\n'.join(f'- {c}: ' + (', '.join(sorted(pref[c])) if pref[c] else '(no code location)') for c in sorted(V.comps))
    if A.names_only:
        comps = ('(Code locations are NOT given: decide from the code which files implement each component. '
                 'The checker uses a fixed hidden file->component mapping; file_owner in its feedback reveals it for the cited file.)\n'
                 + '\n'.join(f'- {c}' for c in sorted(V.comps)))
    work = tempfile.mkdtemp(prefix='ws3.', dir=SCRATCH); shutil.copytree(V.repo, work, dirs_exist_ok=True)
    metas, rounds = [], []
    accepted = collections.OrderedDict()  # edge -> verdict
    try:
        prompt = R0.format(comps=comps)
        if A.dry: print(prompt); return
        out, meta = call(prompt, work, A.out, 'r0'); metas.append(meta)
        props = merge((out or {}).get('edges'))
        for k in range(A.repairs + 1):
            ver = [V.check(e['source'], e['target'], e['evidence']) for e in props]
            for v in ver:
                if v['verdict'] == 'accept': accepted[v['edge']] = v
            rej = [v for v in ver if v['verdict'] == 'reject']
            rounds.append({'round': k, 'proposals': props, 'withdrawn': (out or {}).get('withdrawn', []) if k else [], 'verdicts': ver, 'parse_ok': out is not None})
            json.dump(rounds[-1], open(os.path.join(A.out, f'r{k}_verdicts.json'), 'w'), indent=1, ensure_ascii=False)
            if not rej or k == A.repairs: break
            prompt = RK.format(comps=comps, accepted='\n'.join('- ' + e for e in accepted) or '(none)',
                               rejected=json.dumps([feedback(v) for v in rej], indent=1, ensure_ascii=False))
            out, meta = call(prompt, work, A.out, f'r{k+1}'); metas.append(meta)
            props = [e for e in merge((out or {}).get('edges')) if f"{e['source']}->{e['target']}" not in accepted]
        final = {'project': A.project, 'accepted': list(accepted), 'still_rejected': [v['edge'] for v in rounds[-1]['verdicts'] if v['verdict'] == 'reject']}
        json.dump(final, open(os.path.join(A.out, 'final.json'), 'w'), indent=1, ensure_ascii=False)
    finally:
        json.dump({'project': A.project, 'model': 'sonnet (claude -p, subscription)', 'claude_version': subprocess.run(['claude', '--version'], capture_output=True, text=True).stdout.strip(),
                   'calls': len(metas), 'total_seconds': round(sum(m['seconds'] for m in metas), 1), 'runs': metas}, open(os.path.join(A.out, 'meta.json'), 'w'), indent=1)
        shutil.rmtree(work, ignore_errors=True)


if __name__ == '__main__':
    main()
