#----MODULES----
import customtkinter as ctk

#----FONT----
fon={1:("calibri",20)}

#----LABEL----
def label(parent,tex,r,c,rs,cs,t):
    lbl=ctk.CTkLabel(parent,text=tex,font=fon[t],corner_radius=3)
    lbl.grid(row=r,column=c,rowspan=rs,columnspan=cs,sticky="nsew",pady=3,padx=3)
    return lbl

#----ENTRY----
def entry(parent,tex,r,c,rs,cs,t):
    ent=ctk.CTkEntry(parent,placeholder_text=tex,font=fon[t],corner_radius=3)
    ent.grid(row=r,column=c,rowspan=rs,columnspan=cs,sticky="nsew",pady=3,padx=3)
    return ent

#----BUTTON----
def button(parent,tex,com,r,c,rs,cs,t):
    btn=ctk.CTkButton(parent,text=tex,command=com,font=fon[t],corner_radius=3)
    btn.grid(row=r,column=c,rowspan=rs,columnspan=cs,sticky="nsew",pady=3,padx=3)
    return btn

#----SEGMENTED BUTTON----
def segbut(parent,val,com,r,c,rs,cs,t):
    sbut=ctk.CTkSegmentedButton(parent,values=val,command=com,font=fon[t],corner_radius=3)
    sbut.grid(row=r,column=c,rowspan=rs,columnspan=cs,sticky="nsew",pady=3,padx=3)
    return sbut

#----OPTION MENU----
def optmenu(*aa):
    if len(aa)==7:
        opt=ctk.CTkOptionMenu(aa[0],values=aa[1],font=fon[aa[6]])
        opt.grid(row=aa[2],column=aa[3],rowspan=aa[4],columnspan=aa[5],sticky="nsew",pady=3,padx=3)
    elif len(aa)==8:
        opt=ctk.CTkOptionMenu(aa[0],values=aa[1],command=aa[2],font=fon[aa[7]])
        opt.grid(row=aa[3],column=aa[4],rowspan=aa[5],columnspan=aa[6],sticky="nsew",pady=3,padx=3)
    return opt

#----FRAME----
def frame(parent,h,w,r,c,rs,cs):
    frm=ctk.CTkFrame(parent,height=h,width=w)
    frm.grid(row=r,column=c,rowspan=rs,columnspan=cs,sticky="nsew",pady=3,padx=3)
    return frm

#----SLIDER----
def slider(parent,f,t,nu,com,r,c,rs,cs):
    sld=ctk.CTkSlider(parent,from_=f,to=t,number_of_steps=nu,command=com)
    sld.grid(row=r,column=c,rowspan=rs,columnspan=cs,sticky="nsew",pady=3,padx=3)
    return sld

#----SCROLLABLE_FRAME----
def scrollable_frame(parent,h,w,r,c,rs,cs):
    scrl=ctk.CTkScrollableFrame(parent,height=h,width=w)
    scrl.grid(row=r,column=c,rowspan=rs,columnspan=cs,sticky="nsew",pady=3,padx=3)
    return scrl
    
#----SPACER LABEL----
def spacer(parent,r,c,rs,cs):
    spc=ctk.CTkLabel(parent,text="")
    spc.grid(row=r,column=c,rowspan=rs,columnspan=cs,sticky="nsew")
    return spc
    
#----NO COMMAND SLIDER----
def slidernc(parent,f,t,nu,r,c,rs,cs):
    sld=ctk.CTkSlider(parent,from_=f,to=t,number_of_steps=nu)
    sld.grid(row=r,column=c,rowspan=rs,columnspan=cs,sticky="nsew",pady=3,padx=3)
    return sld
