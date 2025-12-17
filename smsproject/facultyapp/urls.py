from django.urls import path
from . import views # . represents current directory



urlpatterns =[

    path("checkfacultylogin", views.checkfacultylogin, name="checkfacultylogin"),
    path("facultyhome", views.facultyhome, name="facultyhome"),
    path("myfcourses", views.facultycourses, name="myfcourses"),
    path("facultyupdatepwd",views.facultyupdatepwd,name="facultyupdatepwd"),
    path("facultychangepwd",views.facultychangepwd,name="facultychangepwd")

]