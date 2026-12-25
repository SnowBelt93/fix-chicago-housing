mkdir -p dl out
for n in 1426 1522 1399 1552 1553 1434 1439 522 1509 1503; do
  code=$(curl -sSL -m 300 -A "Mozilla/5.0" -o dl/PD$n.pdf -w '%{http_code}' https://gisapps.chicago.gov/gisimages/zoning_pds/PD$n.pdf || true)
  echo "PD$n $code $(stat -c %s dl/PD$n.pdf) $(pdfinfo dl/PD$n.pdf 2>/dev/null | grep -E 'Pages|Page size' | tr -s ' ' | tr '\n' ' ')"
  pdftotext -layout dl/PD$n.pdf out/PD$n.txt 2>/dev/null || true
  pdftoppm -r 26 -gray -jpeg -jpegopt quality=55 dl/PD$n.pdf out/PD$n 2>/dev/null || true
done
du -sh out
tar czf - out | openssl smime -encrypt -binary -aes256 -stream -outform DER -out thumbs.bin cert.pem
ls -la thumbs.bin
