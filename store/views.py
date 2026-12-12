from urllib.parse import quote
from django.conf import settings
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404,redirect,render
from .forms import CheckoutForm
from .models import Category,Order,OrderItem,Product
def _products(request):
    qs=Product.objects.select_related('category').filter(available=True); q=request.GET.get('q','').strip(); cat=request.GET.get('category'); purity=request.GET.get('purity'); color=request.GET.get('color'); sort=request.GET.get('sort','')
    if q: qs=qs.filter(Q(name__icontains=q)|Q(code__icontains=q)|Q(category__name__icontains=q))
    if cat: qs=qs.filter(category__slug=cat)
    if purity: qs=qs.filter(purity=purity)
    if color: qs=qs.filter(gold_color=color)
    if request.GET.get('discount'): qs=qs.filter(discount_price__isnull=False)
    if sort=='cheap': qs=qs.order_by('price')
    if sort=='expensive': qs=qs.order_by('-price')
    return qs
def home(request): return render(request,'home.html',{'featured':Product.objects.filter(available=True,featured=True)[:8],'categories':Category.objects.all()})
def shop(request): return render(request,'shop.html',{'products':_products(request),'categories':Category.objects.all(),'purity_options':[375,585,750,916,958,999]})
def product_detail(request,slug): return render(request,'product_detail.html',{'product':get_object_or_404(Product,slug=slug),'related':Product.objects.filter(available=True).exclude(slug=slug)[:4]})
def cart(request):
    cart=request.session.get('cart',{}); products=Product.objects.filter(id__in=cart); rows=[]; total=0
    for p in products: qty=cart.get(str(p.id),cart.get(p.id,0)); rows.append((p,qty,p.current_price*qty)); total+=p.current_price*qty
    return render(request,'cart.html',{'rows':rows,'total':total})
def cart_add(request,pk):
    cart=request.session.setdefault('cart',{}); key=str(pk); cart[key]=cart.get(key,0)+1; request.session.modified=True; messages.success(request,'Маҳсулот ба сабади шумо илова шуд.'); return redirect(request.META.get('HTTP_REFERER','cart'))
def cart_update(request,pk):
    cart=request.session.setdefault('cart',{}); qty=max(0,int(request.POST.get('quantity',1))); key=str(pk)
    if qty: cart[key]=qty
    else: cart.pop(key,None)
    request.session.modified=True; return redirect('cart')
def cart_remove(request,pk): request.session.setdefault('cart',{}).pop(str(pk),None); request.session.modified=True; return redirect('cart')
def checkout(request):
    cart=request.session.get('cart',{}); products=Product.objects.filter(id__in=cart); total=sum(p.current_price*cart.get(str(p.id),0) for p in products)
    if not products: return redirect('shop')
    form=CheckoutForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        order=Order.objects.create(number='SG-'+str(__import__('secrets').randbelow(9000)+1000),total=total,**form.cleaned_data)
        for p in products: OrderItem.objects.create(order=order,product=p,quantity=cart.get(str(p.id),0),price=p.current_price)
        request.session['cart']={}; return redirect('order_success',number=order.number)
    return render(request,'checkout.html',{'form':form,'total':total})
def order_success(request,number):
    order=get_object_or_404(Order.objects.prefetch_related('items__product'),number=number); lines='\n'.join(f'- {i.product.name} ({i.product.code}) x{i.quantity}: {i.price*i.quantity} TJS' for i in order.items.all()); text=f'Hello SAID GOLD!\n\nI would like to confirm my order.\n\nOrder number: #{order.number}\n\nProducts:\n{lines}\n\nTotal: {order.total} TJS\n\nCustomer: {order.full_name}\nPhone: {order.phone}\nAddress: {order.address}\n\nPlease contact me regarding this order.'; return render(request,'success.html',{'order':order,'whatsapp':f'https://wa.me/{settings.WHATSAPP_NUMBER}?text={quote(text)}'})
