from tkinter import *
import ctypes
ii=101
flags=0
flags_entry=0
root=Tk()
f=open("config","r")
out=f.readlines()
rec=[]
f.close()
entry1=None
for i in out:
    s=i.strip()
    rec.append(s)
for i in rec:
    l=i.split("=")
    n=l[0]
    v=l[1]
    if n=="father_window_wight":
        wight=v
    if n=="father_window_hight":
        hight=v
    if n=="father_window_title":
        title=v
root.title(title)
root.geometry(f"{wight}x{hight}")
listof= Toplevel(root)
listof.title("菜单")
def savecpp():
    global ii
    f=open("config","r")
    ex=[]
    out=f.readlines()
    rec=[]
    f.close()
    for i in out:
        s=i.strip()
        rec.append(s)
    for i in rec:
        l=i.split("=")
        n=l[0]
        v=l[1]
        if n=="button_x":
            ex.append(int(v))
        if n=="button_y":
            ex.append(int(v))
        if n=="button_wight":
            ex.append(int(v))
        if n=="button_hight":
            ex.append(int(v))
        if n=="button_id":
            x=ex[0]
            y=ex[1]
            w=ex[2]
            h=ex[3]
            ii=ii+1
            idb=f"ID_BUTTON_{v}"
            str2=f"#define ID_BUTTON_{v} {ii}\n"
            strs=f"CreateWindow('BUTTON','{v}',WS_TABSTOP|WS_VISIBLE|WS_CHILD|BS_DEFPUSHBUTTON,{x},{y},{w},{h},hwnd(HMENU){idb},hInstance,NULL);\n"
            f=open("main.cpp","a")
            f.write(str2)
            f.write(strs)
            f.close()
def newlab():
    global flags_entry,entry1
    flags_entry=1
    entry1 = Entry(listof)
    entry1.place(x=20, y=100, width=200, height=30)
def ok():
    if flags_entry==1:
        inpu=entry1.get()
        li=inpu.split()
        rec=[]
        print(li)
        for i in li:
            s=i.split("=")
            rec.append(s)
        print(rec)
        for i in rec:
            n=i[0]
            v=i[1]
            if n=="x":
                x=v
            if n=="y":
                y=v
            if n=="n":
                n1=v
            if n=="w":
                w=v
            if n=="h":
                h=v
            
            
        strs=f"button_x={x}\nbutton_y={y}\nbutton_wight={w}\nbutton_hight={h}\nbutton_id={n1}\n"
        f=open("config","a")
        f.write(strs)
        f.close()
            
        
def loop():
    lab_obj=None
    lab_text=""
    but=[]
    lis=root.winfo_children()
    for widget in lis:
        if isinstance(widget, Toplevel):
            continue
        widget.destroy()
        
    f=open("config","r")
    ex=[]
    out=f.readlines()
    rec=[]
    f.close()
    for i in out:
        s=i.strip()
        rec.append(s)
    for i in rec:
        l=i.split("=")
        n=l[0]
        v=l[1]
        if n=="button_x":
            ex.append(int(v))
        if n=="button_y":
            ex.append(int(v))
        if n=="button_wight":
            ex.append(int(v))
        if n=="button_hight":
            ex.append(int(v))
        if n=="button_id":
            bu=Label(root, text=v, relief="raised", borderwidth=2, bg="lightgray", fg="black")
            #bu=Button(root, text=v)
            bu.place(x=ex[0], y=ex[1], width=ex[2], height=ex[3])
            but.append(bu)
            but.append(v)
            ex.clear()
    def downB(e):
        global flags
        nonlocal lab_text,lab_obj
        flags=1
        print("[INFO] Down Right")
        lab_obj = root.winfo_containing(root.winfo_pointerx(), root.winfo_pointery())
        lab_text = lab_obj.cget("text")
        return None
    def rB(e):
        global flags
        print("[INFO] R Right")
        flags=0
        return None
    def drag(o):
        if flags==1:
            print("[INFO] Motion Right")
            x = root.winfo_pointerx() - root.winfo_rootx()
            y = root.winfo_pointery() - root.winfo_rooty()
            lab_obj.place(x=x,y=y)
            for i in range(len(out)):
            # 去除两端的空格、换行符等，再进行匹配
                if out[i].strip() == f"button_id={lab_text}":
                    out[i-3] = f"button_y={y}\n"  # 直接覆盖这一行
                    out[i-4] = f"button_x={x}\n"
                    print(f"✅ 保存按钮 '{lab_text}' 的位置: ({x}, {y})")
                    break
            with open("config", "w") as f:
                f.writelines(out)
    
    root.bind("<B1-Motion>", drag)
    root.bind("<Button-1>", downB)        # 左键按下
    root.bind("<ButtonRelease-1>", rB)
    

Button(listof, text="Refresh",command=loop).place(x=20, y=20, width=60, height=40)
Button(listof, text="NewLabel",command=newlab).place(x=20, y=60, width=60, height=40)
Button(listof, text="Ok",command=ok).place(x=20, y=120, width=60, height=40)
Button(listof, text="Save CPP",command=savecpp).place(x=20, y=180, width=60, height=40)
root.mainloop()
