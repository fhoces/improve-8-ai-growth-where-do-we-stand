#!/bin/sh
# Usage: sh run_all.sh <note.pdf> <Svanberg and co-authors.pdf>
set -e
[ $# -eq 2 ] || { echo "Usage: sh run_all.sh <note.pdf> <Svanberg and co-authors.pdf>"; exit 1; }
here="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$here/out"
python3 "$here/code/01_tfp.py"
python3 "$here/code/02_figure5_reading.py" "$2"
status=0
python3 "$here/test/checks.py" "$1" > "$here/out/checks.txt" || status=1
sh "$here/test/second_route.sh" >> "$here/out/checks.txt" || status=1
cat "$here/out/checks.txt"
exit $status
