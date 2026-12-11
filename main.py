import os

ENTRY = "BTC closes Sat at $48,564, the exact half-retrace of Thu's $46,693-$50,434 range, as $270M/day ETF inflows absorb the $584M long flush below $51,000."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
print(len(ENTRY))
