#!/bin/bash
# collect quick stats from /tmp/src
cd /tmp/src || exit 0
echo "mak_count=$(find . -name '*.mak' | wc -l)"
echo "generated:"; find . -name '*.mak' | head -30
