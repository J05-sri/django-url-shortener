from django.shortcuts import render, redirect, get_object_or_404
from .models import ShortURL

def home_launcher(request):
    context = {}
    
    # Process user form submissions
    if request.method == 'POST':
        long_url = request.POST.get('long_url')
        
        # Validation checks to prevent submitting blank values
        if long_url:
            # Check if this URL already exists to save database scale space
            url_instance, created = ShortURL.objects.get_or_create(original_url=long_url)
            
            # Construct the clean, absolute clickable URL dynamically
            host_domain = request.build_absolute_uri('/')
            full_short_url = f"{host_domain}{url_instance.short_code}"
            
            context = {
                'short_url': full_short_url,
                'original_url': long_url,
                'clicks': url_instance.clicks_count
            }
            
    # Compile history list to display directly on the dashboard page
    context['recent_links'] = ShortURL.objects.all().order_by('-created_at')[:5]
    return render(request, 'shortener/index.html', context)


def redirect_launcher(request, code):
    # Retrieve matching code, or throw a clean HTTP 404 page error if someone types a fake path
    link_record = get_object_or_404(ShortURL, short_code=code)
    
    # Increment metrics logic
    link_record.clicks_count += 1
    link_record.save()
    
    # Trigger native HTTP 302 redirect protocol
    return redirect(link_record.original_url)