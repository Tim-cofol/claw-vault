#!/usr/bin/env bash
# usage: runq.sh <slug> <query> [extra tvly args...]
# 每条 tvly query 落一份 raw 文件，防超时抢救
DIR="${EDN_RAW_DIR:-/tmp/edn-week/raw}"
mkdir -p "$DIR"
slug="$1"; shift
q="$1"; shift
timeout 90 tvly search "$q" "$@" --json -o "$DIR/${slug}.json" >/dev/null 2>&1
if [ -s "$DIR/${slug}.json" ]; then
  n=$(python3 -c "import json;print(len(json.load(open('$DIR/${slug}.json')).get('results',[])))" 2>/dev/null || echo "?")
  echo "OK   $slug ($n results)"
else
  echo "FAIL $slug"
fi
