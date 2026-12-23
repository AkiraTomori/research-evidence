#!/bin/bash
set -u
apt-get update -qq >/dev/null && apt-get install -y -qq git >/dev/null 2>&1
git config --global --add safe.directory '*'
cd /w
pip install -q -r requirements.txt 2>&1 | grep -v -i -E "notice|root" | tail -2
pip install -q ruamel.yaml six httplib2 2>&1 | grep -v -i -E "notice|root" | tail -1
pip freeze > /w/pip-freeze.txt; python --version >> /w/pip-freeze.txt
while read slug rest; do
  python -W ignore code2DFD.py "$slug" > "/w/log_$(echo $slug | tr / _).txt" 2>&1
  echo "$slug exit=$?"
done < /shas.txt
