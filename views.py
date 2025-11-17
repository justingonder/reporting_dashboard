from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.utils import timezone
from datetime import timedelta

from submission.models import Article
from review.models import ReviewAssignment
from .models import ReportingDashboardSettings
from .forms import ReportingDashboardSettingsForm

@user_passes_test(lambda u: u.is_superuser)
def reporting_dashboard_config(request):
    settings, created = ReportingDashboardSettings.objects.get_or_create(pk=1)

    if request.method == 'POST':
        form = ReportingDashboardSettingsForm(request.POST, instance=settings)
        if form.is_valid():
            form.save()
            messages.success(request, 'Settings saved successfully.')
            return redirect('reporting_dashboard_config')
    else:
        form = ReportingDashboardSettingsForm(instance=settings)

    template = 'reporting_dashboard/config.html'
    context = {'form': form}
    return render(request, template, context)

@user_passes_test(lambda u: u.is_superuser)
def reporting_dashboard_index(request):
    settings, created = ReportingDashboardSettings.objects.get_or_create(pk=1)
    now = timezone.now()

    # Report 1: Unassigned Articles
    unassigned_articles = Article.objects.filter(stage='unassigned')
    unassigned_report = []
    for article in unassigned_articles:
        days_since_submission = (now - article.date_submitted).days
        color = settings.ontime_color
        if days_since_submission >= settings.very_stale_unassigned_days:
            color = settings.very_stale_color
        elif days_since_submission >= settings.stale_unassigned_days:
            color = settings.stale_color
        unassigned_report.append({
            'article': article,
            'days': days_since_submission,
            'color': color,
        })

    # Report 2: Articles with Completed Reviews Awaiting Decision
    articles_awaiting_decision = Article.objects.filter(stage='under_review')
    review_report = []
    for article in articles_awaiting_decision:
        completed_reviews = ReviewAssignment.objects.filter(article=article, is_complete=True).order_by('-date_complete')
        if completed_reviews.exists() and not ReviewAssignment.objects.filter(article=article, is_complete=False).exists():
            last_review_date = completed_reviews.first().date_complete
            days_since_last_review = (now - last_review_date).days
            color = settings.ontime_color
            if days_since_last_review >= settings.very_stale_review_days:
                color = settings.very_stale_color
            elif days_since_last_review >= settings.stale_review_days:
                color = settings.stale_color
            review_report.append({
                'article': article,
                'days': days_since_last_review,
                'color': color,
            })
            
    template = 'reporting_dashboard/dashboard.html'
    context = {
        'unassigned_report': unassigned_report,
        'review_report': review_report,
    }
    return render(request, template, context)
