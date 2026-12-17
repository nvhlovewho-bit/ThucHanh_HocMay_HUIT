"""Kiểm tra cấu trúc, cú pháp và thực thi notebook trong kernel mới."""
import argparse
import ast
import json
import os
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--week", type=int, choices=range(1, 7))
    parser.add_argument("--static-only", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    notebooks = sorted((root / "notebooks").glob(f"Tuan{args.week}_*.ipynb" if args.week else "*.ipynb"))
    if not notebooks:
        raise SystemExit("Không tìm thấy notebook.")
    reports = []
    expected_exercises = {1: 6, 2: 7, 3: 6, 4: 9, 5: 5, 6: 7}
    for path in notebooks:
        nb = nbformat.read(path, as_version=4)
        nbformat.validate(nb)
        week = int(path.name[4])
        exercise_headers = [c.source for c in nb.cells if c.cell_type == "markdown"
                            and c.source.startswith(("## I.", "## II."))]
        assert len(exercise_headers) == expected_exercises[week], (path, len(exercise_headers))
        code_cells = [c for c in nb.cells if c.cell_type == "code"]
        for i, cell in enumerate(code_cells):
            ast.parse(cell.source, filename=f"{path.name}:code_cell_{i}")
        print(f"STATIC PASS: {path.name} | {len(exercise_headers)} bài | {len(code_cells)} cell code", flush=True)
        if args.static_only:
            continue
        start = time.perf_counter()
        client = NotebookClient(nb, timeout=600, kernel_name="python3",
                                resources={"metadata": {"path": str(root)}},
                                allow_errors=False)
        try:
            client.execute()
        except Exception:
            failed_dir = root / "executed"
            failed_dir.mkdir(exist_ok=True)
            nbformat.write(nb, failed_dir / path.name)
            for cell in nb.cells:
                for output in cell.get("outputs", []):
                    if output.output_type == "error":
                        print("\n".join(output.get("traceback", [])), flush=True)
            raise
        destination = root / "executed"
        destination.mkdir(exist_ok=True)
        nbformat.write(nb, destination / path.name)
        errors = [o for c in nb.cells for o in c.get("outputs", []) if o.output_type == "error"]
        assert not errors
        csvs = list((root / "outputs" / f"tuan{week}").glob("*.csv"))
        assert csvs, f"Không có bảng xuất cho tuần {week}"
        report = {"notebook": path.name, "week": week, "exercises": len(exercise_headers),
                  "code_cells": len(code_cells), "csv_outputs": len(csvs),
                  "seconds": round(time.perf_counter() - start, 2), "status": "PASS"}
        reports.append(report)
        print("EXECUTION PASS:", json.dumps(report, ensure_ascii=False), flush=True)
        for cell in nb.cells:
            for output in cell.get("outputs", []):
                if output.output_type == "stream" and output.get("text"):
                    print(output.text[:2500], flush=True)
        out_report = destination / f"validation_tuan{week}.json"
        out_report.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        # Kết quả thực thi là artifact CI; notebook nguồn được giữ gọn.
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path and reports:
        with open(summary_path, "a", encoding="utf-8") as stream:
            stream.write("| Notebook | Bài | Cell code | CSV | Giây | Trạng thái |\n")
            stream.write("|---|---:|---:|---:|---:|---|\n")
            for r in reports:
                stream.write(f"| {r['notebook']} | {r['exercises']} | {r['code_cells']} | "
                             f"{r['csv_outputs']} | {r['seconds']} | {r['status']} |\n")


if __name__ == "__main__":
    main()
