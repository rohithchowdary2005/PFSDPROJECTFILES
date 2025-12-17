from django import forms
from .models import CourseContent

class AddCourseContentForm(forms.ModelForm):
    class Meta:
        model = CourseContent
        fiels="__all__"
