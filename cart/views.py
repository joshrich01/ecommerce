import json
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
from products.models import Product

def _get_cart(request):
    return request.session.setdefault('cart', {})

def _save_cart(request, cart):
    request.session['cart'] = cart
    request.session.modified = True

def cart_summary(cart):
    items = []
    total = 0.0
    for pid, qty in cart.items():
        try:
            p = Product.objects.get(pk=int(pid))
        except Product.DoesNotExist:
            continue
        price = float(p.price)
        subtotal = price * int(qty)
        items.append({
            'product_id': p.id,
            'name': p.name,
            'price': f"{p.price:.2f}",
            'quantity': int(qty),
            'subtotal': f"{subtotal:.2f}",
            'image_url': p.image_url or f'https://picsum.photos/seed/{p.id}/300/200'
        })
        total += subtotal
    return items, f"{total:.2f}"

@csrf_exempt
def cart_view(request):
    """
    GET -> returns cart
    POST -> add/update: JSON {product_id, quantity}
    DELETE -> remove: JSON {product_id}
    """
    cart = _get_cart(request)
    if request.method == 'GET':
        items, total = cart_summary(cart)
        return JsonResponse({'items': items, 'total': total})

    try:
        payload = json.loads(request.body.decode() or '{}')
    except Exception:
        return HttpResponseBadRequest("Invalid JSON")

    if request.method == 'POST':
        pid = str(payload.get('product_id'))
        qty = int(payload.get('quantity', 1))
        if not pid:
            return HttpResponseBadRequest("product_id required")
        cart[pid] = cart.get(pid, 0) + qty
        _save_cart(request, cart)
        items, total = cart_summary(cart)
        return JsonResponse({'items': items, 'total': total})

    if request.method == 'DELETE':
        pid = str(payload.get('product_id'))
        if not pid:
            return HttpResponseBadRequest("product_id required")
        if pid in cart:
            del cart[pid]
            _save_cart(request, cart)
        items, total = cart_summary(cart)
        return JsonResponse({'items': items, 'total': total})

    return HttpResponseBadRequest("Unsupported method")
