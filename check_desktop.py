"""Run under a virtual display after installation. Reads local metrics only when invoked."""
import tempfile, tkinter as tk, json
from tkinter import filedialog,ttk
from pathlib import Path
from desktop import main

def exercise():
    original=tk.Tk.mainloop
    done=[]
    with tempfile.TemporaryDirectory() as folder:
        file=Path(folder)/"report.json"
        filedialog.asksaveasfilename=lambda **kw:str(file)
        def check(root):
            frame=root.winfo_children()[0]
            read,save=[w for w in frame.winfo_children() if isinstance(w,ttk.Button)]
            assert save.instate(["disabled"])
            read.invoke()
            def poll():
                if save.instate(["disabled"]):
                    root.after(100,poll)
                    return
                save.invoke()
                report=json.loads(file.read_text())
                assert all(k in report for k in ("cpu","memory","disk","temperature_c"))
                done.append(True)
                root.destroy()
            root.after(100,poll)
            root.after(30000,root.destroy)
            original(root)
        tk.Tk.mainloop=check
        main()
    assert done
    print("PASS desktop read button and JSON report export")
if __name__=="__main__":exercise()
