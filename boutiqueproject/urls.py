from django.contrib import admin
from django.urls import path
from boutiqueapp import views

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    # ADMIN
    path(
        'admin/',
        admin.site.urls
    ),

    # FIRST PAGE → LOGIN
    path(
        '',
        views.login_view,
        name='login_page'
    ),

    # LOGIN
    path(
        'login/',
        views.login_view,
        name='login'
    ),

    # HOME → AFTER LOGIN
    path(
        'home/',
        views.home,
        name='home'
    ),

    # PRODUCTS
    path(
        'products/',
        views.product_list,
        name='product_list'
    ),

    path(
        'product/<int:product_id>/',
        views.product_detail,
        name='product_detail'
    ),

    # CATEGORIES
    path(
        'category/saree/',
        views.category_products,
        {'category': 'Saree'},
        name='saree'
    ),

    path(
        'category/dress/',
        views.category_products,
        {'category': 'Dress'},
        name='dress'
    ),

    path(
        'category/kurti/',
        views.category_products,
        {'category': 'Kurti'},
        name='kurti'
    ),

    path(
        'category/accessories/',
        views.category_products,
        {'category': 'Accessories'},
        name='accessories'
    ),

    # ABOUT AND CONTACT
    path(
        'about/',
        views.about,
        name='about'
    ),

    path(
        'contact/',
        views.contact,
        name='contact'
    ),

    # REGISTER / LOGOUT
    path(
        'register/',
        views.register_view,
        name='register'
    ),

    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

    # CART
    path(
        'cart/',
        views.cart_view,
        name='cart'
    ),

    path(
        'cart/add/<int:product_id>/',
        views.add_to_cart,
        name='add_to_cart'
    ),

    path(
        'cart/remove/<int:item_id>/',
        views.remove_from_cart,
        name='remove_from_cart'
    ),

    path(
        'cart/update/<int:item_id>/<str:action>/',
        views.update_cart,
        name='update_cart'
    ),

    # CHECKOUT
    path(
        'checkout/',
        views.checkout_view,
        name='checkout'
    ),

    # ORDER SUCCESS
    path(
        'order-success/',
        views.order_success,
        name='order_success'
    ),

    # REVIEW
    path(
        'review/',
        views.add_review,
        name='add_review'
    ),

    # MY ORDERS
    path(
        'my-orders/',
        views.my_orders,
        name='my_orders'
    ),

    # ORDER DETAILS
    path(
        'order/<int:order_id>/',
        views.order_detail,
        name='order_detail'
    ),
]


# MEDIA FILES
if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )