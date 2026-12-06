
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import ResourceRecord, InnovationIdea, WastageReport
from django.db.models import Sum
from .forms import ResourceRecordForm, InnovationIdeaForm, WastageReportForm
from django.db.models.functions import TruncDate


@login_required
def dashboard(request):
    records = ResourceRecord.objects.all().order_by('-recorded_at')

    ideas = InnovationIdea.objects.filter(
        student=request.user
    ).order_by('-created_at')
    reports = WastageReport.objects.filter(
        student=request.user
    ).order_by('-created_at')

    total_records = records.count()
    # Location-wise resource usage
    location_usage = records.values(
        'location'
    ).annotate(
        total=Sum('quantity')
    ).order_by('location')
    # Daily resource usage trends
    daily_usage = list(records.annotate(
        date=TruncDate('recorded_at')
    ).values(
        'date', 'resource_type'
    ).annotate(
        total=Sum('quantity')
    ).order_by('date'))
    # Resource usage analytics
    electricity_usage = records.filter(
        resource_type__iexact='Electricity'
    ).aggregate(total=Sum('quantity'))['total'] or 0

    water_usage = records.filter(
        resource_type__iexact='Water'
    ).aggregate(total=Sum('quantity'))['total'] or 0

    waste_usage = records.filter(
        resource_type__iexact='Waste'
    ).aggregate(total=Sum('quantity'))['total'] or 0

    materials_usage = records.filter(
        resource_type__iexact='Materials'
    ).aggregate(total=Sum('quantity'))['total'] or 0

    electricity_count = records.filter(
        resource_type__iexact='Electricity').count()
    water_count = records.filter(resource_type__iexact='Water').count()
    waste_count = records.filter(resource_type__iexact='Waste').count()
    materials_count = records.filter(resource_type__iexact='Materials').count()

    return render(request, 'dashboard.html', {
        'records': records,
        'ideas': ideas,
        'reports': reports,
        'total_records': total_records,
        'electricity_count': electricity_count,
        'water_count': water_count,
        'waste_count': waste_count,
        'materials_count': materials_count,
        'electricity_usage': electricity_usage,
        'water_usage': water_usage,
        'waste_usage': waste_usage,
        'materials_usage': materials_usage,
        'daily_usage': daily_usage,
        'location_usage': list(location_usage),
    })


@login_required
def add_resource(request):
    if request.method == 'POST':
        form = ResourceRecordForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ResourceRecordForm()

    return render(request, 'add_resource.html', {
        'form': form
    })


@login_required
def submit_idea(request):
    if request.method == 'POST':
        form = InnovationIdeaForm(request.POST)

        if form.is_valid():
            idea = form.save(commit=False)
            idea.student = request.user
            idea.save()

            return redirect('dashboard')
    else:
        form = InnovationIdeaForm()

    return render(request, 'submit_idea.html', {
        'form': form
    })


# ADD THE NEW FUNCTION BELOW THIS LINE

@login_required
def report_wastage(request):
    if request.method == 'POST':
        form = WastageReportForm(request.POST)

        if form.is_valid():
            report = form.save(commit=False)
            report.student = request.user
            report.save()

            return redirect('dashboard')
    else:
        form = WastageReportForm()

    return render(request, 'report_wastage.html', {
        'form': form
    })
