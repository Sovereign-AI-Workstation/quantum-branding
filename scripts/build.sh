#!/usr/bin/env bash
# Export raster assets from logo/svg into dist/ (gitignored).
# Requires: rsvg-convert (librsvg2-bin), ImageMagick (convert or magick).
# Status: tested with librsvg 2.x and ImageMagick 6.9 on Debian.
set -euo pipefail
cd "$(dirname "$0")/.."

SVG=logo/svg
OUT=dist
IM=$(command -v magick || command -v convert)
rm -rf "$OUT"; mkdir -p "$OUT"/{png,ico}

for v in on-dark on-light mono; do
  for s in 64 128 256 512; do
    rsvg-convert -h "$s" "$SVG/mark-$v.svg" -o "$OUT/png/mark-$v-$s.png"
  done
  rsvg-convert -h 128 "$SVG/lockup-$v.svg" -o "$OUT/png/lockup-$v-128h.png"
done

for v in dark light; do
  for s in 16 32 48 64 128 256 512 1024; do
    rsvg-convert -w "$s" "$SVG/app-icon-$v.svg" -o "$OUT/png/app-icon-$v-$s.png"
  done
done

# favicon.ico (light rendering; browsers prefer favicon.svg when offered)
for s in 16 32 48; do rsvg-convert -w "$s" "$SVG/favicon.svg" -o "$OUT/ico/fav-$s.png"; done
"$IM" "$OUT"/ico/fav-{16,32,48}.png "$OUT/ico/favicon.ico"
rm "$OUT"/ico/fav-*.png

# Social preview (GitHub: 1280x640)
rsvg-convert -h 200 "$SVG/lockup-on-dark.svg" -o "$OUT/lockup-tmp.png"
"$IM" -size 1280x640 xc:"$(python3 -c "import json;print(json.load(open('tokens/colors.json'))['dark']['bg']['\$value'])")" \
  "$OUT/lockup-tmp.png" -gravity center -composite "$OUT/png/social-preview.png"
rm "$OUT/lockup-tmp.png"

echo "built $(find "$OUT" -type f | wc -l) files in $OUT/"
