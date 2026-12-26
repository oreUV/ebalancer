"""Millimetre editor. Build in a temporary directory so invalid changes do not replace the last successful export."""
import tkinter as tk
from tkinter import ttk,messagebox
from pathlib import Path
import json,subprocess,sys,shutil,tempfile,datetime,os,math
here=Path(__file__).resolve().parent
def read(name):return json.loads((here/name).read_text())
def rebuild(data):
    with tempfile.TemporaryDirectory(dir=here) as temp:
        tmp=Path(temp)
        shutil.copy2(here/'build.py',tmp)
        (tmp/'dimensions.json').write_text(json.dumps(data,indent=2))
        proc=subprocess.run([sys.executable,str(tmp/'build.py')],capture_output=True,text=True)
        if proc.returncode:
            (here/'last_error.txt').write_text(proc.stdout+proc.stderr,encoding='utf8')
            raise ValueError('Check the dimensions you changed. See last_error.txt for details.\n'+proc.stderr[-550:])
        stamp=datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f')
        backup=here/'History'/stamp
        backup.mkdir(parents=True)
        for item in ['dimensions.json','Build']:
            if (here/item).exists():shutil.move(str(here/item),str(backup/item))
            shutil.move(str(tmp/item),str(here/item))
        return (here/'Build'/'Checks.txt').read_text()
if __name__=='__main__':
    root=tk.Tk();root.title('EB-01   |   Chassis dimensions')
    fields={}; defaults=read('defaults.json'); current=read('dimensions.json')
    ttk.Label(root,text='EB-01   /   Design parameters',font=('Segoe UI',16,'bold')).pack(anchor='w',padx=16,pady=10)
    ttk.Label(root,text='All values in mm. Check the STEP fit study after every change.').pack(anchor='w',padx=16)
    tabs=ttk.Notebook(root);tabs.pack(padx=16,pady=12,fill='both',expand=True)
    keys=list(defaults)
    start=0
    for group,nextkey in [('Frame','rear_diameter'),('Rear','omni_x'),('Front','sensor_pitch'),('Sensors','pcb_length'),('Boards','m3_clearance'),('Fasteners',None)]:
        stop=keys.index(nextkey) if nextkey else len(keys)
        panel=ttk.Frame(tabs,padding=12);tabs.add(panel,text=' '+group+' ')
        for i,k in enumerate(keys[start:stop]):
            ttk.Label(panel,text=k.replace('_',' ').capitalize(),width=31).grid(row=i,column=0,sticky='w',pady=3)
            fields[k]=tk.StringVar(value=str(current[k]))
            ttk.Entry(panel,textvariable=fields[k],width=12).grid(row=i,column=1)
            ttk.Label(panel,text='  Default '+str(defaults[k])).grid(row=i,column=2,sticky='w')
        start=stop
    def run():
        btn.config(state='disabled');status.set('Building and checking parts. Please wait...');root.update()
        try:
            data={k:float(v.get()) for k,v in fields.items()}
            if any(not math.isfinite(a) or a<=0 for a in data.values()):raise ValueError('Use positive millimetres only.')
            result=rebuild(data)
            status.set('Saved in Build. Prior version in History.')
            messagebox.showinfo('Rebuild complete',result)
        except Exception as err:
            status.set('Build failed. Review inputs and previous files.')
            messagebox.showerror('Unable to build',str(err))
        finally:btn.config(state='normal')
    status=tk.StringVar(value='Changes are saved on successful rebuild.')
    ttk.Label(root,textvariable=status).pack(padx=16,anchor='w')
    bar=ttk.Frame(root);bar.pack(fill='x',padx=16,pady=12)
    ttk.Button(bar,text='Load defaults',command=lambda:[v.set(str(defaults[k])) for k,v in fields.items()]).pack(side='left')
    btn=ttk.Button(bar,text='Save and rebuild CAD + STL',command=run);btn.pack(side='right')
    root.mainloop()
