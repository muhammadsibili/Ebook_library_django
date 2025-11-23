from django import forms
from django.contrib.auth.models import User
from bookapp.models import AddStory,AddNovel


class RegisterForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['first_name','username','email','password']
    

class LoginForm(forms.ModelForm):
    class Meta:
        model=User
        fields=["username","password"]


class AdminStory(forms.ModelForm):
    class Meta:
        model=AddStory
        fields=["story_title","author_name","story_category","uplode_image","story_content",] 
        widgets = {
            "story_title":forms.TextInput(attrs={"class":"form-control"}),
            "author_name":forms.TextInput(attrs={"class":"form-control"}),
            "story_category":forms.Select(attrs={"class":"form-select"}),
            "uplode_image":forms.ClearableFileInput(attrs={"class":"form-control"}),
            "story_content":forms.Textarea(attrs={"class":"form-control","rows":5}),
        }
        


class AdminNovel(forms.ModelForm):
    class Meta:
        model=AddNovel
        fields=["novel_title","author_name","novel_category","uplode_image","novel_content",] 
        widgets = {
            "novel_title":forms.TextInput(attrs={"class":"form-control"}),
            "author_name":forms.TextInput(attrs={"class":"form-control"}),
            "novel_category":forms.Select(attrs={"class":"form-select"}),
            "uplode_image":forms.ClearableFileInput(attrs={"class":"form-control"}),
            "novel_content":forms.Textarea(attrs={"class":"form-control","rows":5}),
        }
        
    

   