from django.shortcuts import render, redirect, get_object_or_404
from django.views import View  
from .models import Task
from .forms import TaskForm


class TaskListView(View):
    def get(self, request, *args, **kwargs):
        tasks = Task.objects.all().order_by('-created_at')
        return render(request, 'tasks/task_list.html', {'tasks': tasks})


class TaskCreateView(View):
    def get(self, request, *args, **kwargs):
        form = TaskForm()
        return render(request, 'tasks/task_form.html', {'form': form, 'action': 'Create'})

    def post(self, request, *args, **kwargs):
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
        return render(request, 'tasks/task_form.html', {'form': form, 'action': 'Create'})


class TaskUpdateView(View):
    def get(self, request, pk, *args, **kwargs):
        form = TaskForm(instance=task)
        return render(request, 'tasks/task_form.html', {'form': form, 'action': 'Update'})

    def post(self, request, pk, *args, **kwargs):
        task = get_object_or_404(Task, pk=pk)
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
        return render(request, 'tasks/task_form.html', {'form': form, 'action': 'Update'})


class TaskDeleteView(View):
    def post(self, request, pk, *args, **kwargs):
        task = get_object_or_404(Task, pk=pk)
        task.delete()
        return redirect('task_list')
    
    def get(self, request, pk, *args, **kwargs):
        task = get_object_or_404(Task, pk=pk)
        return render(request, 'tasks/task_confirm_delete.html', {'task': task})



   




