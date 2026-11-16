from django.http import HttpResponse , Http404
from django.urls import path
from django.shortcuts import render
from .models import Product , ProductCategory , Order , OrderItem
from django.db.models import Avg
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.views.generic import TemplateView , DeleteView  ,UpdateView  ,CreateView
from django.urls import reverse_lazy
def ListView(request):
    categories = ProductCategory.objects.all()
    return render(request, 'shared/index_page.html', {'categories': categories})

def DetailView(request , slug):
    
    List = Product.objects.get(slug = slug)  
    return render(request, 'shared/detail.html', {'product': List})


def headerComponent(request, *args, **kwargs):
    return render(request, 'shared/header.html', kwargs)

def footerComponent(request, *args, **kwargs):
    return render(request, 'shared/footer.html', kwargs)

# بخش خرید و سبد خرید 
class AddToCartView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        product = get_object_or_404(Product, pk=kwargs['pk'])

        if product.stock <= 0:
            return HttpResponse("موجودی کافی نیست", status=400)

        order, created = Order.objects.get_or_create(user=request.user, is_paid=False)

        # آیتم را پیدا یا اضافه کن
        item, item_created = OrderItem.objects.get_or_create(order=order, product=product)
        if not item_created:
            if product.stock < item.quantity + 1:
                return HttpResponse("موجودی کافی نیست", status=400)
            item.quantity += 1
        item.save()

        product.stock -= 1
        product.save()

        return redirect("cart")

    
class CartView(LoginRequiredMixin, TemplateView):
    template_name = "cart.html"

    def get_context_data(self, *args, **kwargs):
        context = super().get_context_data(**kwargs)
        order = Order.objects.filter(user=self.request.user, is_paid=False).first()
        context["order"] = order
        return context
    
    #نهایی کردن پرداخت
class FinalizePaymentView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        order = Order.objects.filter(user=request.user, is_paid=False).first()
        if order:
            order.is_paid = True
            order.save()
        return redirect("cart")

 

    

class ProductUpdateView(UpdateView):
    model = Product
    fields = ('title',
    'img',
    'category',
    'price',
    'stock',
    'short_description',
    'description',
    'is_active',
    'is_delete')
    template_name = "shared/product_update.html"  
