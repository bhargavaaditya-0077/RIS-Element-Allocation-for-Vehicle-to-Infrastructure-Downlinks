"""Appends the console output of every run to results.txt, one block per run.
"""
from __future__ import annotations

import os
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path
from typing import Callable

LOG_DIR = Path(__file__).resolve().parent / "logs"
RESULTS = LOG_DIR / "results.txt"
_ENV = "RIS_RUNLOG_ACTIVE"


class _Tee:
    """Console stream that also keeps a clean copy (progress bars -> last state)."""

    def __init__(self, stream, sink):
        self.stream, self.sink, self.buf = stream, sink, ""

    def write(self, s: str) -> int:
        n = self.stream.write(s)
        self.buf += s
        while "\n" in self.buf:
            line, self.buf = self.buf.split("\n", 1)
            self.sink(_last_state(line) + "\n")
        if "\r" in self.buf:
            self.buf = _last_state(self.buf)
        return n

    def flush(self) -> None:
        self.stream.flush()

    def close_line(self) -> None:
        if self.buf.strip():
            self.sink(_last_state(self.buf) + "\n")
        self.buf = ""

    def __getattr__(self, name):
        return getattr(self.stream, name)


def _last_state(text: str) -> str:
    parts = [p for p in text.split("\r") if p.strip()]
    return parts[-1] if parts else ""


def _machine() -> str:
    """Host, GPU, torch and CUDA version of the run."""
    import platform
    import socket
    try:
        import torch
        gpu = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "no GPU"
        tv, cv = torch.__version__, torch.version.cuda
    except Exception:
        gpu, tv, cv = "?", "?", "?"
    return f"{socket.gethostname()} | {platform.system()} | {gpu} | torch {tv} | CUDA {cv}"


def _pop_id() -> str:
    a = sys.argv
    if "--id" in a:
        i = a.index("--id")
        rid = a[i + 1] if i + 1 < len(a) else "?"
        del a[i: i + 2]
        return rid
    return "no-id"


def run(main: Callable[[], int | None]) -> int:
    """Run main() with logging; returns its exit code."""
    rid = _pop_id()
    if os.environ.get(_ENV):
        return int(main() or 0)
    os.environ[_ENV] = "1"
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    t0, start = time.time(), datetime.now()
    live = LOG_DIR / f"{rid}_{start:%Y%m%d_%H%M%S}.txt"
    fh = open(live, "w", encoding="utf-8", buffering=1)
    cmd = "python " + " ".join(Path(sys.argv[0]).name if i == 0 else (f'"{x}"' if " " in x or "*" in x else x)
                               for i, x in enumerate(sys.argv))
    head = (f"\n{'=' * 100}\n----- {rid}   started {start:%Y-%m-%d %H:%M:%S} -----\n"
            f"command: {cmd}  (--id {rid})\nmachine: {_machine()}\n{'-' * 100}\n")
    fh.write(head)
    out, err = _Tee(sys.stdout, fh.write), _Tee(sys.stderr, fh.write)
    sys.stdout, sys.stderr = out, err
    code, state = 1, "ERROR"
    try:
        code = int(main() or 0)
        state = "OK" if code == 0 else f"ERROR (exit code {code})"
    except KeyboardInterrupt:
        state, code = "STOPPED (Ctrl+C)", 130
        print("\n[STOPPED] interrupted by the user")
    except SystemExit as e:
        code = int(e.code or 0) if isinstance(e.code, int) or e.code is None else 1
        state = "OK" if code == 0 else f"ERROR (exit code {code})"
    except Exception:
        traceback.print_exc()
        state, code = "ERROR (exception, see traceback above)", 1
    finally:
        out.close_line(); err.close_line()
        sys.stdout, sys.stderr = out.stream, err.stream
        end = datetime.now()
        mins = (time.time() - t0) / 60.0
        fh.write(f"{'-' * 100}\n----- {rid}   ended {end:%Y-%m-%d %H:%M:%S}   duration {mins:.1f} min   "
                 f"result: {state} -----\n")
        fh.close()
        block = live.read_text(encoding="utf-8")
        with open(RESULTS, "a", encoding="utf-8") as f:
            f.write(block)
        print(f"[LOG] {rid}: {state} -> appended to {RESULTS}")
    return code
