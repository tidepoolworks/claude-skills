#!/usr/bin/env bash
# Zip files into a single named folder inside a ZIP, ready to AirDrop to an iPad.
# iOS routes a ZIP to the Files app instead of Photos, so layered files keep their layers.
#
# Usage: zip-for-ipad.sh "<Folder name>" <output.zip> <file>...
set -euo pipefail

if [ "$#" -lt 3 ]; then
  echo "usage: $0 \"<Folder name>\" <output.zip> <file>..." >&2
  exit 2
fi

name=$1; out=$2; shift 2
case "$out" in *.zip) ;; *) out="$out.zip" ;; esac
[ -e "$out" ] && { echo "refusing to overwrite existing $out" >&2; exit 1; }

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/$name"
cp -R "$@" "$tmp/$name/"

out_abs="$(cd "$(dirname "$out")" && pwd)/$(basename "$out")"
(cd "$tmp" && ditto -c -k --norsrc --keepParent "$name" "$out_abs")

unzip -l "$out_abs"
