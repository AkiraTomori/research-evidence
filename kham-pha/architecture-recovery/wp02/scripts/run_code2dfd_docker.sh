#!/bin/bash
# Chạy trong container: cài đúng phiên bản ghim + 3 gói thiếu, chạy 17 app ở commit snapshot.
set -u
apt-get update -qq >/dev/null && apt-get install -y -qq git >/dev/null 2>&1
git config --global --add safe.directory '*'
pip install -q -r /w/tool/requirements.txt 2>&1 | grep -v -i notice | tail -3
pip install -q ruamel.yaml six httplib2 2>&1 | grep -v -i notice | tail -1
pip freeze > /w/pip-freeze.txt; python --version >> /w/pip-freeze.txt
while read slug pushed snap head; do
  sha=${snap#snapshot=}; name=$(echo $slug | tr / _)
  rm -rf /w/src/$name; mkdir -p /w/src /w/analysed; cp -R /apps/$name /w/src/$name
  cat > /w/cfg_$name.ini <<INI
[Repository]
url = /w/src/$name
local_path = /w/analysed
github_handle = $slug

[Technology Profiles]
communication_techs_list = [("RabbitMQ", "rmq"), ("Kafka", "kfk"), ("RestTemplate", "rst"), ("FeignClient", "fgn"), ("Implicit Connections", "imp"), ("Database Connections", "dbc"), ("HTML", "html"), ("Docker-Compose", "dcm")]

[Analysis Settings]
development_mode = False
commit = $sha

[DFD]
INI
  s=$(date +%s.%N); (cd /w/tool && python -W ignore code2DFD.py --config_path /w/cfg_$name.ini > /w/log_$name.txt 2>&1); rc=$?; e=$(date +%s.%N)
  printf "%s\t%s\texit=%s\tsec=%.1f\n" "$slug" "$sha" "$rc" "$(echo "$e - $s" | bc 2>/dev/null || echo 0)"
done < /shas.txt
