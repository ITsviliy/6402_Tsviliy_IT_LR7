from hashlib import md5
from io import BytesIO
from pathlib import Path
import re
from urllib.request import urlopen
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
target = root / "data/raw_dataset.csv"
metadata = (root / "data/raw_dataset.csv.dvc").read_text(encoding="utf-8")
expected = re.search(r"\bmd5: ([0-9a-f]{32})", metadata)[1]
url = "https://archive.ics.uci.edu/static/public/851/steel+industry+energy+consumption.zip"
member = "Steel_industry_data.csv"

with urlopen(url, timeout=60) as response:
    archive = response.read()
with ZipFile(BytesIO(archive)) as bundle:
    payload = bundle.read(member)
if md5(payload).hexdigest() != expected:
    raise SystemExit("Контрольная сумма UCI отличается от зафиксированной в DVC.")
target.write_bytes(payload)
print(f"Восстановлен {target.name}, MD5 {expected}.")
