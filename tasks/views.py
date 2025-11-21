from django.shortcuts import render
from tasks.models import Task
from tasks.forms import TaskForm, TaskSearchForm
from django.db.models import Q
from django.shortcuts import redirect


def home_view(request):
    if request.method == "GET":
        return render(request, "base.html")

def tasks_list_view(request):
    tasks = Task.objects.all()
    form = TaskSearchForm()

    if request.method == "GET":
        query_params = request.GET
        search = query_params.get("search")
        category_id = query_params.get("category_id")
        if search:
            tasks = tasks.filter(title__icontains=search)
        if category_id:
            tasks = tasks.filter(category_id=category_id)
        return render(request, "tasks/tasks_list.html", context={"form": form, "tasks": tasks})
    

def task_detail_view(request, pk):
    task = Task.objects.get(id=pk)
    return render(request, "tasks/task_detail.html", context={"task": task})

def task_create_view(request):
    if request.method == "GET":
        form = TaskForm()
        return render(request, "tasks/task_create.html", context={"form": form})

    if request.method == "POST":
        form = TaskForm(request.POST)
        if not form.is_valid():
            return render(request, "tasks/task_create.html", context={"form": form})

        form.save()
        return redirect("/tasks/")
