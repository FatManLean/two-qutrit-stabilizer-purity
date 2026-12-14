#!/bin/sh
# Reproduce the supplied two-qutrit v4 certificate in a temporary directory.
# The archive, PDFs and their manifests are read only. No downloads.
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
case "${1:-}" in
    ""|--main-only|--records) ;;
    *) echo 'Usage: sh verify.sh [--main-only|--records]' >&2; exit 2 ;;
esac
if [ "$#" -gt 1 ]; then echo 'Use at most one option.' >&2; exit 2; fi
sha256sum --check --strict SHA256SUMS
work=$(mktemp -d "$PWD/qutrit-check.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
python3 -I -m zipfile -e Two-Qutrit-Audit-Kit.zip "$work"
kit="$work/Two-Qutrit-Audit-Kit"
(cd "$kit" && sha256sum --check --quiet --strict SHA256SUMS)
cmp Two-Qutrit-Audit-Report.pdf "$kit/Two-Qutrit-Audit-Report.pdf"
python3 -I -m zipfile -e "$kit/archive/Two-Qutrit-Certificate-v4.zip" "$work"
v4="$work/Two-Qutrit-v4"
(cd "$v4" && sha256sum --check --quiet --strict SHA256SUMS)
cmp Two-Qutrit-Proof-v4.pdf "$v4/Two-Qutrit-Proof-v4.pdf"
echo 'PASS both PDFs and the embedded file manifests'
if [ "${1:-}" = '--records' ]; then
    python3 -I "$kit/tools/check_records.py"
    echo 'Records only. The proof computations were not rerun.'
else
    sh "$v4/run.sh" "$@"
fi
