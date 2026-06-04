from django.shortcuts import render, redirect, get_object_or_404
from .models import Phone



def phone_list(request):
    phones = Phone.objects.all().order_by('-id')
    return render(request, 'phone_list.html', {'phones': phones})


def phone_detail(request, pk):
    phone = get_object_or_404(Phone, pk=pk)
    return render(request, 'phone_detail.html', {'phone': phone})



def phone_create(request):
    if request.method == 'POST':
        Phone.objects.create(
            name=request.POST.get('name'),
            brand=request.POST.get('brand'),
            price=request.POST.get('price'),
            description=request.POST.get('description')
        )
        return redirect('phone-list')

    return render(request, 'phone_create.html')


def phone_update(request, pk):
    phone = get_object_or_404(Phone, pk=pk)

    if request.method == 'POST':
        phone.name = request.POST.get('name')
        phone.brand = request.POST.get('brand')
        phone.price = request.POST.get('price')
        phone.description = request.POST.get('description')
        phone.save()
        return redirect('phone-detail', pk=pk)

    return render(request, 'phone_update.html', {'phone': phone})


def phone_delete(request, pk):
    phone = get_object_or_404(Phone, pk=pk)

    if request.method == 'POST':
        phone.delete()
        return redirect('phone-list')

    return render(request, 'phone_delete.html', {'phone': phone})

# Create your views here.
