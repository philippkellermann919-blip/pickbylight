from django.shortcuts import render, get_object_or_404, redirect
from .models import Order, OrderItem
from django.contrib import messages
from .mqtt_publisher import send_order_command  # your MQTT sender
from django.http import JsonResponse
import time

def orders(request):
    try:
        send_order_command({
            'command': 'initial',
    })
    except Exception as e:
            messages.error(request, f"Fehler beim abbrechen des Auftrags: {str(e)}")
            return render(request, 'order_detail.html', {'order': order})      
    orders = Order.objects.filter(is_completed=False).order_by('created_at')
    return render(request, 'all_orders.html', {'orders': orders})


def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    # Define box_payloads early so it's available to both start and cancel
    box_payloads = []
    for item in order.items.all():
        box = item.box
        box_payloads.append({
            'id': box.id,
            'position': box.position,
            'form': box.form,
            'color': box.color,
            'stock': box.stock,
            'quantity': item.quantity,
        })

    if request.method == 'POST':
        if 'cancel_order' in request.POST:
            try:
                send_order_command({
                    'command': 'cancel',
                    'order_id': order.id,
                    'boxes': box_payloads
                })
                messages.success(request, "Auftrag wurde an die Hardware gesendet.")
                return redirect('orders')
            except Exception as e:
                messages.error(request, f"Fehler beim abbrechen des Auftrags: {str(e)}")
                return render(request, 'order_detail.html', {'order': order})        

        # Step 1: Check feasibility
        insufficient_boxes = []
        for item in order.items.all():
            if item.quantity > item.box.stock:
                insufficient_boxes.append({
                    'box_id': item.box.id,
                    'position': item.box.position,
                    'form': item.box.form,
                    'color': item.box.color,
                    'required': item.quantity,
                    'available': item.box.stock,
                })

        if insufficient_boxes:
            for box in insufficient_boxes:
                messages.error(
                    request,
                    f"Nicht genug Teile in Box {box['position']}: "
                    f"{box['form']} {box['color']} "
                    f"(benötigt: {box['required']}, verfügbar: {box['available']})"
                )
            return render(request, 'order_detail.html', {'order': order})

        # Step 2: Send MQTT start command
        try:
            send_order_command({
                'command': 'start',
                'order_id': order.id,
                'boxes': box_payloads
            })
            return redirect('orders')
        except Exception as e:
            messages.error(request, f"Fehler beim Senden des Auftrags: {str(e)}")
            return render(request, 'order_detail.html', {'order': order})

    return render(request, 'order_detail.html', {'order': order})


