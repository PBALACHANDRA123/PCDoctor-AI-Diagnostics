"""Consent-based local resource report with optional file export."""
import json, threading, queue
from pcdoctor import snapshot

def main():
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk
    app=tk.Tk()
    app.title("PC Doctor · Local snapshot")
    frame=ttk.Frame(app,padding=20)
    frame.pack(expand=True,fill='both')
    ttk.Label(frame,text="PC Doctor",font=("TkDefaultFont",20,"bold")).pack(anchor="w")
    ttk.Label(frame,text="Read CPU, RAM, disk usage and available temperatures once. Data stays on this device.").pack(anchor="w",pady=10)
    status=tk.StringVar(value="Select Read to consent. No changes will be made.")
    ttk.Label(frame,textvariable=status).pack(anchor="w")
    results=tk.Text(frame,width=76,height=16,wrap="word",state="disabled")
    results.pack(fill="both",expand=True,pady=12)
    messages=queue.Queue()
    current={}
    def save():
        path=filedialog.asksaveasfilename(defaultextension=".json",filetypes=[("Report","*.json")])
        if not path:return
        try:
            with open(path,'x',encoding='utf-8') as file:
                json.dump(current,file,indent=2)
        except OSError:
            messagebox.showerror("Export","Choose a new, writable filename.")
    def measure():
        try:messages.put(snapshot())
        except Exception:messages.put(None)
    def poll():
        try:record=messages.get_nowait()
        except queue.Empty:
            app.after(100,poll)
            return
        read.config(state="normal")
        if not record:
            status.set("Read failed. Check operating system permissions.")
            return
        current.clear()
        current.update(record)
        results.config(state="normal")
        results.delete("1.0","end")
        for name,item in record.items():
            if name=="temperature_c":
                results.insert("end","Highest reported sensor temperature · "+(str(item)+" °C" if item is not None else "Unavailable"))
            else:
                results.insert("end",f"{name.upper()}  {item['percent']}%\n{item['note']}\n\n")
        results.config(state="disabled")
        status.set("Snapshot ready. These measurements do not predict hardware failure.")
        export.config(state="normal")
    def start():
        read.config(state="disabled")
        export.config(state="disabled")
        status.set("Reading local metrics…")
        threading.Thread(target=measure,daemon=True).start()
        app.after(100,poll)
    read=ttk.Button(frame,text="Read local metrics",command=start)
    read.pack(side="left")
    export=ttk.Button(frame,text="Save JSON",command=save,state="disabled")
    export.pack(side="right")
    app.mainloop()
if __name__=="__main__":main()
