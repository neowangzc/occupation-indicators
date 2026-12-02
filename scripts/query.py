"""离线检索职业研究、随仓分数和编码对应。输出 UTF-8 JSON。"""
import argparse
import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def json_lines(name):
    with (ROOT / "catalog" / name).open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def csv_rows(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream)


def search(term):
    hits = []
    for entry in json_lines("studies.jsonl"):
        keys = ("study_id", "citation", "title", "topic_zh", "indicators_zh", "source_classification")
        if term.casefold() in " ".join(entry[key] or "" for key in keys).casefold():
            hits.append({"record_type": "study", **{key: entry[key] for key in keys}})
    for entry in json_lines("supplements.jsonl"):
        keys = ("supplement_id", "title_zh", "native_unit_zh", "availability_zh")
        if term.casefold() in " ".join(entry[key] or "" for key in keys).casefold():
            hits.append({"record_type": "supplement", **{key: entry[key] for key in keys}})
    return hits


def study(study_id):
    rows = [r for r in csv_rows("data/research/fields.csv") if r["study_id"] == study_id]
    entry = next((r for r in json_lines("studies.jsonl") if r["study_id"] == study_id), None)
    supplement = next((r for r in json_lines("supplements.jsonl") if r["supplement_id"] == study_id), None)
    if entry is None and supplement is None and not rows:
        raise ValueError("研究 ID 未登记。可先用 search 检索研究目录。")
    return {
        "study_id": study_id,
        "catalog_record": entry,
        "supplement": supplement,
        "papers": [paper for paper in json_lines("papers.jsonl") if paper["study_id"] == study_id],
        "included_tables": sorted({r["table_path"] for r in rows}),
        "included_fields": [{"table": Path(r["table_path"]).stem, "field": r["field"],
                             "key": r["key"].split("|")} for r in rows],
    }


def score(table, field, conditions):
    record = next((r for r in csv_rows("data/research/fields.csv")
                   if Path(r["table_path"]).stem == table and r["field"] == field), None)
    if record is None:
        raise ValueError("此表未登记该字段。study 命令可列出随仓表、字段和键。")
    key_names = record["key"].split("|")
    criteria = {}
    for condition in conditions:
        name, separator, value = condition.partition("=")
        if not separator or name in criteria:
            raise ValueError("请把每个连接键写一次，格式为 key=value。")
        criteria[name] = value
    if set(criteria) != set(key_names):
        raise ValueError("这张表的完整连接键为 " + ", ".join(key_names))
    matches = [r for r in csv_rows(record["table_path"]) if all(r[k] == v for k, v in criteria.items())]
    if len(matches) > 1:
        raise ValueError("完整键在来源表中对应多行，请核查来源。")
    raw = matches[0][field] if matches else ""
    status = "key_absent" if not matches else "observed" if raw != "" else "missing"
    return {"study_id": record["study_id"], "version": record["version"], "table": record["table_path"],
            "classification": record["classification"], "key": criteria, "field": field,
            "value": raw if raw != "" else None, "status": status, "measure": record["description"],
            "source_url": record["canonical_source_url"]}


def route(route_id, code):
    entry = next((r for r in json_lines("crosswalks.jsonl") if r["route_id"] == route_id), None)
    if entry is None:
        raise ValueError("路线 ID 未登记，请查 catalog/crosswalks.jsonl。")
    result = {"route": entry, "source_code": code}
    if entry["candidate_table"] is None:
        result.update(status="source_links_only", candidates=None)
    else:
        rows = [r for r in csv_rows(entry["candidate_table"])
                if r["route_id"] == route_id and r["source_code"] == code]
        result.update(status=rows[0]["source_status"] if rows else "key_absent", candidates=rows)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("search", help="在研究与补充专题中搜索关键词").add_argument("term")
    commands.add_parser("study", help="查某项研究及其随仓表").add_argument("id")
    values = commands.add_parser("score", help="用完整键读取研究分数原值")
    values.add_argument("table", help="随仓 CSV 的文件名，不含扩展名")
    values.add_argument("field")
    values.add_argument("conditions", metavar="key=value", nargs="+")
    routes = commands.add_parser("route", help="查看一个原始职业码的全部候选")
    routes.add_argument("id")
    routes.add_argument("code")
    args = parser.parse_args()
    try:
        if args.command == "search":
            result = search(args.term)
        elif args.command == "study":
            result = study(args.id)
        elif args.command == "score":
            result = score(args.table, args.field, args.conditions)
        else:
            result = route(args.id, args.code)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
