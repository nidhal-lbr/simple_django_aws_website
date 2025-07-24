from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Quote

def home(request):
    """Display all quotes and handle quote submission"""
    if request.method == 'POST':
        quote_text = request.POST.get('quote_text', '').strip()
        if quote_text:
            Quote.objects.create(text=quote_text)
            messages.success(request, 'Quote submitted successfully!')
            return redirect('home')
        else:
            messages.error(request, 'Please enter a quote.')
    
    quotes = Quote.objects.all()
    return render(request, 'quotes/home.html', {'quotes': quotes})

