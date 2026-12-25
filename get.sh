mkdir -p dl out; B=https://www.thecha.org/sites/default/files
curl -sSL -m 300 -A "Mozilla/5.0" -o dl/r.pdf "$B/2026-09/2026-CabriniNow-Report_09.26_Development.pdf"
for q in 7 21 23 25 27 28; do pdftoppm -r 130 -jpeg -jpegopt quality=75 -f $q -l $q dl/r.pdf out/r$q; done
get(){ curl -sSL -m 60 -A "Mozilla/5.0" "$1" -o pg.html -w "%{http_code} $1\n"; grep -oE 'https?://[^" )]+\.(jpg|jpeg|png|webp)' pg.html | grep -viE 'logo|avatar|gravatar|icon|sponsor|banner|950w|struct|social|retina|-[0-9]{2,3}x[0-9]+|-1536x|-1024x|\[' | sort -u > urls.txt; k=0; mkdir -p out/$2; while read u; do k=$((k+1)); [ $k -gt 30 ] && break; curl -sSL -m 40 -A "Mozilla/5.0" "$u" -o out/$2/$k.img || true; echo "$2/$k $u" >> out/list.txt; done < urls.txt; echo "$2 $k"; }
while read u n; do [ -n "$u" ] && get "$u" "$n"; done < pages.txt
for f in out/*/*.img; do convert "$f[0]" -resize '1500x1500>' -quality 74 "${f%.img}.jpg" 2>/dev/null; rm -f "$f"; done
du -sh out
tar czf - out | openssl smime -encrypt -binary -aes256 -stream -outform DER -out noma.bin cert.pem
