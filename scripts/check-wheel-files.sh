#!/usr/bin/env bash
# The wheel in dist/ must ship exactly the tracked files of the package: this
# catches missing package data and stray files (caches, untracked files) alike.
# Used by `make build-check` and by .github/workflows/release.yml.
set -euo pipefail

pkg=codenerix_geodata

# Without its tools the comparison below would see two empty lists and pass
for tool in git unzip; do
    command -v "$tool" >/dev/null 2>&1 || { echo "ERROR: $tool not found" >&2; exit 1; }
done

shopt -s nullglob
wheels=(dist/*.whl)
if [[ "${#wheels[@]}" -ne 1 ]]; then
    echo "ERROR: expected one wheel in dist/, found ${#wheels[@]}" >&2
    exit 1
fi

tracked=$(git ls-files "$pkg") || { echo "ERROR: git ls-files failed" >&2; exit 1; }
if [[ -z "$tracked" ]]; then
    echo "ERROR: git ls-files lists no file under $pkg" >&2
    exit 1
fi
listing=$(unzip -Z1 "${wheels[0]}") || { echo "ERROR: could not list ${wheels[0]}" >&2; exit 1; }

# Wheel entries minus dist-info. LC_ALL=C and -a: every name is matched byte by
# byte, so none is skipped as binary; grep exits 1 when it selects nothing,
# any other non-zero status is a failure.
rc=0
shipped=$(printf '%s\n' "$listing" | LC_ALL=C grep -a -v '\.dist-info/') || rc=$?
if [[ "$rc" -gt 1 ]]; then
    echo "ERROR: could not filter the listing of ${wheels[0]}" >&2
    exit 1
fi

# "-" lines: tracked but missing from the wheel; "+" lines: in the wheel but not tracked
if ! diff -u --label "git ls-files $pkg" --label "${wheels[0]}" \
    <(printf '%s\n' "$tracked" | LC_ALL=C sort) \
    <(printf '%s\n' "$shipped" | LC_ALL=C sort); then
    echo "ERROR: the wheel does not ship exactly the tracked files of $pkg" >&2
    exit 1
fi

echo "OK: the wheel ships the $(printf '%s\n' "$tracked" | wc -l) tracked files of $pkg"
