#!/bin/bash
# Chạy Code2DFD trên 17 app của microSecEnD ở commit snapshot (commit cuối trước pushed_at).
# Dùng: run_code2dfd_all.sh <artifacts_dir> <apps-sha.txt>
set -u
A="$1"; SHAS="$2"; R="$A/run_c2d"
while read slug pushed snap head; do
  sha=${snap#snapshot=}; name=$(echo $slug | tr / _)
  rm -rf "$R/src/$name"; mkdir -p "$R/src" "$R/analysed"; cp -R "$A/apps/$name" "$R/src/$name"
  cat > "$R/cfg_$name.ini" <<INI
[Repository]
url = $R/src/$name
local_path = $R/analysed
github_handle = $slug

[Technology Profiles]
communication_techs_list = [("RabbitMQ", "rmq"), ("Kafka", "kfk"), ("RestTemplate", "rst"), ("FeignClient", "fgn"), ("Implicit Connections", "imp"), ("Database Connections", "dbc"), ("HTML", "html"), ("Docker-Compose", "dcm")]

[Analysis Settings]
development_mode = False
commit = $sha

[DFD]
INI
  start=$(python3 -c 'import time;print(time.time())')
  (cd "$R/tool" && ../venv/bin/python -W ignore code2DFD.py --config_path "../cfg_$name.ini" > "$R/log_$name.txt" 2>&1); rc=$?
  end=$(python3 -c 'import time;print(time.time())')
  printf "%s\t%s\texit=%s\tsec=%.1f\n" "$slug" "$sha" "$rc" "$(echo "$end - $start" | bc)"
done < "$SHAS"
