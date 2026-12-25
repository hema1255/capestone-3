from django.shortcuts import render,redirect
from app.models import Task
# Create your views here.
def home(request):
    tasks=Task.objects.filter(is_completed=False)
    completed_task=Task.objects.filter(is_completed=True,)
    return render(request,'app/home.html',{'tasks':tasks,'completed_task':completed_task})
def addTask(request):
    if request.method=="POST":
        task=request.POST.get("task")
        task1=Task(tasks=task)
        task1.save()
        return redirect("/")
    return render(request, 'app/home.html')
def completed(request,id):
    task=Task.objects.get(id=id)
    task.is_completed=True
    task.save()
    return redirect("/")
def incompleted(request,id):
    task=Task.objects.get(id=id)
    task.is_completed=False
    task.save()
    return redirect("/")
def updateData(request, id):
    d = Task.objects.get(id=id)

    if request.method == "POST":
        task = request.POST.get("task")
        d.tasks = task
        d.save()
        return redirect("/")

    return render(request, 'app/edit.html', {'d': d})
def deleteData(request,id):
    task=Task.objects.get(id=id)
    task.delete()
    return redirect("/")
