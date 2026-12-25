mkdir -p dl out; B=https://www.thecha.org/sites/default/files
curl -sSL -m 300 -A "Mozilla/5.0" -o dl/s.pdf -w '%{http_code}\n' "$B/2026-10/Cabrini-NOW-Wrap-up-Community-Event-Presentation-Slides_10.26_Dev.pdf"
curl -sSL -m 300 -A "Mozilla/5.0" -o dl/r.pdf -w '%{http_code}\n' "$B/2026-09/2026-CabriniNow-Report_09.26_Development.pdf"
for f in s r; do pdfinfo dl/$f.pdf | grep Pages; pdftotext -layout dl/$f.pdf out/$f.txt; pdftoppm -r 45 -jpeg -jpegopt quality=55 dl/$f.pdf out/$f; done
du -sh out
tar czf - out | openssl smime -encrypt -binary -aes256 -stream -outform DER -out cha.bin cert.pem
