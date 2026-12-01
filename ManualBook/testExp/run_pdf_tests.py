#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ekstrak & uji seluruh contoh program .dap dari kedua dokumen PDF/LaTeX di ManualBook/:
  - panduan_pseudocode_dap.tex       -> testExp/dap/prog_01.dap .. prog_NN.dap
  - panduan_pseudocode_mahasiswa.tex -> testExp/mahasiswa/prog_01.dap .. prog_NN.dap

Menjalankan setiap file lewat binary ../../dap -run dan mencocokkan stdout aktual
dengan bagian Output yang tertulis di dokumen.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MANUAL_DIR = HERE.parent
DAP_BIN = MANUAL_DIR.parent / ("dap.exe" if os.name == "nt" else "dap")

TARGETS = [
    ("dap", MANUAL_DIR / "panduan_pseudocode_dap.tex"),
    ("mahasiswa", MANUAL_DIR / "panduan_pseudocode_mahasiswa.tex"),
]

BOX_RE = re.compile(
    r"\\begin\{programbox\}\{([^\}]+)\}(.*?)\\end\{programbox\}", re.DOTALL
)
CODE_RE = re.compile(
    r"\\begin\{lstlisting\}\[style=dapraw\]\n(.*?)\\end\{lstlisting\}", re.DOTALL
)
IO_RE = re.compile(
    r"\\textbf\{\\sffamily\\footnotesize\s+(Input|Output):\}\n"
    r"\\begin\{lstlisting\}\[style=iocode\]\n(.*?)\\end\{lstlisting\}",
    re.DOTALL,
)


def run_suite(name: str, tex_path: Path):
    out_dir = HERE / name
    out_dir.mkdir(parents=True, exist_ok=True)
    # Bersihkan file lama di folder target
    for old in out_dir.glob("*.dap"):
        old.unlink()

    tex = tex_path.read_text(encoding="utf-8")
    boxes = BOX_RE.findall(tex)

    passed = 0
    failed = 0
    warnings = 0
    records = []

    for idx, (title, body) in enumerate(boxes, start=1):
        code_m = CODE_RE.search(body)
        io_blocks = IO_RE.findall(body)
        stdin_data = ""
        expected_out = None
        for kind, content in io_blocks:
            if kind == "Input":
                stdin_data = content
            elif kind == "Output":
                expected_out = content

        dap_file = out_dir / f"prog_{idx:02d}.dap"
        if not code_m or expected_out is None:
            failed += 1
            records.append(
                dict(file=str(dap_file.relative_to(HERE)), title=title, ok=False, reason="missing code/output")
            )
            continue

        code = code_m.group(1)
        dap_file.write_text(code, encoding="utf-8", newline="\n")

        proc = subprocess.run(
            [str(DAP_BIN), "-run", str(dap_file)],
            input=stdin_data,
            text=True,
            capture_output=True,
            timeout=10,
        )
        warn_lines = [
            l for l in proc.stderr.splitlines()
            if "Inconsistence" in l or "DAP.p" in l or "DAP.s" in l
        ]
        ok = (proc.returncode == 0) and (proc.stdout == expected_out)
        reason = "OK"
        if proc.returncode != 0:
            reason = f"rc={proc.returncode}: {proc.stderr.strip()}"
        elif proc.stdout != expected_out:
            reason = f"stdout mismatch: got={proc.stdout!r}, expected={expected_out!r}"

        if ok:
            passed += 1
        else:
            failed += 1
        if warn_lines:
            warnings += 1

        records.append(
            dict(
                file=str(dap_file.relative_to(HERE)),
                title=title,
                ok=ok,
                warnings=warn_lines,
                reason=reason,
            )
        )

    print(f"[{name}] {passed}/{len(boxes)} PASS, {failed} FAIL, {warnings} WARNINGS")
    for r in records:
        if not r["ok"]:
            print(f"  FAIL {r['file']} ({r['title']}): {r['reason']}")
        elif r["warnings"]:
            print(f"  WARN {r['file']} ({r['title']}): {r['warnings']}")
    return dict(name=name, total=len(boxes), passed=passed, failed=failed, warnings=warnings, tests=records)


def main():
    if not DAP_BIN.exists():
        print(f"ERROR: Binary DAP tidak ditemukan di {DAP_BIN}")
        sys.exit(1)

    summary = []
    total_fail = 0
    for name, tex_path in TARGETS:
        res = run_suite(name, tex_path)
        summary.append(res)
        total_fail += res["failed"]

    (HERE / "results.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    grand_pass = sum(r["passed"] for r in summary)
    grand_total = sum(r["total"] for r in summary)
    print(f"\nTOTAL PDF EXAMPLES: {grand_pass}/{grand_total} PASS")
    sys.exit(0 if total_fail == 0 else 1)


if __name__ == "__main__":
    main()
