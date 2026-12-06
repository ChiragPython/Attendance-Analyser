#----MODULES----
from reportlab.lib import colors 
from reportlab.pdfgen import canvas
import random

#----FUNCTIONS----
def c(x):
    return x*28.34645669291339

#----GLOBALS AND LOADER----
schoola,schoolb,schoolc,acdyear,mon,clas,ctn,twd,num,datmas=None,None,None,None,None,None,None,None,None,None
def loadrep(a,b,c,d,e,f,g,h,i,j):
    global schoola,schoolb,schoolc,acdyear,mon,clas,ctn,twd,num,datmas
    schoola,schoolb,schoolc,acdyear,mon,clas,ctn,twd,num,datmas=a,b,c,d,e,f,g,h,i,j

def rep():
    #----PDF----
    pdf=canvas.Canvas(f"Attendance Report {mon}.pdf",pagesize=(c(17),c(24)))

    #----MAIN BORDER----
    pdf.rect(c(1),c(1),c(15),c(22))

    #----HEADING----
    pdf.drawImage(r"D:\My Documents\OneDrive\Desktop\Attendance Analyser\assets\Blue.png",c(1.3),c(19),c(14.4),c(3.7))

    #----SUB BIXES OF DETAILS----
    for a in [[1.5,17.6],[8.75,17.6],[1.5,16.3],[8.75,16.3]]:
        pdf.drawImage(r"D:\My Documents\OneDrive\Desktop\Attendance Analyser\assets\Blue2.png",c(a[0]-0.01),c(a[1]+0.01),c(0.29),c(0.96))
        pdf.roundRect(c(a[0]),c(a[1]),c(6.75),c(1),5)
        
    #----TABLE----
    pdf.rect(c(1.5),c(8.5),c(14),c(7.5))
    pdf.line(c(1.5),c(15),c(15.5),c(15))
    pdf.line(c(4.5),c(8.5),c(4.5),c(16))
    pdf.line(c(10),c(8.5),c(10),c(16))

    #----HEADING----
    pdf.setFillColor(colors.HexColor("#FFFFFF"))
    pdf.setFont("Helvetica-Bold",c(0.5))
    pdf.drawCentredString(c(8.5),c(22),"ATTENDANCE REPORT")

    pdf.setFont("Helvetica-Bold",c(0.6))
    pdf.drawString(c(1.6),c(21),str(schoola))

    pdf.setFont("Helvetica-Bold",c(0.4))
    pdf.drawString(c(1.6),c(20.3),str(schoolb))

    pdf.setFont("Helvetica",c(0.3))
    pdf.drawString(c(1.6),c(19.8),str(schoolc))

    #----HEADER DETAILS----
    pdf.setFont("Helvetica-Bold",c(0.5))
    pdf.drawRightString(c(15.2),c(21),"Academic year:")
    pdf.drawRightString(c(15.2),c(20),"Month:")

    pdf.setFont("Helvetica",c(0.4))
    pdf.drawRightString(c(15.2),c(20.5),str(acdyear))
    pdf.drawRightString(c(15.2),c(19.5),str(mon))

    #----SUB DETAILS----
    pdf.setFillColor(colors.HexColor("#000000"))
    for b in [[2,17.9,"Class:",clas,3.6],[9.2,17.9,"CT Name:",ctn,11.7],[2,16.6,"TWD:",twd,3.5],[9.2,16.6,"No. of Students:",num,13.2]]:
        pdf.setFont("Helvetica-Bold",c(0.5))
        pdf.drawString(c(b[0]),c(b[1]),str(b[2]))
        pdf.setFont("Helvetica",c(0.5))
        pdf.drawString(c(b[4]),c(b[1]),str(b[3]))

    #----CALCULATIONS----
    lis,hei=[0,0,0,0,0,0],[0,0,0,0,0,0]
    for ca in range(len(datmas)):
        if datmas[ca].grade=="A+":
            lis[0]+=1
            hei[0]+=0.1
        elif datmas[ca].grade=="A":
            lis[1]+=1
            hei[1]+=0.1
        elif datmas[ca].grade=="B":
            lis[2]+=1
            hei[2]+=0.1
        elif datmas[ca].grade=="C":
            lis[3]+=1
            hei[3]+=0.1
        elif datmas[ca].grade=="D":
            lis[4]+=1
            hei[4]+=0.1
        else:
            lis[5]+=1
            hei[5]+=0.1

    #----HEADERS----
    pdf.setFont("Helvetica-Bold",c(0.55))
    pdf.drawCentredString(c(3),c(15.3),"Grade")
    pdf.drawCentredString(c(7.25),c(15.3),"Percentage Range")
    pdf.drawCentredString(c(12.75),c(15.3),"Number of Students")

    #----CONTENT----
    pdf.setFont("Helvetica",c(0.5))
    tabx=14
    for da,d in enumerate([["A+","100%-96%",lis[0]],
              ["A","95%-91%",lis[1]],
              ["B","90%-86%",lis[2]],
              ["C","85%-81%",lis[3]],
              ["D","80%-76%",lis[4]],
              ["F","75% and lower",lis[5]]]):
        if da==5:
            pdf.drawCentredString(c(3),c(tabx),d[0])
            pdf.drawCentredString(c(7.25),c(tabx),d[1])
            pdf.drawCentredString(c(12.75),c(tabx),str(d[2]))
            continue
        pdf.drawCentredString(c(3),c(tabx),d[0])
        pdf.drawCentredString(c(7.25),c(tabx),d[1])
        pdf.drawCentredString(c(12.75),c(tabx),str(d[2]))
        pdf.line(c(1.5),c(tabx-0.3),c(15.5),c(tabx-0.3))
        tabx-=1
        
    #----GRAPH----
    #X
    pdf.line(c(3),c(2),c(15.2),c(2))
    pdf.line(c(15),c(2.2),c(15.2),c(2))
    pdf.line(c(15),c(1.8),c(15.2),c(2))

    #Y
    pdf.line(c(3),c(2),c(3),c(8))
    pdf.line(c(2.8),c(7.8),c(3),c(8))
    pdf.line(c(3.2),c(7.8),c(3),c(8))

    #Y lABELS
    pdf.setFont("Helvetica",c(0.4))
    stdy=6.5
    for g in "^|Students":
        pdf.drawString(c(1.6),c(stdy),g)
        stdy-=0.4
        
    for f in [[3,10],[4,20],[5,30],[6,40],[7,50]]:
        pdf.line(c(2.8),c(f[0]),c(3.2),c(f[0]))
        pdf.drawString(c(2.3),c(f[0]-0.1),str(f[1]))

    #0
    pdf.drawString(c(2.7),c(1.8),"0")

    #X LABELS
    pdf.drawCentredString(c(8.5),c(1.2),"Grade ->")

    #DATA
    for ind,dat in enumerate([[4,"#2ECC71","A+"],[6,"#3498DB","A"],[8,"#F1C40F","B"],[10,"#E67E22","C"],[12,"#E74C3C","D"],[14,"#BB0000","F"]]):
        pdf.setFillColor(colors.HexColor(dat[1]))
        pdf.rect(c(dat[0]),c(2),c(1),c(hei[ind]),fill=1)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawCentredString(c(dat[0]+0.5),c(hei[ind]+2.2),str(lis[ind]))
        pdf.drawCentredString(c(dat[0]+0.5),c(1.6),dat[2])

    #----STDUENT WISE DEATILS----
    pdf.showPage()

    #HEIGHT CALCULATIONS
    tabh=1.5+(int(num)*0.5)
    if tabh>21:
        tabhh=tabh-19
        tabh=21

    #TABLE
    pdf.rect(c(1),c(1),c(15),c(22))

    for h in [1.5,3,8,10.25,12.2,15.5]:
        pdf.line(c(h),c(22.5),c(h),c(22.5-tabh))

    pdf.line(c(1.5),c(22.5),c(15.5),c(22.5))
    pdf.line(c(1.5),c(21.5),c(15.5),c(21.5))
    pdf.line(c(1.5),c(22.5-tabh),c(15.5),c(22.5-tabh))

    #HEADERS
    pdf.setFont("Helvetica-Bold",c(0.4))
    for j in [["S.no.",2.25],["Name",5.5],["Present",9.125],["centage",11.2],["Performance",13.9]]:
        pdf.drawCentredString(c(j[1]),c(21.7),j[0])
    pdf.drawCentredString(c(9.125),c(22.1),"Days")
    pdf.drawCentredString(c(11.375),c(22.1),"Per-")

    #DATA
    datx=20.7
    for j,dat in enumerate(datmas):
        pdf.setFont("Helvetica",c(0.35))
        pdf.drawCentredString(c(2.25),c(datx),f"{j+1}.")
        pdf.drawCentredString(c(5.5),c(datx),dat.name)
        pdf.drawCentredString(c(9.125),c(datx),str(dat.dp))
        pdf.drawCentredString(c(11.375),c(datx),f"{dat.per}%")
        pdf.drawCentredString(c(13.85),c(datx),dat.remark)
        datx-=0.5
        if datx<1.2:
            pdf.showPage()

            pdf.rect(c(1),c(1),c(15),c(22))

            for h in [1.5,3,8,10.25,12.2,15.5]:
                pdf.line(c(h),c(22.5),c(h),c(23-tabhh))

            pdf.line(c(1.5),c(22.5),c(15.5),c(22.5))
            pdf.line(c(1.5),c(21.5),c(15.5),c(21.5))
            pdf.line(c(1.5),c(23-tabhh),c(15.5),c(23-tabhh))

            pdf.setFont("Helvetica-Bold",c(0.4))
            for j in [["S.no.",2.25],["Name",5.5],["Present",9.125],["centage",11.2],["Performance",13.9]]:
                pdf.drawCentredString(c(j[1]),c(21.7),j[0])
            pdf.drawCentredString(c(9.125),c(22.1),"Days")
            pdf.drawCentredString(c(11.375),c(22.1),"Per-")

            datx=20.7

    #----FINAL PAGE----
    pdf.showPage()

    #BORDER
    pdf.rect(c(1),c(1),c(15),c(22))

    #TABLE
    pdf.rect(c(1.5),c(17.5),c(14),c(5))

    for k in [21.5,20.5,19.5,18.5]:
        pdf.line(c(1.5),c(k),c(15.5),c(k))
    pdf.line(c(8.5),c(22.5),c(8.5),c(17.5))

    #HEADERS
    pdf.setFont("Helvetica-Bold",c(0.6))
    for l in [[21.7,"Overall Percentage"],[20.7,"Max Percentage"],[19.7,"Min Percentage"],[18.7,"Average Daily Strength"],[17.7,"Performance"]]:
        pdf.drawString(c(1.8),c(l[0]),l[1])

    #CALCULATIONS
    pera=[n.per for n in datmas]

    maxa=max(pera)
    maxi=pera.index(maxa)
    maxs=datmas[maxi].name

    mina=min(pera)
    mini=pera.index(mina)
    mins=datmas[mini].name

    over=round(((sum(pera))/int(num)),2)
    aver=round((over/100)*int(num),0)

    if over>=96:
        perf="Excellent"
    elif over>=91:
        perf="Very Good"
    elif over>=86:
        perf="Good"
    elif over>=81:
        perf="Needs Improvement"
    elif over>76:
        perf="Bad"
    else:
        perf="Very Bad"

    #DATA
    pdf.setFont("Helvetica",c(0.6))
    pdf.drawString(c(8.8),c(21.7),f"{over}%")
    pdf.drawString(c(8.8),c(20.7),f"{maxa}% of {maxs}")
    pdf.drawString(c(8.8),c(19.7),f"{mina}% of {mins}")
    pdf.drawString(c(8.8),c(18.7),f"{aver} students")
    pdf.drawString(c(8.8),c(17.7),perf)

    #SIGNATURE
    pdf.setFont("Helvetica",c(0.4))
    for n in [[2,3.5],[10,11.5]]:
        pdf.line(c(n[0]),c(14.5),c(n[0]+5),c(14.5))
        pdf.drawString(c(n[1]),c(14),"Signature")

    pdf.setFont("Helvetica-Bold",c(0.6))
    pdf.drawCentredString(c(4.5),c(13.3),"Class Teacher")
    pdf.drawCentredString(c(12.5),c(13.3),"Principal")

    pdf.setFont("Helvetica-Bold",c(0.5))
    pdf.drawCentredString(c(8.5),c(11),"***--END OF REPORT--***")

    pdf.save()
