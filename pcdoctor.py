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

def hottest(psutil):
    try:
        groups=psutil.sensors_temperatures()
        return max((x.current for entries in groups.values() for x in entries
                    if isinstance(x.current,(float,int)) and math.isfinite(x.current)), default=None)
    except (AttributeError,NotImplementedError,OSError):
        return None

def snapshot():
    import psutil
    drive=shutil.disk_usage(Path(sys.prefix).anchor or os.sep)
    report=summarize(dict(cpu=psutil.cpu_percent(interval=1),
                          memory=psutil.virtual_memory().percent,
                          disk=100*drive.used/drive.total))
    report["temperature_c"]=hottest(psutil)
    return report

def main(argv=None):
    parser=argparse.ArgumentParser(prog="pcdoctor",description=__doc__)
    parser.add_argument("--consent",action="store_true",
                        help="Read CPU, RAM, disk usage and available temperatures once")
    parser.add_argument("--output",metavar="FILE",help="Write the JSON report to FILE instead of stdout")
    parser.add_argument("--version",action="version",version="pcdoctor 0.3.0")
    args=parser.parse_args(argv)
    if not args.consent:
        parser.error("Use --consent to read metrics locally. Nothing is read without it.")
    try:
        report=snapshot()
    except ModuleNotFoundError as error:
        if "psutil" in str(error):
            print("psutil is required: python -m pip install 'psutil>=5.9,<8'",file=sys.stderr)
            raise SystemExit(2)
        raise
    payload=json.dumps(report,indent=2)
    if args.output:
        Path(args.output).write_text(payload+"\n",encoding="utf-8")
        print(f"wrote {args.output}")
    else:
        print(payload)
if __name__=="__main__":
    main()
