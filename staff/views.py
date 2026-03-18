from django.shortcuts import render, redirect, get_object_or_404
from .models import Staff
from .forms import StaffForm
from django.db.models import Avg, Count


# List all staff
def staff_list(request):
    staff_members = Staff.objects.all()
    return render(request, 'staff/staff_list.html', {'staff_members': staff_members})

# Add new staff
def staff_create(request):
    form = StaffForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('staff_list')
    return render(request, 'staff/staff_form.html', {'form': form})

# Edit staff
def staff_update(request, pk):
    staff_member = get_object_or_404(Staff, pk=pk)
    form = StaffForm(request.POST or None, instance=staff_member)
    if form.is_valid():
        form.save()
        return redirect('staff_list')
    return render(request, 'staff/staff_form.html', {'form': form})

# Delete staff
def staff_delete(request, pk):
    staff_member = get_object_or_404(Staff, pk=pk)
    if request.method == 'POST':
        staff_member.delete()
        return redirect('staff_list')
    return render(request, 'staff/staff_confirm_delete.html', {'staff_member': staff_member})

def staff_dashboard(request):
    total_staff = Staff.objects.count()
    average_salary = Staff.objects.aggregate(Avg('salary'))['salary__avg'] or 0
    staff_by_position = Staff.objects.values('position').annotate(count=Count('id'))
    staff_by_position_dict = {item['position']: item['count'] for item in staff_by_position}
    recent_staff = Staff.objects.order_by('-date_joined')[:5]

    context = {
        'total_staff': total_staff,
        'average_salary': average_salary,
        'staff_by_position': staff_by_position_dict,
        'recent_staff': recent_staff,
    }
    return render(request, 'staff/staff_dashboard.html', context)