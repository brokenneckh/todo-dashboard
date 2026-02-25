from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.db.models import Count, Q
from datetime import timedelta, datetime
from .models import Task, Category
import json

def dashboard(request):
    # Get all tasks
    tasks = Task.objects.all()
    
    # Statistics
    total_tasks = tasks.count()
    completed_tasks = tasks.filter(status='completed').count()
    pending_tasks = tasks.filter(status='pending').count()
    in_progress_tasks = tasks.filter(status='in_progress').count()
    
    # Completion rate
    completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
    
    # Priority breakdown
    priority_stats = {
        'urgent': tasks.filter(priority='urgent').count(),
        'high': tasks.filter(priority='high').count(),
        'medium': tasks.filter(priority='medium').count(),
        'low': tasks.filter(priority='low').count(),
    }
    
    # Status breakdown
    status_stats = {
        'pending': pending_tasks,
        'in_progress': in_progress_tasks,
        'completed': completed_tasks,
        'cancelled': tasks.filter(status='cancelled').count(),
    }
    
    # Overdue tasks
    overdue_tasks = tasks.filter(
        due_date__lt=timezone.now(),
        status__in=['pending', 'in_progress']
    ).count()
    
    # Recent tasks
    recent_tasks = tasks[:5]
    
    # Category breakdown
    category_stats = list(Category.objects.annotate(
        task_count=Count('task')
    ).values('name', 'task_count', 'color'))
    
    # Tasks created over last 7 days (for trend chart)
    today = timezone.now().date()
    week_data = []
    week_labels = []
    for i in range(6, -1, -1):
        date = today - timedelta(days=i)
        count = tasks.filter(created_at__date=date).count()
        week_data.append(count)
        week_labels.append(date.strftime('%m/%d'))
    
    # Daily completion data
    completed_by_day = []
    for i in range(6, -1, -1):
        date = today - timedelta(days=i)
        count = tasks.filter(completed_at__date=date).count()
        completed_by_day.append(count)
    
    # Calculate weekly totals
    week_total = sum(week_data)
    completed_week_total = sum(completed_by_day)
    
    context = {
        'week_total': week_total,
        'completed_week_total': completed_week_total,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'in_progress_tasks': in_progress_tasks,
        'completion_rate': round(completion_rate, 1),
        'priority_stats': priority_stats,
        'status_stats': status_stats,
        'overdue_tasks': overdue_tasks,
        'recent_tasks': recent_tasks,
        'category_stats': json.dumps(category_stats),
        'categories': Category.objects.all(),
        'week_labels': json.dumps(week_labels),
        'week_data': json.dumps(week_data),
        'completed_by_day': json.dumps(completed_by_day),
    }
    
    return render(request, 'dashboard.html', context)

def task_list(request):
    status_filter = request.GET.get('status', '')
    priority_filter = request.GET.get('priority', '')
    category_filter = request.GET.get('category', '')
    
    tasks = Task.objects.all()
    
    if status_filter:
        tasks = tasks.filter(status=status_filter)
    if priority_filter:
        tasks = tasks.filter(priority=priority_filter)
    if category_filter:
        tasks = tasks.filter(category_id=category_filter)
    
    categories = Category.objects.all()
    
    # Calculate weekly totals
    week_total = sum(week_data)
    completed_week_total = sum(completed_by_day)
    
    context = {
        'week_total': week_total,
        'completed_week_total': completed_week_total,
        'tasks': tasks,
        'categories': categories,
        'status_filter': status_filter,
        'priority_filter': priority_filter,
        'category_filter': category_filter,
    }
    
    return render(request, 'task_list.html', context)

def task_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        category_id = request.POST.get('category')
        priority = request.POST.get('priority', 'medium')
        status = request.POST.get('status', 'pending')
        due_date = request.POST.get('due_date')
        
        task = Task.objects.create(
            title=title,
            description=description,
            category_id=category_id if category_id else None,
            priority=priority,
            status=status,
            due_date=due_date if due_date else None,
        )
        
        return redirect('task_list')
    
    categories = Category.objects.all()
    return render(request, 'task_form.html', {'categories': categories})

def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description', '')
        category_id = request.POST.get('category')
        task.category_id = category_id if category_id else None
        task.priority = request.POST.get('priority', 'medium')
        task.status = request.POST.get('status', 'pending')
        due_date = request.POST.get('due_date')
        task.due_date = due_date if due_date else None
        task.save()
        
        return redirect('task_list')
    
    categories = Category.objects.all()
    return render(request, 'task_form.html', {'task': task, 'categories': categories})

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'task_confirm_delete.html', {'task': task})

