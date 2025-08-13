from django.shortcuts import get_object_or_404, redirect, render
from crud_app.models import CRUD

# Create your views here.

def home(request):
    crud = CRUD.objects.all()
    context = {
        'crud' : crud
    }
    return render(request,'home.html',context)

def add(request):
    if request.method=='POST':
        name = request.POST['name']
        age = request.POST['age']
        phone = request.POST['phone']
        location = request.POST['location']

        CRUD.objects.create(Name=name,Age=age,Phone=phone,Location=location)

        return redirect('home')
    
def edit(request,pk):
    crud = get_object_or_404(CRUD,pk=pk)
    if request.method == "POST":
        name = request.POST['name']
        age = request.POST['age']
        phone = request.POST['phone']
        location = request.POST['location']

        crud.Name = name
        crud.Age = age
        crud.Phone = phone
        crud.Location = location
        crud.save()
        return redirect('home')

    else:
        context = {
            'crud' : crud
        }
        return render(request,'edit.html',context)


def delete(request,pk):
    crud = get_object_or_404(CRUD,pk=pk)
    crud.delete()
    # crud.save()
    return redirect('home')