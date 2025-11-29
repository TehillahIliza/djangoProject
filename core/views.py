from django.shortcuts import render



def index(request):
    return render(request, 'core/index.html')



def about_us(request):
    return render(request, 'core/about-us.html',)



def contact_us(request):
    return render(request, 'core/contact.html')