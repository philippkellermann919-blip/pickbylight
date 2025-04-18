from django.shortcuts import render, get_object_or_404, redirect
from .models import Order
from django.contrib import messages


def orders(request):
    orders = Order.objects.filter(is_completed=False).order_by('created_at')
    return render(request, 'all_orders.html', {'orders': orders})


def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    if request.method == 'POST':
        # Step 1: Prüfen, ob genug Bestand vorhanden ist
        for item in order.items.all():
            if item.quantity > item.box.stock:
                messages.error(request, f"Nicht genug Teile für {item.box.form} {item.box.color} in Box {item.box.position}")
                return render(request, 'order_detail.html', {'order': order})

        # Step 2: Bestand reduzieren
        for item in order.items.all():
            item.box.stock -= item.quantity
            item.box.save()

        # Step 3: Auftrag abschließen
        order.is_completed = True
        order.save()
        messages.success(request, "Auftrag wurde erfolgreich abgeschlossen.")
        return render(request, 'order_detail.html', {'order': order})

    return render(request, 'order_detail.html', {'order': order})