"""Read-only, local diagnostic snapshot. No identifiers or network calls."""
import argparse, json, math, os, shutil, sys
from pathlib import Path

def summarize(readings):
    suggestions = {"cpu":"Check sustained usage in the process monitor.",
                   "memory":"Review memory use by application.",
                   "disk":"Review storage usage and backup status."}
    report={}
    for key, tip in suggestions.items():
        value=readings[key]
        if type(value) not in (int,float) or not math.isfinite(value) or not 0<=value<=100:
            raise ValueError("Invalid percentage")
        report[key]={"percent":round(value,2),"review":value>=90,
                     "note":tip if value>=90 else "Below 90% at sampling time."}
    return report

def snapshot():
    import psutil
    drive=shutil.disk_usage(Path(sys.prefix).anchor or os.sep)
    return summarize(dict(cpu=psutil.cpu_percent(interval=1),
                          memory=psutil.virtual_memory().percent,
                          disk=100*drive.used/drive.total))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--consent",action="store_true",help="Read CPU, RAM and disk percentages once")
    if not parser.parse_args().consent:
        parser.error("Use --consent to read metrics locally")
    print(json.dumps(snapshot(),indent=2))
if __name__=="__main__":
    main()
