#!/bin/sh
set -eu
here=$(cd "$(dirname "$0")" && pwd)
d=$(mktemp -d)
trap 'rm -f "$d/test.img" "$d/test.img.tileflow-journal" "$d/recycle"; rmdir "$d"' EXIT
set -- -std=c++17 -pthread -Iinclude
if [ "$(uname -s)" = Darwin ]; then
  set -- "$@" -include "$here/compat.hpp" -Wno-c++11-narrowing
fi
c++ "$@" "$here/recycle.cpp" src/disk.cpp -o "$d/recycle"
"$d/recycle" "$d/test.img"
