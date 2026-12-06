#----MODULES----
from datetime import datetime
from widgets import *
import customtkinter as ctk
acdyear,mon,clas,ctn,twd="2026","December","VIII-A","XYZ",26
#----GLOBALS----
mdi,mic,qdi,qic=None,None,None,None
widmas, datmas = [], []
#----LOADER----
def load_logic(a,b,c,d):
    global mdi,mic,qdi,qic
    mdi,mic,qdi,qic=a,b,c,d
#----SEGMENTED BUTTON----
def sego(val):
    if val=="M-Direct Input":
        mdi.tkraise()
    elif val=="M-Import CSV":
        mic.tkraise()
    elif val=="Q-Direct Input":
        qdi.tkraise()
    else:
        qic.tkraise()

#----INPUT VALIDATORS MDI----
#----LOADER----
ctnamee,errl,classe,twds,se,twdindl,nums,num,numsl=None,None,None,None,None,None,None,None,None
def logic_common(a,b,c,d,e,f,g,h,i):
    global ctnamee,errl,classe,twds,se,twdindl,nums,num,numsl
    ctnamee,errl,classe,twds,se,twdindl,nums,num,numsl=a,b,c,d,e,f,g,h,i
        
#----CT NAME----
def valctn(event):
    classe.configure(state="disabled")
    val=ctnamee.get()
    if val.strip()=="":
        errl.configure(text="CT name can't be empty.")
        ctnamee.configure(border_color="#D53037")
        return
    try:
        float(val)
        errl.configure(text="CT name must contain letters only.")
        ctnamee.configure(border_color="#D53037")
        return
    except ValueError:
        pass
    if len(val)>15:
        errl.configure(text="CT name exceeds character limit of 15.")
        ctnamee.configure(border_color="#D53037")
        return
    errl.configure(text="Press enter to lock in.")
    ctnamee.configure(border_color="#00FFFF")

def lockct(event):
    global ctn
    val=ctnamee.get()
    if val.strip()=="":
        errl.configure(text="CT name can't be empty.")
        ctnamee.configure(border_color="#D53037")
        return
    try:
        float(val)
        errl.configure(text="CT name must contain letters only.")
        ctnamee.configure(border_color="#D53037")
        return
    except ValueError:
        pass
    if len(val)>15:
        errl.configure(text="CT name exceeds character limit of 15.")
        ctnamee.configure(border_color="#D53037")
        return
    
    ctn=val
    errl.configure(text="Done")
    ctnamee.configure(border_color="#07D242",state="disabled")
    classe.configure(state="normal")
#----valcls----
def valcls(event):
    val=classe.get()
    """se.configure(state="disabled")"""
    if val.strip()=="":
        errl.configure(text="Class name can't be empty.")
        classe.configure(border_color="#D53037")
        return
    try:
        float(val)
        errl.configure(text="Class name must contain letters.")
        classe.configure(border_color="#D53037")
        return
    except ValueError:
        pass
    if len(val)>5:
        errl.configure(text="Class name exceeds the character limit of 5.")
        classe.configure(border_color="#D53037")
        return
    errl.configure(text="Press enter to lock in.")
    classe.configure(border_color="#00FFFF")
    
def lockcls(event):
    global clas
    val=classe.get()
    if val.strip()=="":
        errl.configure(text="Class name can't be empty.")
        classe.configure(border_color="#D53037")
        return
    try:
        float(val)
        errl.configure(text="Class name must contain letters.")
        classe.configure(border_color="#D53037")
        return
    except ValueError:
        pass
    if len(val)>5:
        errl.configure(text="Class name exceeds the character limit of 5.")
        classe.configure(border_color="#D53037")
        return
    
    clas=val
    errl.configure(text="Done")
    classe.configure(border_color="#07D242",state="disabled")
    twds.configure(state="normal")    

#----TWD----
def twdcom(val):
    global twd
    twd=int(val)
    twdindl.configure(text=twd)
    nums.configure(state="normal")

#----STUDENT CLASS----
class Student:
    def __init__(self):
        self.name=""
        self.dp=0
        self.per=0
        self.marks=0
        self.grade=""
        self.remark=""

#----MONTH WISE DATE RANGE----
daterl=None
def monwisel(a):
    global daterl
    daterl=a

def monsec(val):
    global mon
    tod=datetime.today().strftime("%d-%m-%Y")
    yea=tod[-4:]
    mons={"January":f"1 Jan {yea} to 31 Jan {yea}",
          "February":f"1 Feb {yea} to 28/29 Feb {yea}",
          "March":f"1 Mar {yea} to 31 Mar {yea}",
          "April":f"1 Apr {yea} to 30 Apr {yea}",
          "May":f"1 May {yea} to 31 May {yea}",
          "June":f"1 Jun {yea} to 30 Jun {yea}",
          "July":f"1 Jul {yea} to 31 Jul {yea}",
          "August":f"1 Aug {yea} to 31 Aug {yea}",
          "September":f"1 Sep {yea} to 30 Sep {yea}",
          "October":f"1 Oct {yea} to 31 Oct {yea}",
          "November":f"1 Nov {yea} to 30 Nov {yea}",
          "December":f"1 Dec {yea} to 31 Dec {yea}"}
    daterl.configure(text=mons[val])

#----STUDENT INPUT VALIDATION AND LOCK IN----
#----NAME VALIDATION----
def valname(event,ind):
    val=widmas[ind][1].get()
    if event.keysym=="Return":
        return
    if val.strip()=="":
        errl.configure(text="Student name can't be empty.")
        widmas[ind][1].configure(border_color="#D53037")
        return
    try:
        float(val)
        errl.configure(text="Student name must contain letters.")
        widmas[ind][1].configure(border_color="#D53037")
        return
    except ValueError:
        pass
    if len(val)>10:
        errl.configure(text="Student name exceeds the character limit of 10.")
        widmas[ind][1].configure(border_color="#D53037")
        return
    errl.configure(text="Press enter to lock in.")
    widmas[ind][1].configure(border_color="#00FFFF")

#----LOCK IN NAME----
def lockname(ind):
    val=widmas[ind][1].get()
    if val.strip()=="":
        errl.configure(text="Student name can't be empty.")
        widmas[ind][1].configure(border_color="#D53037")
        return
    try:
        float(val)
        errl.configure(text="Student name must contain letters.")
        widmas[ind][1].configure(border_color="#D53037")
        return
    except ValueError:
        pass
    if len(val)>10:
        errl.configure(text="Student name exceeds the character limit of 10.")
        widmas[ind][1].configure(border_color="#D53037")
        return
    widmas[ind][1].configure(border_color="#07D242",state="disabled")
    widmas[ind][2].configure(state="normal")
    datmas[ind].name=val
    errl.configure(text="Done")

#----DP VALIDATION----
def valdp(event,ind):
    val=widmas[ind][2].get()

    if event.keysym=="Return":
        return
    
    if val.strip()=="":
        errl.configure(text="Days present can't be empty.")
        widmas[ind][2].configure(border_color="#D53037")
        return
    try:
        val=int(val)
    except ValueError:
        errl.configure(text="Days present must contain integers only.")
        widmas[ind][2].configure(border_color="#D53037")
        return
    if val>twd:
        errl.configure(text="Days persent can't be greater than total working days.")
        widmas[ind][2].configure(border_color="#D53037")
        return
    widmas[ind][2].configure(border_color="#00FFFF")
    errl.configure(text="Press enter to lock in.")

#---LOCK DP----
def lockdp(ind):
    val=widmas[ind][2].get()
    
    if val.strip()=="":
        errl.configure(text="Days present can't be empty.")
        widmas[ind][2].configure(border_color="#D53037")
        return
    try:
        val=int(val)
    except ValueError:
        errl.configure(text="Days present must contain integers only.")
        widmas[ind][2].configure(border_color="#D53037")
        return
    
    if val>twd:
        errl.configure(text="Days persent can't be greater than total working days.")
        widmas[ind][2].configure(border_color="#D53037")
        return
    #DP
    datmas[ind].dp=val
    
    #PERCENTAGE
    datmas[ind].per = round((datmas[ind].dp / twd) * 100, 2)

    #MARKS
    datmas[ind].marks = round(datmas[ind].per / 20, 2)

    #OTHERS
    if datmas[ind].per>=96:
        datmas[ind].grade="A+"
        datmas[ind].remark="Excellent"
        fg="#00FA0A"
        tx="#000000"
    elif datmas[ind].per>=91:
        datmas[ind].grade="A"
        datmas[ind].remark="Very Good"
        fg="#00FFFF"
        tx="#000000"
    elif datmas[ind].per>=86:
        datmas[ind].grade="B"
        datmas[ind].remark="Good"
        fg="#00FFFF"
        tx="#000000"
    elif datmas[ind].per>=81:
        datmas[ind].grade="C"
        datmas[ind].remark="Improve"
        fg="#FF6800"
        tx="#000000"
    elif datmas[ind].per>=76:
        datmas[ind].grade="D"
        datmas[ind].remark="Bad"
        fg="#FF0000"
        tx="#000000"
    else:
        datmas[ind].grade="F"
        datmas[ind].remark="Very Bad"
        fg="#000000"
        tx="#FFFFFF"

    #DATA DISPLAY
    tempa=[datmas[ind].per,datmas[ind].marks,datmas[ind].grade,datmas[ind].remark]
    for count,ite in enumerate(tempa):
        widmas[ind][count+3].configure(text=ite)
    for d in range(7):
        widmas[ind][d].configure(fg_color=fg,text_color=tx)
    widmas[ind][2].configure(state="disabled",border_color="#07D242")
    if len(widmas)==ind+1:
        errl.configure(text="Done")
        return
    widmas[ind+1][1].configure(state="normal")
    errl.configure(text="Done")
#----ROW CREATION GLOBALS----
scrolt=None
def loadrow(a):
    global scrolt
    scrolt=a

#----ROW CREATION----
def rowc(num):
    global widmas,datmas
    num=int(num)
    for e in range(num):
        #WIDGET
        snol=label(scrolt,f"{e+1}.",e,0,1,2,1)
        namee=entry(scrolt,"Name",e,2,1,11,1)
        dpe=entry(scrolt,"Days Present",e,13,1,3,1)
        perl=label(scrolt,"-",e,16,1,3,1)
        marksl=label(scrolt,"-",e,19,1,3,1)
        gradel=label(scrolt,"-",e,22,1,3,1)
        reml=label(scrolt,"-",e,25,1,3,1)

        #KEY
        namee.bind("<KeyRelease>",lambda event,ind=e: valname(event,ind))
        namee.bind("<Return>",lambda event,ind=e: lockname(ind))
        dpe.bind("<KeyRelease>",lambda event,ind=e: valdp(event,ind))
        dpe.bind("<Return>",lambda event,ind=e: lockdp(ind))

        #FIRST
        if e==0:
            dpe.configure(state="disabled")
        else:
            namee.configure(state="disabled")
            dpe.configure(state="disabled")
        #GlOBAL
        datmas.append(Student())
        widmas.append([snol,namee,dpe,perl,marksl,gradel,reml])

#----NUMS----
def nums(i):
    global num
    num=int(i)
    numsl.configure(text=num)
