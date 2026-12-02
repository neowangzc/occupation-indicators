"""下载或读取 O*NET 31.0 CSV 压缩包，校验后保存完整原包。"""
import argparse
import csv
import hashlib
import io
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
FILENAME = "db_31_0_csv.zip"
URL = "https://www.onetcenter.org/dl_files/database/" + FILENAME
SHA256 = "55033fc68b4c13ec23e7f74dc6378660f6e854e75d55d6e333ae0a761d3987cd"


def verify(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != SHA256:
        raise ValueError(f"压缩包 SHA-256 不匹配：{digest.hexdigest()}")


def export_tables(path, output):
    output.mkdir(parents=True, exist_ok=True)
    with ZipFile(path) as archive, TemporaryDirectory(dir=output) as temporary:
        stage = Path(temporary)
        # 固定 SHA-256 锁定输入；写入目标仅使用三个预设名称。
        for name in ("occupation_data.csv", "abilities.csv"):
            with archive.open("db_31_0_csv/" + name) as source:
                (stage / name).write_bytes(source.read())
        with (stage / "table_fields.csv").open("w", newline="", encoding="utf-8") as out:
            writer = csv.writer(out, lineterminator="\n")
            writer.writerow(["table", "rows", "field_position", "field"])
            for member in sorted(archive.namelist()):
                if not member.endswith(".csv"):
                    continue
                with archive.open(member) as stream:
                    rows = csv.reader(io.TextIOWrapper(stream, encoding="utf-8-sig", newline=""))
                    fields = next(rows)
                    count = sum(1 for _ in rows)
                for index, field in enumerate(fields, 1):
                    writer.writerow([Path(member).name, count, index, field])
        for item in stage.iterdir():
            item.replace(output / item.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--zip", type=Path, help="使用本地原始 ZIP")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "data/local")
    parser.add_argument("--export-dir", type=Path, help="重新生成两张原表和字段目录")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    target = args.output_dir / FILENAME
    if args.zip is None and target.exists():
        verify(target)
    else:
        with TemporaryDirectory(dir=args.output_dir) as temporary:
            stage = Path(temporary) / FILENAME
            with (args.zip.open("rb") if args.zip else urlopen(URL, timeout=120)) as source:
                with stage.open("wb") as out:
                    shutil.copyfileobj(source, out)
            verify(stage)
            stage.replace(target)
    if args.export_dir:
        export_tables(target, args.export_dir)
    print(f"已校验 O*NET 31.0 完整压缩包 {target}")


if __name__ == "__main__":
    main()
