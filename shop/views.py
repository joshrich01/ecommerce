from django.shortcuts import render
from django.core.paginator import Paginator
from products.models import Product

def index(request):
    product_list = Product.objects.all().order_by('-id')
    paginator = Paginator(product_list, 10)  # 10 per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'index.html', {'page_obj': page_obj})
