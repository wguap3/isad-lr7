from hashlib import sha256
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
target = root / "data" / "raw_dataset.csv"
expected = (root / "data" / "source.sha256").read_text().strip()
url = "https://archive.ics.uci.edu/static/public/560/seoul+bike+sharing+demand.zip"

if target.exists() and sha256(target.read_bytes()).hexdigest() == expected:
    print(f"Проверен {target.relative_to(root)}")
else:
    with urlopen(url, timeout=60) as response:
        archive = BytesIO(response.read())
    with ZipFile(archive) as source:
        contents = source.read("SeoulBikeData.csv")
    if sha256(contents).hexdigest() != expected:
        raise SystemExit("Контрольная сумма UCI не совпала с зафиксированной версией.")
    temporary = target.with_suffix(".csv.tmp")
    temporary.write_bytes(contents)
    temporary.replace(target)
    print(f"Восстановлен {target.relative_to(root)}")
