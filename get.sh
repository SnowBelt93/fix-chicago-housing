mkdir -p dl out
p(){ n=$1; r=$2; shift 2; [ -f dl/$n.pdf ] || curl -sSL -m 300 -A "Mozilla/5.0" -o dl/$n.pdf https://gisapps.chicago.gov/gisimages/zoning_pds/PD$n.pdf; for q in "$@"; do pdftoppm -r $r -gray -jpeg -jpegopt quality=70 -f $q -l $q dl/$n.pdf out/$n-$q; done; }
p 1426 200 20 21 22 23 24 36 38 39 42 46 47 100 101 102 103 123 124
p 1522 170 4 5 7 9 10 11 12 26 27 28
p 1399 170 97 98 99
p 1552 170 23 26
p 1553 170 24 27
p 1434 150 23 24 29 30 32 33 38
p 1439 170 2 3 25 26 76 77 79 81 92
p 522 170 2 3 4 9 33 39 64 65 66 71 72 74 75 112
p 1509 170 2 67 70 72 73 83 37 38 39
p 1503 170 2 3 44 45 53 54 55 57 94
get(){ curl -sSL -m 60 -A "Mozilla/5.0" "$1" -o pg.html -w "%{http_code} $1\n"; grep -oE 'https?://[^" )]+\.(jpg|jpeg|png|webp)' pg.html | grep -viE 'logo|avatar|gravatar|icon|-150x|-300x|sponsor|banner' | sort -u > urls.txt; k=0; mkdir -p out/$2; while read u; do k=$((k+1)); [ $k -gt 45 ] && break; curl -sSL -m 40 -A "Mozilla/5.0" "$u" -o out/$2/$k.img || true; echo "$2/$k $u" >> out/list.txt; done < urls.txt; echo "$2 $k"; }
while read u n; do [ -n "$u" ] && get "$u" "$n"; done < pages.txt
curl -sSL -m 200 -A "Mozilla/5.0" -o dl/cha.pdf -w '%{http_code} cha\n' "https://www.thecha.org/sites/default/files/2025-06/Cabrini-NOW-Appendix-Vol-1-for-Public-Comment_06.25_Development.pdf"; pdfinfo dl/cha.pdf | grep Pages; pdftotext -layout dl/cha.pdf out/cha.txt; pdftoppm -r 40 -jpeg -jpegopt quality=60 -l 60 dl/cha.pdf out/cha
curl -sSL -m 60 -A "Mozilla/5.0" https://www.thecha.org/cabrini-now -o c.html; grep -oE 'href="[^"]+pdf"' c.html | sort -u | head -40
for f in out/*/*.img; do convert "$f[0]" -resize '1500x1500>' -quality 72 "${f%.img}.jpg" 2>/dev/null; rm -f "$f"; done
du -sh out
tar czf - out | openssl smime -encrypt -binary -aes256 -stream -outform DER -out hi.bin cert.pem; ls -la hi.bin
