from django.template import Library

register=Library()

@register.simple_tag
def flower_in_wishlist(request,uuid):

    if request.user and request.user.is_authenticated and request.user.role=='User':

        return request.user.wishlist.flowers.filter(uuid=uuid).exists()

    return False

@register.simple_tag
def flower_in_cart(request,uuid):

    if request.user and request.user.is_authenticated and request.user.role=='User':

        return request.user.cart.flowers.filter(uuid=uuid).exists()

    return False

@register.simple_tag
def no_items_in_cart(request):

    if request.user and request.user.is_authenticated and request.user.role=='User':
    
            return request.user.cart.flowers.all().count()
    
    return 0