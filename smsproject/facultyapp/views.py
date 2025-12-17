from django.db.models import Q
from django.shortcuts import render

from adminapp.models import Faculty,FacultyCourseMapping,Course


# Create your views here.


def facultyhome(request):
    fid=request.session["fid"]
    return render(request,"facultyhome.html",{"fid":fid})


def checkfacultylogin(request):
    fid = request.POST["fid"]
    pwd = request.POST["pwd"]

    flag=Faculty.objects.filter(Q(facultyid=fid) & Q(password=pwd))
    print(flag)

    if flag:
        print("Login Success")
        request.session["fid"]=fid #creating session varaible(auname)
        return render(request,"facultyhome.html",{"fid":fid})
    else:
        #return HttpResponse("Login Failed")
        msg="Login Failed"
        return render(request,"facultylogin.html",{"msg":msg})

def facultycourses(request):
    fid = request.session["fid"]
    #   coursesdata=Course.objects.all()


    mappingcourses=FacultyCourseMapping.objects.all()
    fmcourse=[]
    for course in mappingcourses:
       # print(course.faculty.facultyid)
       if(course.faculty.facultyid==int(fid)):
           fmcourse.append(course)

    print(fmcourse)
    count=len(fmcourse)


    return render(request,"facultycourses.html",{"fid":fid,"fmcourses":fmcourse,"count":count  })

def facultychangepwd(request):
    fid=request.session["fid"]
    return render(request,"facultychangepwd.html",{"fid":fid})

def facultyupdatepwd(request):
    fid = request.session["fid"]
    opwd=request.POST["opwd"]
    npwd=request.POST["npwd"]
    print(fid,opwd,npwd)

    flag=Faculty.objects.filter(Q(facultyid=fid) & Q(password=opwd))
    if flag:
        print("old Password is correct")
        Faculty.objects.filter(facultyid=fid).update(password=npwd)
        msg="password is updated success"
    else:
        msg="password is incorrect"

    return render(request,"facultychangepwd.html",{"msg":msg})

