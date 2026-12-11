import os

SENTENCE = "BTC closes tomorrow at $45,800 as the Fed-hike selloff breaks the $46,650 low on heavy volume."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
os.chmod("/output/entry.txt", 0o644)
print(f"entry.txt written: {len(SENTENCE)} characters")
