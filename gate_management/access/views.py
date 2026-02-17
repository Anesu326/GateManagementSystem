from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import users, gates, visits, visitors

def record_entry(request):
    if request.method == 'POST':
        identifier = request.POST.get('identifier')
        gate_id = request.POST.get('gate')
        purpose = request.POST.get('purpose')

        person = get_object_or_404(visitors, identifier=identifier)
        gate = get_object_or_404(gates, id=gate_id)

        visits.objects.create(
            person=person,
            gate=gate,
            purpose=purpose,
            security_officer=request.user
        )

        return redirect('success')

    gates = gates.objects.filter(is_active=True)
    return render(request, 'entry.html', {'gates': gates})

def record_exit(request):
    if request.method == 'POST':
        identifier = request.POST.get('identifier')

        visit = visits.objects.filter(
            person__identifier=identifier,
            status='INSIDE'
        ).first()

        if visit:
            visit.exit_time = timezone.now()
            visit.status = 'EXITED'
            visit.save()

        return redirect('success')

    return render(request, 'exit.html')


from django.db.models import Count
from django.utils.timezone import now

def daily_log(request):
    today = now().date()

    logs = visits.objects.filter(
        entry_time__date=today
    ).select_related('person', 'gate')

    return render(request, 'daily_log.html', {'logs': logs})
