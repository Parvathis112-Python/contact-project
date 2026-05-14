from django.shortcuts import render
from app.forms import*
from django.http import HttpResponse

# Create your views here
def contact(request):
    ECDFO=ContacForm()
    d={'ECDFO':ECDFO}
    if request.method=='POST':
        CDFDO=ContacForm(request.POST)
        if CDFDO.is_valid():
            return HttpResponse(str(CDFDO.cleaned_data))
        else:
            return HttpResponse('invalid data')
    
    return render(request,'contact.html',d)