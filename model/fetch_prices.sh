#!/bin/zsh
# Slow, spaced fetch of weekly price history for beta regression.
# Yahoo rate-limits aggressively; we back off hard between symbols.
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
OUT="$(cd "$(dirname "$0")/.." && pwd)/data/prices"
mkdir -p "$OUT"
# 2019-12-01 -> 2022-12-09 weekly
P1=1575158400
P2=1670630400
SYMS=(HZNP %5EGSPC JAZZ VRTX INCY UTHR BMRN NBIX AMGN)
for attempt in 1 2 3 4 5; do
  allok=1
  for s in $SYMS; do
    name=${s//\%5E/IDX_}
    f="$OUT/$name.json"
    if [[ -s "$f" ]] && python3 -c "import json;d=json.load(open('$f'));assert d['chart']['result'][0]['timestamp']" 2>/dev/null; then
      continue
    fi
    code=$(curl -s -o "$f" -w "%{http_code}" --max-time 30 \
      -H "User-Agent: $UA" -H "Accept: application/json" \
      "https://query2.finance.yahoo.com/v8/finance/chart/$s?period1=$P1&period2=$P2&interval=1wk")
    echo "attempt=$attempt $name http=$code size=$(wc -c < "$f" 2>/dev/null)"
    if [[ "$code" != "200" ]]; then allok=0; rm -f "$f"; fi
    sleep 20
  done
  if [[ $allok == 1 ]]; then echo "ALL_FETCHED"; break; fi
  echo "backing off before attempt $((attempt+1))"
  sleep 90
done
echo DONE
ls -la "$OUT"
