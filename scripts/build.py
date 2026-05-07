from pathlib import Path

evidence_dir = Path("../evidence")
output = Path("../generated-blocklist.txt")

domains = []

for path in evidence_dir.iterdir():
    if path.is_dir():
        domains.append(path.name)

output.write_text("\n".join(sorted(domains)) + "\n")

print(f"Wrote {len(domains)} domains")