#!/usr/bin/env python3
"""Tìm và tải repo Spring Cloud Config riêng (C1) cho 17 app microSecEnD. Tất định; chạy: python3 -I fetch_config_repos.py

Luật (ghi trước khi chạy):
 CR1 Trong mọi file cấu hình Spring của app (application*/bootstrap*, src/main/resources), khóa kết thúc bằng
     `config.server.git.uri` có giá trị https://github.com/<o>/<r>[.git] -> repo <o>/<r>.
 CR2 Nếu giá trị là đường dẫn cục bộ (file:..., /...), lấy đoạn cuối X của đường dẫn; thử https://github.com/<owner của app>/<X>
     (git ls-remote); có thì dùng. (Luật này đặt ra khi xem callista – app dev – nơi config repo được mount từ ../blog-microservices-config.)
 CR4 Chỉ file ở gốc repo, cộng các thư mục khai trong `git.search-paths`/`searchPaths` cùng file cấu hình (mặc định của
     Spring Cloud Config). Luật này thêm sau khi thấy apssouza22 trỏ git.uri về chính repo app (searchPaths config-data).
 CR3 Commit dùng: commit cuối cùng trên nhánh mặc định có committer date <= pushed_at của app trong artifacts/apps/list.txt
     (mốc snapshot WP02). Không có commit nào trước mốc -> dùng commit đầu tiên sau mốc, ghi status 'after_snapshot'.
     Ghi cả SHA của HEAD hiện tại để thấy độ trôi.
Output: artifacts/config_repos/<o>_<r>/ (git clone đầy đủ, repo nhỏ) và artifacts/config_repos/manifest.json.
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import spring_verifier as sv

def git(args, cwd=None):
    return subprocess.run(['git'] + args, cwd=cwd, capture_output=True, text=True, timeout=300)

def main():
    pushed = {}
    for l in open(os.path.join(sv.APPS_DIR, 'list.txt')):
        p = l.split()
        if len(p) >= 2:
            pushed[p[0].replace('/', '_').lower()] = p[1]
    os.makedirs(sv.CFG_REPOS_DIR, exist_ok=True)
    found = []
    for app in sorted(os.listdir(sv.APPS_DIR)):
        base = os.path.join(sv.APPS_DIR, app)
        if not os.path.isdir(base):
            continue
        owner = app.split('_')[0]
        for f in sv.walk_files(base):
            r = sv.rel(f, base)
            if not sv.is_spring_config(r, os.path.basename(r)):
                continue
            flat = sv.flatten_config(f)
            sps = sorted({p.strip() for _, _, k2, v2 in flat if re.search(r'git\.search[-_]?paths$', k2, re.I) for p in v2.split(',') if p.strip()})
            for no, doc, k, v in flat:
                if not re.search(r'config\.server\.git\.uri$', k, re.I):
                    continue
                m = re.match(r'^https?://github\.com/([^/\s]+)/([^/\s]+?)(?:\.git)?/?$', v.strip())
                if m:
                    found.append((app, m.group(1), m.group(2), 'CR1', r, no, v, tuple(sps)))
                    continue
                if v.startswith('file:') or v.startswith('/'):
                    seg = [s for s in re.split(r'[/\\]', v) if s and '$' not in s and s not in ('.', '..', 'file:')]
                    if seg:
                        found.append((app, owner, seg[-1], 'CR2', r, no, v, tuple(sps)))
    repos = []
    seen = set()
    for app, o, rp, rule, r, no, v, sps in sorted(set(found)):
        key = (app, o.lower(), rp.lower())
        if key in seen:
            continue
        seen.add(key)
        url = 'https://github.com/%s/%s' % (o, rp)
        entry = {'app': app, 'repo': '%s/%s' % (o, rp), 'rule': rule, 'evidence': '%s:%d %s' % (r, no, v), 'url': url, 'search_paths': list(sps)}
        d = '%s_%s' % (o, rp)
        entry['dir'] = d
        lr = git(['ls-remote', url, 'HEAD'])
        if lr.returncode != 0 or not lr.stdout.strip():
            entry['status'] = 'not_found'
            repos.append(entry)
            continue
        dest = os.path.join(sv.CFG_REPOS_DIR, d)
        if not os.path.isdir(os.path.join(dest, '.git')):
            c = git(['clone', '--quiet', url, dest])
            if c.returncode != 0:
                entry['status'] = 'clone_failed'
                repos.append(entry)
                continue
        head = git(['rev-parse', 'origin/HEAD'], dest).stdout.strip() or git(['rev-parse', 'HEAD'], dest).stdout.strip()
        snap = pushed.get(app.lower())
        sha = git(['rev-list', '-n1', '--before=' + snap, head], dest).stdout.strip() if snap else ''
        status = 'ok'
        if not sha:
            sha = git(['rev-list', '--reverse', head], dest).stdout.split('\n')[0].strip()
            status = 'ok'
            entry['note'] = 'after_snapshot: không có commit trước %s, dùng commit đầu tiên' % snap
        git(['checkout', '--quiet', '--detach', sha], dest)
        entry.update({'status': status, 'sha': sha, 'head_sha': head, 'snapshot': snap,
                      'sha_date': git(['log', '-1', '--format=%cI', sha], dest).stdout.strip(),
                      'head_date': git(['log', '-1', '--format=%cI', head], dest).stdout.strip()})
        repos.append(entry)
    with open(os.path.join(sv.CFG_REPOS_DIR, 'manifest.json'), 'w') as f:
        json.dump({'rules': __doc__, 'repos': repos}, f, indent=1, ensure_ascii=False)
    for e in repos:
        print(e['app'], e['repo'], e['rule'], e['status'], e.get('sha', '')[:10], e.get('sha_date', ''), 'HEAD', e.get('head_sha', '')[:10], e.get('note', ''))

if __name__ == '__main__':
    main()
