from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from accounts.decorators import recruiter_required
from .forms import JobForm
from .models import Job


def job_list(request):
    jobs = Job.objects.all()
    q = request.GET.get('q', '')
    location = request.GET.get('location', '')
    if q:
        jobs = jobs.filter(Q(title__icontains=q) | Q(company__icontains=q))
    if location:
        jobs = jobs.filter(location__icontains=location)
    return render(request, 'jobs/job_list.html', {'jobs': jobs, 'q': q, 'location': location})


def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    return render(request, 'jobs/job_detail.html', {'job': job})


@recruiter_required
def job_create(request):
    form = JobForm(request.POST or None)
    if form.is_valid():
        job = form.save(commit=False)
        job.posted_by = request.user
        job.save()
        return redirect('job_detail', pk=job.pk)
    return render(request, 'jobs/job_form.html', {'form': form, 'title': 'Post a Job'})


@recruiter_required
def job_edit(request, pk):
    job = get_object_or_404(Job, pk=pk, posted_by=request.user)
    form = JobForm(request.POST or None, instance=job)
    if form.is_valid():
        form.save()
        return redirect('job_detail', pk=job.pk)
    return render(request, 'jobs/job_form.html', {'form': form, 'title': 'Edit Job'})


@recruiter_required
def job_delete(request, pk):
    job = get_object_or_404(Job, pk=pk, posted_by=request.user)
    if request.method == 'POST':
        job.delete()
        return redirect('job_list')
    return render(request, 'jobs/job_confirm_delete.html', {'job': job})