import json, os, re, csv
S = "/private/tmp/claude-501/s/794563691079/scratchpad/c4src"; W = os.path.dirname(os.path.abspath(__file__))
TG = {"jhipster": ["io.github.jhipster.sample.web.rest", "io.github.jhipster.sample.domain"],
      "spring-boot-admin-master": ["de.codecentric.boot.admin.server.domain.entities", "de.codecentric.boot.admin.server.domain.values"],
      "apache-maven-3.9.15": ["org.apache.maven.model.building", "org.apache.maven.project"]}
cfg = {}
for p, tgs in TG.items():
    for i, t in enumerate(tgs):
        key = f"{p}__{i}"; rows = []
        for dp, _, fs in os.walk(f"{S}/{p}"):
            if re.search(r"/(test|tests|target|build|generated)(/|$)", dp): continue
            for f in fs:
                if f.endswith(".java") and f != "package-info.java":
                    fp = os.path.join(dp, f); txt = open(fp, errors="ignore").read()
                    m = re.search(r"^\s*package\s+([\w.]+)\s*;", txt, re.M)
                    if m and m.group(1) == t: rows.append(["x", "Component: " + f[:-5], os.path.relpath(fp, f"{S}/{p}")])
        with open(f"{W}/{key}_gs.csv", "w", newline="") as fh: csv.writer(fh).writerows([["id", "name", "path"]] + rows)
        json.dump({"components": [r[1][11:] for r in rows], "edges_system": [], "edges_interface": []}, open(f"{W}/{key}_pcm.json", "w"))
        cfg[key] = {"repo": f"{S}/{p}", "goldstandard": f"{key}_gs.csv", "pcm": f"{key}_pcm.json", "target": t}
        print(key, t, len(rows))
json.dump(cfg, open(f"{W}/config.json", "w"), indent=1)
