from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from .models import Category, Content, Profile
from .forms import LoginUserForm, RegisterUserForm


# class ContentListView(ListView):
#     model = Content
#     context_object_name = 'list_contents'
#     template_name = 'MyTube/index.html'
#     extra_context = {'title': 'AZHUR'}
#     ordering = '-created_at'


def home(request):

    gender_filter = request.GET.get('gender')


    if gender_filter:
        contents = Content.objects.filter(gender=gender_filter).prefetch_related('category')
    else:
        contents = Content.objects.all().prefetch_related('category')

    # беру категории для меню
    cats = Category.objects.all()

    # отпр в шаблон
    return render(request, 'AZHUR/index.html', {
        'contents': contents,
        'cats': cats,
        'current_gender': gender_filter  #  подсветить активную кнопку
    })


def content_by_category(request, pk):
    contents = Content.objects.filter(category = pk)
    categories = Category.objects.all()
    cat = Category.objects.get(pk=pk)

    context = {
        'contents': contents,
        'cats': categories,
        'title': f'AZHUR: {cat.title}'

    }

    return render(request, 'AZHUR/index.html', context)



def product_detail(request, pk):
    # достать конкретный объект Content по его pk
    product = get_object_or_404(Content, pk=pk)

    return render(request, 'AZHUR/product_detail.html', {'content': product})




class LoginUserView(LoginView):
    form_class = LoginUserForm
    template_name = 'AZHUR/login.html'
    next_page = 'home'
    redirect_authenticated_user = 'home'
    extra_context = {'title': 'Авторизация'}


def logout_user_view(request):
    logout(request)
    return redirect('home')





def register_user_view(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            form = RegisterUserForm(data=request.POST)
            if form.is_valid():
                user = form.save()
                profile = Profile.objects.create(user=user)
                profile.save()
                return redirect('login')
        else:
            form = RegisterUserForm()

        context = {
            'title': 'Регистрация',
            'form': form
        }
        return render(request, 'AZHUR/register.html', context)

    else:
        return redirect('home')


from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from AZHUR.models import Content
from .cart import Cart


@require_POST
def cart_add(request, product_id):
    """Добавление товара в корзину"""
    cart = Cart(request)
    product = get_object_or_404(Content, id=product_id)

    # Получаем данные из скрытых полей формы
    quantity = int(request.POST.get('quantity', 1))
    size = request.POST.get('size', 'M')  # размер по умолчанию если не выбран

    cart.add(product=product, quantity=quantity, size=size)

    messages.success(request, f'Товар "{product.title}" успешно добавлен в корзину!')

    #  возврат на ту же страницу после добавления
    return redirect(request.META.get('HTTP_REFERER', 'home'))


def cart_remove(request, product_id):

    cart = Cart(request)
    product = get_object_or_404(Content, id=product_id)
    cart.remove(product)
    return redirect('cart_detail')


def cart_detail(request):

    cart = Cart(request)
    return render(request, 'AZHUR/korzina.html', {'cart': cart})
