from enum import UNIQUE

from django.db import models
from django.db.models import Model


# Create your models here.
class Admin(models.Model):
    id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=100,blank=False,unique=True)
    password=models.CharField(max_length=100, blank=False)

    class Meta:
        db_table ="admin_table"

    def __str__(self):
        return self.username

class Course(models.Model):
    id = models.AutoField(primary_key=True)

    department_choices = (("CSE(R)", "CSE(Regular)"), ("CSE(H)", "CSE(Honors)"), ("CSIT", "CS&IT"))  # tuple
    department = models.CharField(max_length=100, blank=False, choices=department_choices)

    program_choices = (("B.Tech", "B.Tech"), ("M.Tech", "M.Tech"))
    program = models.CharField(max_length=50, blank=False, choices=program_choices)  # B tech

    academic_choices = (("2023-24", "2023-24"), ("2022-23", "2022-23"))  # tuple
    academicyear = models.CharField(max_length=20, blank=False, choices=academic_choices)  # 2023-23

    sem_choices = (("ODD", "ODD"), ("EVEN", "EVEN"))  # tuple
    semester = models.CharField(max_length=10, blank=False, choices=sem_choices)

    year = models.IntegerField(blank=False)

    coursecode = models.CharField(max_length=20, blank=False)  # 21TS3601
    coursetitle = models.CharField(max_length=100, blank=False)  # SDP
    ltps=models.CharField(max_length=10,blank=False) #2-0-1-2
    credits=models.FloatField(blank=False)

    class Meta:
        db_table  ="course_table"

    def __str__(self):
        return self.coursecode


class Student(models.Model):
    id=models.AutoField(primary_key=True)
    studentid=models.BigIntegerField(blank=False,unique=True)
    fullname=models.CharField(max_length=100,blank=False)

    gender_choices= (("Male","Male"),("Female","Female"),("Others","Others"))
    gender=models.CharField(max_length=20,blank=False,choices=gender_choices)

    department_choices = (("CSE(R)", "CSE(Regular)"), ("CSE(H)", "CSE(Honors)"), ("CSIT", "CS&IT"))  # tuple
    department = models.CharField(max_length=100, blank=False, choices=department_choices)

    program_choices = (("B.Tech", "B.Tech"), ("M.Tech", "M.Tech"))
    program=models.CharField(max_length=50,blank=False,choices=program_choices) #B tech

    sem_choices = (("ODD", "ODD"), ("EVEN", "EVEN"))  # tuple
    semester = models.CharField(max_length=10, blank=False, choices=sem_choices)

    year = models.IntegerField(blank=False)
    password=models.CharField(max_length=100,blank=False,default="klu123")
    email=models.CharField(max_length=100,blank=False,unique=True)
    contact=models.CharField(max_length=15,blank=False,unique=True)

    class Meta:
        db_table="student_table"

    def __str__(self):
        return  str(self.studentid)

class Faculty(models.Model):
    id = models.AutoField(primary_key=True)

    facultyid = models.BigIntegerField(blank=False, unique=True)  # 4654
    fullname = models.CharField(max_length=100, blank=False)  # Jonnalagadda Surya Kiran

    gender_choices = (("Male", "Male"), ("Female", "Female"), ("Others", "Others"))
    gender = models.CharField(max_length=20, blank=False, choices=gender_choices)

    department_choices = (("CSE(R)", "CSE(Regular)"), ("CSE(H)", "CSE(Honors)"), ("CSIT", "CS&IT"))  # tuple
    department = models.CharField(max_length=100, blank=False, choices=department_choices)

    qualification_choices = (("Ph.D", "Ph.D"), ("M.Tech", "M.Tech"))
    qualification = models.CharField(max_length=50, blank=False,choices=qualification_choices)  # B.Tech. or M.Tech or Ph.D.

    designation_choices = ( ("Proff", "Professor)"), ("Assoc. Proffessor", "Associate Professor)"), ("Asst. Proffesor", "Assisatant Proffesor"))
    designation = models.CharField(max_length=50, blank=False,choices=designation_choices)  # Prof or Asst Prof or Assoc Prof

    password = models.CharField(max_length=100, blank=False, default="klu123")
    email = models.CharField(max_length=100, blank=False, unique=True)
    contact = models.CharField(max_length=20, blank=False, unique=True)

    class Meta:
        db_table = "faculty_table"

    def __str__(self):
        return  str(self.facultyid)


class FacultyCourseMapping(models.Model):
    mappingid = models.AutoField(primary_key=True)
    course =models.ForeignKey(Course,on_delete=models.CASCADE)
    faculty=models.ForeignKey(Faculty,on_delete=models.CASCADE)

    component_choices=(("L","Lecture"),("T","Tutorial"),("P","Practical"),("S","Skill"))
    component=models.CharField(max_length=10,blank=False,choices=component_choices)

    type=models.BooleanField(blank=False,verbose_name="Faculty Type") #True means Main Fac False means Assistance

    section=models.IntegerField(blank=False)



    class Meta:
        db_table="facultycoursemapping_table"

    def __str__(self):
        return f"{self.course.coursetitle}-{self.faculty.fullname}"




