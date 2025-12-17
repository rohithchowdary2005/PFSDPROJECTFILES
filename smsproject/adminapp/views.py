from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from . import views

from .models import Admin,Course,Faculty,Student,FacultyCourseMapping
from .forms import AddFacultyForm,AddStudentForm,StudentForm


# Create your views here.

def admihome(request):
    auname = request.session["auname"]
    return render(request,"adminhome.html",{"adminuname":auname})

def studenthome(request):
    sid = request.session["sid"]
    return render(request,"studenthome.html",{"sid":sid})

def logout(request):
    return render(request,"login.html")

def checkadminlogin(request):
    adminuname = request.POST["uname"]  # request.GET("uname")  if method is get
    adminpwd = request.POST["pwd"]

    flag=Admin.objects.filter(Q(username=adminuname) & Q(password=adminpwd))
    print(flag)

    if flag:
        print("Login Success")
        request.session["auname"]=adminuname #creating session varaible(auname)
        return render(request,"adminhome.html",{"adminuname":adminuname})
    else:
        #return HttpResponse("Login Failed")
        msg="Login Failed"
        return render(request,"login.html",{"msg":msg})

def checkadminlogin(request):
    adminuname = request.POST["uname"]  # request.GET("uname")  if method is get
    adminpwd = request.POST["pwd"]

    flag=Admin.objects.filter(Q(username=adminuname) & Q(password=adminpwd))
    print(flag)

    if flag:
        print("Login Success")
        request.session["auname"]=adminuname #creating session varaible(auname)
        return render(request,"adminhome.html",{"adminuname":adminuname})
    else:
        #return HttpResponse("Login Failed")
        msg="Login Failed"
        return render(request,"studentlogin.html",{"msg":msg})


def viewstudents(request):
    students=Student.objects.all()
    count=Student.objects.count()
    auname = request.session["auname"]
    return render(request,"viewstudents.html",{"studentdata":students,"count":count,"adminuname":auname})

def viewfaculty(request):
    faculty=Faculty.objects.all()
    count = Faculty.objects.count()
    auname = request.session["auname"]
    return render(request,"viewfaculty.html",{"facultydata":faculty,"count":count,"adminuname":auname})

def viewcourses(request):
    courses=Course.objects.all()
    count = Course.objects.count()
    auname = request.session["auname"]

    return render(request,"viewcourses.html",{"coursesdata":courses,"count":count,"adminuname":auname})

def adminstudent(request):
    auname=request.session["auname"]
    return render(request,"adminstudent.html",{"adminuname":auname})

def adminfaculty(request):
    auname = request.session["auname"]
    return render(request,"adminfaculty.html",{"adminuname":auname})

def admincourse(request):
    auname = request.session["auname"]
    return render(request,"admincourse.html",{"adminuname":auname})

def addcourse(request):
    auname = request.session["auname"]
    return render(request,"addcourse.html",{"adminuname":auname})

def insertcourse(request):
    auname = request.session["auname"]
    if request.method=="POST":
         dept=  request.POST["dept"]
         program= request.POST["program"]
         ay= request.POST["ay"]
         sem= request.POST["sem"]
         year=request.POST["year"]
         ccode=request.POST["ccode"]
         ctitle= request.POST["ctitle"]
         ltps=request.POST["ltps"]
         credits=request.POST["credits"]

         course=Course(department=dept,program=program,academicyear=ay,semester =sem,year=year,coursecode =ccode,coursetitle=ctitle,ltps=ltps,credits=credits)

         Course.save(course)

         msg="Course add Successfully"

         return render(request,"addcourse.html",{"msg":msg,"adminuname":auname})


def deletecourse(request):
    courses = Course.objects.all()
    count = Course.objects.count()
    auname = request.session["auname"]

    return render(request, "deletecourse.html", {"coursesdata": courses, "count": count,"adminuname":auname})

def coursedeletion(request,cid):

    Course.objects.filter(id=cid).delete()

    #return HttpResponse("Course Deleted successfuly")

    return redirect("deletecourse")

def updatecourse(request):
    courses = Course.objects.all()
    count = Course.objects.count()
    auname=request.session["auname"]
    return render(request,"updatecourse.html",{"auname":auname,"courses":courses,"count":count})

def courseupdation(request,cid):
    auname = request.session["auname"]
    return render(request,"courseupdation.html",{"cid":cid,"adminuname":auname})

def courseupdated(request):
    auname = request.session["auname"]

    cid = request.POST["cid"]

    ctitle = request.POST["ctitle"]
    ltps = request.POST["ltps"]
    credits = request.POST["credits"]

    Course.objects.filter(id=cid).update(
        coursetitle=ctitle,
        ltps=ltps,
        credits=credits,
    )

    msg="Course updated successfully"

    return render(request,"courseupdation.html",{"msg":msg,"adminuname":auname})



def addfaculty(request):
    auname = request.session["auname"]
    form = AddFacultyForm()  #Non Parameterized constructor

    if request.method=="POST":
        form1=AddFacultyForm(request.POST)
        if form1.is_valid():
            form1.save() # this will save data to db
            #return HttpResponse("Faculty Add SuccessFully")
            msg="faculty added successfully"
            return render(request,"addfaculty.html",{"msg":msg,"form":form,"adminuname":auname})
        else:
            msg = "Failed to add faculty"
            return render(request, "addfaculty.html", {"msg": msg, "form": form, "adminuname": auname})


    return render(request,"addfaculty.html",{"form":form,"adminuname":auname})

def deletefaculty(request):
    faculty = Faculty.objects.all()
    count = Faculty.objects.count()
    auname = request.session["auname"]
    return render(request, "deletefaculty.html", {"facultydata": faculty, "count": count,"adminuname":auname})

def facultydeletion(request, fid):
    Faculty.objects.filter(id=fid).delete()
    # return HttpResponse("Faculty Deleted Successfully")
    return redirect("deletefaculty")




def addstudent(request):
    form = AddStudentForm()  #Non Parameterized constructor
    auname = request.session["auname"]
    if request.method=="POST":
        form1=AddStudentForm(request.POST)
        if form1.is_valid():
            form1.save() # this will save data to db
            #return HttpResponse("Faculty Add SuccessFully")
            msg="student added successfully"
            return render(request,"addstudent.html",{"msg":msg,"form":form,"adminuname":auname})
        else:
            msg="Failed to add student"
            return render(request, "addstudent.html", {"msg": msg, "form": form, "adminuname": auname})

    return render(request,"addstudent.html",{"form":form,"adminuname":auname})


def deletestudent(request):
    student = Student.objects.all()
    count = Student.objects.count()
    auname = request.session["auname"]
    return render(request, "deletestudent.html", {"studentdata": student, "count": count,"adminuname":auname})

def updatestudent(request):
    student = Student.objects.all()
    count = Student.objects.count()
    auname = request.session["auname"]
    return render(request, "updatestudent.html", {
        "studentdata": student,
        "count": count,
        "adminuname": auname
    })


def studentupdation(request,sid):
    student=get_object_or_404(Student,pk=sid)
    auname = request.session["auname"]

    if request.method=="POST":
        form=StudentForm(request.POST,instance=student)
        if form.is_valid():
            form.save()
            return HttpResponse("Student updated successfully")
        else:
            return HttpResponse("Student updated failed")
    else:
        form =StudentForm(instance=student)

    return render(request,"studentupdated.html",{"form":form,"auname":auname})

def studentdeletion(request, sid):
    Student.objects.filter(id=sid).delete()
    # return HttpResponse("Faculty Deleted Successfully")
    return redirect("deletestudent")


def facultycoursemapping(request):
    fmcourses= FacultyCourseMapping.objects.all()

    auname = request.session["auname"]
    return render(request,"facultycoursemapping.html",{"adminuname":auname,"fmcourses":fmcourses})

def adminchangepwd(request):
    auname = request.session["auname"]
    return render(request,"adminchangepwd.html",{"adminuname":auname})


def aupdatepwd(request):
    auname = request.session["auname"]
    opwd=request.POST["opwd"]
    npwd=request.POST["npwd"]
    print(auname,opwd,npwd)

    flag=Admin.objects.filter(Q(username=auname) & Q(password=opwd))
    if flag:
        print("old Password is correct")
        Admin.objects.filter(username=auname).update(password=npwd)
        msg="password is updated success"
    else:
        msg="password is incorrect"

    return render(request,"adminchangepwd.html",{"msg":msg})





