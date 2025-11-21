from django import forms
from tasks.models import Category, Task

class TaskSearchForm(forms.Form):
    search = forms.CharField(label="Search", required=False)
    category_id = forms.ModelChoiceField(queryset=Category.objects.all(), required=False, label="Category")


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ("title", "description", "category")
