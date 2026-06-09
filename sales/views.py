from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum, F
from .models import Customer, Seller, Product, Sale
from .forms import CustomerForm, SellerForm, ProductForm, SaleForm


def index_view(request):
    return render(request, 'sales_templates/index.html', {
        'customers': Customer.objects.all(),
        'sellers': Seller.objects.all(),
        'products': Product.objects.all(),
        'sales': Sale.objects.all(),
    })


def edit_view(request, model_class, form_class, pk, template_name):
    item = get_object_or_404(model_class, pk=pk)
    if request.method == 'POST':
        form = form_class(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = form_class(instance=item)
    return render(request, template_name, {'form': form, 'item': item})


def delete_view(request, model_class, pk):
    item = get_object_or_404(model_class, pk=pk)
    item.delete()
    return redirect('/')


def reports_view(request):
    context = {}


    seller_id = request.GET.get('seller_id')
    if seller_id:
        context['customers_by_seller'] = Customer.objects.filter(sales__seller_id=seller_id).distinct()
        context['selected_seller'] = Seller.objects.get(id=seller_id)

    sale_date = request.GET.get('sale_date')
    if sale_date:
        day_sales = Sale.objects.filter(sale_date=sale_date)
        context['sales_by_date'] = day_sales
        total_sum = day_sales.annotate(total=F('quantity') * F('product__price')).aggregate(Sum('total'))[
                        'total__sum'] or 0
        context['total_sum_date'] = total_sum
        context['selected_date'] = sale_date

    product_id = request.GET.get('product_id')
    if product_id:
        context['sellers_by_product'] = Seller.objects.filter(sales__product_id=product_id).distinct()
        context['customers_by_product'] = Customer.objects.filter(sales__product_id=product_id).distinct()
        context['selected_product'] = Product.objects.get(id=product_id)

    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')

    time_filter = {}
    if start_date and end_date:
        time_filter = {'sales__sale_date__range': [start_date, end_date]}
        context['start_date'] = start_date
        context['end_date'] = end_date

    context['top_product'] = Product.objects.filter(**time_filter).annotate(
        total_qty=Sum('sales__quantity')
    ).order_by('-total_qty').first()

    context['top_seller'] = Seller.objects.filter(**time_filter).annotate(
        total_revenue=Sum(F('sales__quantity') * F('sales__product__price'))
    ).order_by('-total_revenue').first()

    context['top_customer'] = Customer.objects.filter(**time_filter).annotate(
        total_spent=Sum(F('sales__quantity') * F('sales__product__price'))
    ).order_by('-total_spent').first()

    context['all_sellers'] = Seller.objects.all()
    context['all_products'] = Product.objects.all()

    return render(request, 'sales_templates/reports.html', context)


def seed_view(request):
    c1 = Customer.objects.create(first_name="Олександр", last_name="Коваленко", email="alex@test.com")
    c2 = Customer.objects.create(first_name="Марія", last_name="Петренко", email="maria@test.com")
    s1 = Seller.objects.create(first_name="Іван", last_name="Бойко", commission=4.50)
    s2 = Seller.objects.create(first_name="Анна", last_name="Ткаченко", commission=6.00)
    p1 = Product.objects.create(name="Навушники", price=2100.00)
    p2 = Product.objects.create(name="Клавіатура", price=1600.00)
    Sale.objects.create(customer=c1, seller=s1, product=p1, quantity=2, sale_date="2026-06-01")
    Sale.objects.create(customer=c2, seller=s1, product=p2, quantity=1, sale_date="2026-06-01")
    Sale.objects.create(customer=c1, seller=s2, product=p2, quantity=3, sale_date="2026-06-07")
    return redirect('/')