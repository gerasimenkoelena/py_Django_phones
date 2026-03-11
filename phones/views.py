from django.shortcuts import render, redirect, get_object_or_404
from phones.models import Phone
from django.core.paginator import Paginator


def index(request):
    return redirect('catalog')


def show_catalog(request):
    template = 'catalog.html'
    
    # Получаем параметр сортировки из GET-запроса
    sort_by = request.GET.get('sort', 'name')
    
    # Получаем все телефоны из БД
    phones = Phone.objects.all()
    
    # Применяем сортировку 
    if sort_by == 'name':
        phones = phones.order_by('name')  # по названию (А-Я)
    elif sort_by == 'min_price':
        phones = phones.order_by('price')  # сначала дешёвые
    elif sort_by == 'max_price':
        phones = phones.order_by('-price')  # сначала дорогие
    else:
        # По умолчанию сортируем по имени
        phones = phones.order_by('name')
    
    context = {
        'phones': phones,
        'current_sort': sort_by,  # для подсветки активной сортировки в шаблоне
    }

    return render(request, template, context)


def show_product(request, slug):
    template = 'product.html'

    # Получаем телефон по slug или возвращаем 404
    phone = get_object_or_404(Phone, slug=slug)
    
    context = {
        'phone': phone,
    }
    
    return render(request, template, context)
