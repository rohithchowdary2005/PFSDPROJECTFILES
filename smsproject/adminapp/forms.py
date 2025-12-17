from django import forms
from .models import Faculty,Student

#Add faculty form will be created based on faculty model
class AddFacultyForm(forms.ModelForm):
    class Meta:
        model = Faculty
        fields= "__all__"  #all field in model autofield wi not taken
        exclude ={"password"}  #this will exclude the fileds
        labels ={"facultyid":"Enter faculty id","gender":"Select Gender","fullname":"Enter FullName"}


class AddStudentForm(forms.ModelForm):
    class Meta:
        model= Student
        fields="__all__"
        exclude = {"password"}


class StudentForm(forms.ModelForm):
    class Meta:
        model= Student
        fields="__all__"
        exclude={"studentid"}
