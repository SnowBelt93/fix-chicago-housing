"""The River star on ward pages (Jan. 1, 2027)."""
T = {
 "North of the river": ("Al norte del río", "河北岸", "Na północ od rzeki"),
 "West of the river": ("Al oeste del río", "河西岸", "Na zachód od rzeki"),
 "South of the river": ("Al sur del río", "河南岸", "Na południe od rzeki"),
 "West and south of the river": ("Al oeste y al sur del río", "河西岸和南岸", "Na zachód i południe od rzeki"),
 "North and west of the river": ("Al norte y al oeste del río", "河北岸和西岸", "Na północ i zachód od rzeki"),
 "North and south of the river": ("Al norte y al sur del río", "河北岸和南岸", "Na północ i południe od rzeki"),
}
R = [
 [r"^for streets in (\d{4})$", "para calles en $1", "$1年用于街道", "na ulice w $1 r."],
]
