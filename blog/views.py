from django.shortcuts import render

# Create your views here.
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Post, Category
from .forms import SearchForm

def blog_list(request):
    posts = Post.objects.all().order_by('-published_date')
    categories = Category.objects.all()
    form = SearchForm(request.GET)

    if form.is_valid():
        query = form.cleaned_data.get('query')
        category_name = form.cleaned_data.get('category')

        if query:
            posts = posts.filter(Q(title__icontains=query) | Q(content__icontains=query))

        if category_name:
            posts = posts.filter(Q(category__name__iexact=category_name))

    paginator = Paginator(posts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'form': form,
        'categories': categories,
        'page_obj': page_obj,
        'query': request.GET.get('query', ''),
        'category_selected': request.GET.get('category', ''),
    }
    return render(request, 'blog/blog_list.html', context)