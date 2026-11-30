from django.contrib import messages
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from accounts.decorators import recruiter_required, seeker_required
from .forms import JobForm, ApplicationForm
from .models import Job, Application
from django.db.models import Count
from django.core.paginator import Paginator


def job_list(request):
    jobs = Job.objects.all()
    q = request.GET.get('q', '')
    location = request.GET.get('location', '')
    if q:
        jobs = jobs.filter(Q(title__icontains=q) | Q(company__icontains=q))
    if location:
        jobs = jobs.filter(location__icontains=location)
    paginator = Paginator(jobs, 5)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'jobs/job_list.html', {'page_obj': page_obj, 'q': q, 'location': location})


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

@seeker_required
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.warning(request, 'You have already applied for this job.')
        return redirect('job_detail', pk=job.pk)
    form = ApplicationForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        application = form.save(commit=False)
        application.job = job
        application.applicant = request.user
        application.save()
        messages.success(request, 'Your application has been submitted successfully!')
        return redirect('my_applications')
    return render(request, 'jobs/apply.html', {'form': form, 'job': job})


@seeker_required
def my_applications(request):
    applications = Application.objects.filter(applicant=request.user).select_related('job')
    return render(request, 'jobs/my_applications.html', {'applications': applications})


@recruiter_required
def job_applicants(request, pk):
    job = get_object_or_404(Job, pk=pk, posted_by=request.user)
    applications = job.applications.select_related('applicant')
    return render(request, 'jobs/job_applicants.html', {'job': job, 'applications': applications})


@recruiter_required
def update_status(request, pk):
    application = get_object_or_404(Application, pk=pk, job__posted_by=request.user)
    if request.method == 'POST':
        status = request.POST.get('status')
        if status in dict(Application.STATUS_CHOICES):
            application.status = status
            application.save()
            messages.success(request, 'Application status updated.')
    return redirect('job_applicants', pk=application.job.pk)


@recruiter_required
def recruiter_dashboard(request):
    jobs = Job.objects.filter(posted_by=request.user).annotate(applicant_count=Count('applications'))
    return render(request, 'jobs/recruiter_dashboard.html', {'jobs': jobs})