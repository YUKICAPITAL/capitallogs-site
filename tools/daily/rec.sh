#!/bin/bash
# rec.sh N ja_id en_id zh_id
cd /home/claude/work; python3 tools/postlog.py ja $1 $2 && python3 tools/postlog.py en $1 $3 && python3 tools/postlog.py zh $1 $4
