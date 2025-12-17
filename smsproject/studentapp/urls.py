from tkinter.font import names

from django.urls import path
from . import views # . represents current directory



urlpatterns =[

    path("checkstudentlogin", views.checkstudentlogin, name="checkstudentlogin"),
    path("studenthome", views.studenthome, name="studenthome"),
    path("studentupdatepwd",views.studentupdatepwd,name="studentupdatepwd"),
    path("studentchangepwd",views.studentchangepwd,name="studentchangepwd"),
    path("studentcourses",views.studentcourses,name="studentcourses"),
    path("displayscourses",views.displaystudentcourses,name="displaystudentcourses"),
    path("studentcoursecontent",views.studentcoursecontent,name="scoursecontent")

]