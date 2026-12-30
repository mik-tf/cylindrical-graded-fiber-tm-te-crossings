#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PAPER_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
SRC="$SCRIPT_DIR/certify_fiber_crossings.c"
BUILD_DIR="$PAPER_DIR/code/.build"
mkdir -p "$BUILD_DIR"

CFLAGS_COMMON="-std=c99 -pedantic -Wall -Wextra -Werror -ffp-contract=off -mno-fma -fno-builtin"

echo "=== Compiling C99 certifier (-O0, -O2, UBSan) ==="
gcc $CFLAGS_COMMON -O0 "$SRC" -o "$BUILD_DIR/cert_O0"
gcc $CFLAGS_COMMON -O2 "$SRC" -o "$BUILD_DIR/cert_O2"
gcc $CFLAGS_COMMON -O1 -g -fsanitize=undefined -fno-sanitize-recover=all "$SRC" -o "$BUILD_DIR/cert_ubsan"

echo "=== Checking zero FMA instructions (objdump -d) and zero libm symbols (nm -u) ==="
objdump -d "$BUILD_DIR/cert_O0" > "$BUILD_DIR/obj_O0.asm"
objdump -d "$BUILD_DIR/cert_O2" > "$BUILD_DIR/obj_O2.asm"
nm -u "$BUILD_DIR/cert_O2" > "$BUILD_DIR/nm_O2.txt"
if grep -Eiq '\bv?fn?m(add|sub)' "$BUILD_DIR/obj_O0.asm"; then
  echo "ERROR: FMA instruction detected in -O0 binary!" >&2
  exit 1
fi
if grep -Eiq '\bv?fn?m(add|sub)' "$BUILD_DIR/obj_O2.asm"; then
  echo "ERROR: FMA instruction detected in -O2 binary!" >&2
  exit 1
fi
echo "FMA=0 check: O0_fma=0 O2_fma=0"
if grep -Eq '\b(sin|cos|tan|exp|log|sqrt|pow|j0|j1|y0|y1|fesetround)\b' "$BUILD_DIR/nm_O2.txt"; then
  echo "ERROR: Unexpected external math symbol detected!" >&2
  exit 1
fi
echo "Zero external math/libm symbols confirmed."

OUT_O0="$BUILD_DIR/out_O0.txt"
OUT_O2="$BUILD_DIR/out_O2.txt"
OUT_UB="$BUILD_DIR/out_ubsan.txt"

"$BUILD_DIR/cert_O0" > "$OUT_O0"
"$BUILD_DIR/cert_O2" > "$OUT_O2"
"$BUILD_DIR/cert_ubsan" > "$OUT_UB"

SHA_O0=$(sha256sum "$OUT_O0" | awk '{print $1}')
SHA_O2=$(sha256sum "$OUT_O2" | awk '{print $1}')
SHA_UB=$(sha256sum "$OUT_UB" | awk '{print $1}')

echo "SHA256 O0:    $SHA_O0"
echo "SHA256 O2:    $SHA_O2"
echo "SHA256 UBSan: $SHA_UB"

if [ "$SHA_O0" != "$SHA_O2" ] || [ "$SHA_O0" != "$SHA_UB" ]; then
  echo "ERROR: Output mismatch across -O0 / -O2 / UBSan!" >&2
  exit 1
fi

echo "-O0 == -O2 == UBSan byte-identical SHA-256: $SHA_O0"
cat "$OUT_O2"

rm -rf "$BUILD_DIR"
