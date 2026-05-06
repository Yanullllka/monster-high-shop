from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Doll, Collection, Like

def home(request):
    """Главная страница с новинками"""
    new_dolls = Doll.objects.filter(in_stock=True).order_by('-created_at')[:4]
    return render(request, 'home.html', {'new_dolls': new_dolls})

def catalog(request):
    """Каталог с поиском, фильтрацией и сортировкой"""
    dolls = Doll.objects.filter(in_stock=True)
    
    # ПОИСК по названию
    query = request.GET.get('q')
    if query:
        dolls = dolls.filter(name__icontains=query)
    
    # ФИЛЬТРАЦИЯ по коллекции
    collection_id = request.GET.get('collection')
    if collection_id:
        dolls = dolls.filter(collection_id=collection_id)
    
    # СОРТИРОВКА по цене
    sort = request.GET.get('sort')
    if sort == 'price_asc':
        dolls = dolls.order_by('price')
    elif sort == 'price_desc':
        dolls = dolls.order_by('-price')
    
    collections = Collection.objects.all()
    
    # Пагинация
    paginator = Paginator(dolls, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'collections': collections,
        'current_collection': collection_id,
        'current_sort': sort,
        'search_query': query,
    }
    return render(request, 'dolls/catalog.html', context)


def doll_detail(request, slug):
    doll = get_object_or_404(Doll, slug=slug)
    
    user_liked = False
    if request.user.is_authenticated:
        user_liked = Like.objects.filter(user=request.user, doll=doll).exists()
    
    likes_count = doll.likes.count()
    
    context = {
        'doll': doll,
        'user_liked': user_liked,
        'likes_count': likes_count,
    }
    return render(request, 'dolls/doll_detail.html', context)


@login_required
def toggle_like(request, slug):
    doll = get_object_or_404(Doll, slug=slug)
    like = Like.objects.filter(user=request.user, doll=doll)
    
    if like.exists():
        like.delete()
    else:
        Like.objects.create(user=request.user, doll=doll)
    
    return redirect('dolls:doll_detail', slug=slug)


def collection_detail(request, slug):
    collection = get_object_or_404(Collection, slug=slug)
    dolls = collection.dolls.filter(in_stock=True)
    
    context = {
        'collection': collection,
        'dolls': dolls,
    }
    return render(request, 'dolls/collection_detail.html', context)