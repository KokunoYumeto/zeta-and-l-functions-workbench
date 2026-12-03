#!/usr/bin/env python3
"""Replay the CUE review from source-only temporary folders. CC0 1.0.

Run from any directory; the delivered directory layout supplies the inputs.
Requires Python, SymPy, PyMuPDF and the TeX installation used by the builder.
"""
import datetime
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import fitz

CODE = Path(__file__).resolve().parent
REVIEW = CODE.parent
ROOT = REVIEW.parent.parent
PAPER = ROOT / "papers/cue_derivatives"
STEM = "SER_ALPOGE_I_ZEROS_papers_cue_derivatives"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pdf_text(path):
    with fitz.open(path) as doc:
        return [page.get_text() for page in doc]


def main():
    record = {
        "date": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "reviewer": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
        "replay_driver": str(Path(__file__).resolve().relative_to(ROOT)),
        "replay_driver_sha256": sha(Path(__file__).resolve()),
        "scope": "Fresh process in temporary folders initially containing only the delivered program or TeX and builder. Installed runtime dependencies remain available.",
        "programs": [],
    }
    programs = [
        (CODE / (STEM + "_review_checks.py"), 371),
        (ROOT / "code/cue/SER_ALPOGE_I_ZEROS_papers_cue_exact_checks.py", 355),
    ]
    for program, count in programs:
        with tempfile.TemporaryDirectory(prefix="ser_cue_review_exact_") as td:
            run = Path(td)
            shutil.copy2(program, run / program.name)
            completed = subprocess.run(
                [sys.executable, program.name, "--output", "checks.json"],
                cwd=run, capture_output=True, text=True, check=True,
            )
            result = json.loads((run / "checks.json").read_text())
            assert result["all_passed"] and result["check_count"] == count
            same = True
            if count == 371:
                current = json.loads(program.with_suffix(".json").read_text())
                same = all(result[k] == current[k] for k in result if k != "elapsed_seconds")
                assert same
            record["programs"].append({
                "source": str(program.relative_to(ROOT)),
                "source_sha256": sha(program),
                "checks": result["check_count"],
                "all_passed": result["all_passed"],
                "same_review_results_except_elapsed_seconds": same if count == 371 else None,
                "stdout": completed.stdout,
            })
    builder = ROOT / "code/build/SER_ALPOGE_I_ZEROS_papers_build.py"
    tex = PAPER / (STEM + ".tex")
    pdf = PAPER / (STEM + ".pdf")
    with tempfile.TemporaryDirectory(prefix="ser_cue_review_build_") as td:
        run = Path(td)
        shutil.copy2(builder, run / builder.name)
        shutil.copy2(tex, run / tex.name)
        completed = subprocess.run(
            [sys.executable, builder.name, "--repair-runtime", tex.name],
            cwd=run, capture_output=True, text=True, check=True,
        )
        result = json.loads((run / (STEM + "_build_record.json")).read_text())
        pages = pdf_text(run / pdf.name)
        same = pages == pdf_text(pdf)
        assert result["result"] == "PASS" and same
        record["build"] = {
            "tex_sha256": sha(tex),
            "delivered_pdf_sha256": sha(pdf),
            "builder_sha256": sha(builder),
            "pages": len(pages),
            "same_page_text_as_delivered_pdf": same,
            "fresh_build_record": result,
        }
    record["result"] = "PASS"
    (REVIEW / "CLEAN_REPLAY.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({"result": record["result"], "program_checks": [r["checks"] for r in record["programs"]], "pdf_pages": record["build"]["pages"]}))


if __name__ == "__main__":
    main()
