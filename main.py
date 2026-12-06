from datetime import datetime
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from tkinter import messagebox as msgb
from widgets import *
import logic
import report
import customtkinter as ctk
schoola,schoolb,schoolc="XYC SCHOOL","Rohini Sec7","Delhi-110085"
#----ROOT----   
root=ctk.CTk()
root.geometry("1920x980")
root.title("Attendance Analyser")
root.minsize(1920,980)
root.maxsize(1920,980)
ctk.set_appearance_mode("dark")

#----FRAMES AND WEIGHT CONFIGURATION----
mdi=frame(root,748,1920,7,0,29,28)
mic=frame(root,748,1920,7,0,29,28)
qdi=frame(root,748,1920,7,0,29,28)
qic=frame(root,748,1920,7,0,29,28)

for a in range(38):
    root.grid_rowconfigure(a,weight=1)
for b in range(28):
    root.grid_columnconfigure(b,weight=1)

for c in range(29):
    mdi.grid_rowconfigure(c,weight=1)
    mic.grid_rowconfigure(c,weight=1)
    qdi.grid_rowconfigure(c,weight=1)
    qic.grid_rowconfigure(c,weight=1)
for d in range(28):
    mdi.grid_columnconfigure(d,weight=1)
    mic.grid_columnconfigure(d,weight=1)
    qdi.grid_columnconfigure(d,weight=1)
    qic.grid_columnconfigure(d,weight=1)

#----LOAD FRAMES IN LOGIC----
logic.load_logic(mdi,mic,qdi,qic)

#----TOP AND BOTTOM LABLES----
topl=label(root,"Attendance Analyser",0,0,3,28,1)
spacer(root,3,0,1,28)
spacer(root,36,0,1,28)

#----FRANE SWITCHER----
seg=ctk.CTkSegmentedButton(root,values=["M-Direct Input","M-Import CSV","Q-Direct Input","Q-Import CSV"],command=logic.sego,corner_radius=10,)
seg.grid (row=4,column=0,rowspan=2,columnspan=28,sticky="nsew",pady=3,padx=3)
seg.set("M-Direct Input")
mdi.tkraise()
spacer(root,6,0,1,28)

#----ERROR LABEL MDI----
errl=label(mdi,"This label will be destroyed only after every thing is self validated.",24,0,2,28,1)

#----ENTRY FIELDS----
ctnamee=entry(mdi,"CT Name",0,0,1,14,1)
classe=entry(mdi,"Class",0,14,1,14,1)
classe.configure(state="disabled")

ctnamee.bind("<KeyRelease>",logic.valctn)
classe.bind("<KeyRelease>",logic.valcls)
ctnamee.bind("<KeyRelease-Return>",logic.lockct)
classe.bind("<KeyRelease-Return>",logic.lockcls)

label(mdi,"Total Working Days",1,0,1,4,1)
twdindl=label(mdi,"",1,13,1,1,1)
twds=slider(mdi,10,27,17,logic.twdcom,1,4,1,9)
twds.configure(state="disabled")

#----SCROLLABLE TABLE----
scrolt=scrollable_frame(mdi,438,1920,6,0,17,28)
for sco in range(28):
    scrolt.grid_columnconfigure(sco,weight=1)

label(mdi,"S.no.",4,0,2,2,1)
label(mdi,"Name",4,2,2,11,1)
label(mdi,"Days Present",4,13,2,3,1)
label(mdi,"Percentage",4,16,2,3,1)
label(mdi,"Marks",4,19,2,3,1)
label(mdi,"Grade",4,22,2,3,1)
label(mdi,"Performance",4,25,2,3,1)

#----MONTH WISE DATE RANGE----
daterl=label(mdi,"Date Range(auto)",2,14,1,14,1)
logic.monwisel(daterl)
monopt=optmenu(mdi,["January","February","March","April","May","June","July","August","September","October","November","December"],logic.monsec,2,0,1,14,1)

#----ROW CREATOR SLIDER GLOBALS----
logic.loadrow(scrolt)
#----ROW CREATOR SLIDER----
num=26
label(mdi,"Number of students:",1,14,1,4,1)
nums=slider(mdi,5,50,45,logic.nums,1,18,1,6)
numsl=label(mdi,num,1,24,1,2,1)
numb=button(mdi,"OK",lambda: logic.rowc(logic.nums.get()),1,26,1,2,1)

#----LOGIC LOADER----
logic.logic_common(ctnamee,errl,classe,twds,"",twdindl,nums,num,numsl)

#----REPORT LOADER----
def genrep():
    report.loadrep(
        schoola,
        schoolb,
        schoolc,
        logic.acdyear,
        logic.mon,
        logic.clas,
        logic.ctn,
        logic.twd,
        logic.num,
        logic.datmas
    )
    report.rep()
th=button(mdi,"Genrep",genrep,28,0,2,28,1)

root.mainloop()
