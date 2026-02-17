from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Person, Gate, VisitLog
from .forms import EntryForm
from .decorators import role_required

@login_required
@role_required(['ADMIN', 'SECURITY'])
def record_entry(request):
    profile = request.user.userprofile  # Make sure UserProfile exists

    if request.method == 'POST':
        form = EntryForm(request.POST)
        if form.is_valid():
            visit = form.save(commit=False)
            visit.security_officer = request.user

            # If SECURITY role, restrict to their gate
            if profile.role == 'SECURITY' and profile.gate:
                visit.gate = profile.gate
            elif not visit.gate:
                # If admin, ensure gate is selected
                form.add_error('gate', 'Please select a gate.')
                return render(request, 'entry.html', {'form': form})

            visit.save()
            return redirect('daily_log')  # Redirect to daily log after entry
    else:
        form = EntryForm()

    return render(request, 'entry.html', {'form': form})

@login_required
@role_required(['ADMIN', 'SECURITY'])
def record_exit(request):
    profile = request.user.userprofile

    if request.method == 'POST':
        identifier = request.POST.get('identifier')
        visit = VisitLog.objects.filter(
            person__identifier=identifier,
            status='INSIDE'
        ).first()

        if visit:
            # SECURITY can only update their gate
            if profile.role == 'SECURITY' and visit.gate != profile.gate:
                return HttpResponseForbidden("Unauthorized")
            visit.exit_time = timezone.now()
            visit.status = 'EXITED'
            visit.save()
        return redirect('daily_log')
    return render(request, 'exit.html')

@login_required
def daily_log(request):
    profile = request.user.userprofile
    logs = VisitLog.objects.select_related('person', 'gate')

    if profile.role == 'SECURITY':
        logs = logs.filter(gate=profile.gate)

    return render(request, 'daily_log.html', {'logs': logs})

@login_required
def dashboard(request):
    return render(request, 'base.html')
