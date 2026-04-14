from django.shortcuts import render, get_object_or_404
from services.models import Service
from reviews.models import Review
from contacts.models import Contact
from pages.models import Advantage, FAQ

def home(request):
    services = Service.objects.all()[:3]
    advantages = Advantage.objects.all()[:3]
    reviews = Review.objects.all().order_by('-created_at')[:3]
    faqs = FAQ.objects.filter(is_active=True)[:4]
    contact = Contact.objects.first()

    context = {
        "services": services,
        "advantages": advantages,
        "reviews": reviews,
        "faqs": faqs,
        "contact": contact,
    }

    return render(request, "pages/home.html", context)

def services_list(request):
    services = Service.objects.filter(is_active=True)
    contact = Contact.objects.first()
    
    return render(request, 'services/services_list.html', {
        'services': services,
        'contact': contact,
        'page_title': 'Наши услуги',
    })

def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug, is_active=True)
    contact = Contact.objects.first()
    
    return render(request, 'services/services_list.html', {
        'service': service,
        'contact': contact,
        'page_title': service.name,
    })

def reviews_list(request):
    reviews = Review.objects.filter(is_published=True)
    contact = Contact.objects.first()
    
    return render(request, 'reviews/reviews_list.html', {
        'reviews': reviews,
        'contact': contact,
        'page_title': 'Отзывы клиентов',
    })

def apply(request):
    services = Service.objects.filter(is_active=True)
    contact = Contact.objects.first()
    
    return render(request, 'pages/apply.html', {
        'services': services,
        'contact': contact,
        'page_title': 'Онлайн-заявка',
    })

def contacts(request):
    contact = Contact.objects.first()
    
    return render(request, 'pages/contacts.html', {
        'contact': contact,
        'page_title': 'Контакты',
    })

def terms(request):
    contact = Contact.objects.first()
    
    return render(request, 'pages/terms.html', {
        'contact': contact,
        'page_title': 'Условия займа',
    })

def about(request):
    contact = Contact.objects.first()
    advantages = Advantage.objects.all()
    
    return render(request, 'pages/about.html', {
        'contact': contact,
        'advantages': advantages,
        'page_title': 'О компании',
    })

def faq(request):
    faqs = FAQ.objects.filter(is_active=True)
    contact = Contact.objects.first()
    
    return render(request, 'pages/faq.html', {
        'faqs': faqs,
        'contact': contact,
        'page_title': 'Вопрос-ответ',
    })