"""Đo DOM/iterparse trong hai tiến trình mới, cùng tệp lô của B."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time

import psutil
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
TAG = "{http://university.example/academic}registration"


def measure(mode, path):
    start = time.perf_counter()
    if mode == "DOM":
        tree = etree.parse(path)
        count = sum(1 for _ in tree.iter(TAG))
    else:
        count = 0
        for _, node in etree.iterparse(path, events=("end",), tag=TAG):
            count += 1
            node.clear()
            while node.getprevious() is not None:
                del node.getparent()[0]
    seconds = time.perf_counter() - start
    mem = psutil.Process().memory_info()
    if hasattr(mem, "peak_wset"):
        peak_bytes = mem.peak_wset
    else:
        import resource
        peak_bytes = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        if sys.platform != "darwin":
            peak_bytes *= 1024
    return dict(mode=mode, count=count, seconds=round(seconds, 3),
                peak_MiB=round(peak_bytes / 1024**2, 1))


if __name__ == "__main__":
    if len(sys.argv) == 3:
        print(json.dumps(measure(*sys.argv[1:])))
    else:
        record = etree.tostring(etree.parse(str(ROOT / "samples/valid/V2.xml")).getroot())
        with tempfile.TemporaryDirectory() as work:
            batch = Path(work) / "batch.xml"
            with batch.open("wb") as stream:
                stream.write(b"<batch>")
                for _ in range(20000):
                    stream.write(record)
                stream.write(b"</batch>")
            print(f"batch: {batch.stat().st_size} bytes")
            for mode in ("DOM", "iterparse"):
                raw = subprocess.check_output([sys.executable, __file__, mode, str(batch)])
                result = json.loads(raw)
                assert result["count"] == 20000
                print(result)
