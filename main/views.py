from django.shortcuts import render
from .models import Contact

def home(request):
    return render(request, 'main/index.html')

def about(request):
    return render(request, 'main/about.html')

def services(request):
    return render(request, 'main/services.html')

def portfolio(request):
    return render(request, 'main/portfolio.html')

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Save to the database
        Contact.objects.create(name=name, email=email, message=message)

        # Send success message
        return render(request, 'main/contact.html', {'success': True})
    
    # Show the page normally
    return render(request, 'main/contact.html')
