from django.shortcuts import render, get_object_or_404, redirect
from .models import Order, Box
from django.contrib import messages
from .mqtt_service import MQTTService
import json
import logging
from django.core.cache import cache


def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    mqtt_service = MQTTService()
    
    if request.method == 'POST' and 'cancel_order' in request.POST:
        mqtt_service.send_order_command({
            'command': 'cancel_order',
            'order_id': order_id
        })
        messages.warning(request, "Der Auftrag wurde abgebrochen.")
        return redirect('orders')
    
    # Start order processing
    if request.method == 'POST' and 'start_order' in request.POST:
        # Get unique boxes and quantities
        box_quantities = {}
        for item in order.items.all():
            box_quantities.setdefault(item.box, 0)
            box_quantities[item.box] += item.quantity
        
        # Prepare order data
        order_data = {
            'command': 'start_order',
            'order_id': order_id,
            'boxes': [{
                'position': box.position,
                'quantity': quantity,
                'form': box.form,
                'color': box.color
            } for box, quantity in box_quantities.items()]
        }
        
        # Store in cache for processing
        cache.set(f'order_{order_id}', {
            'box_quantities': box_quantities,
            'confirmed_boxes': set()
        }, timeout=3600)
        
        # Send to hardware
        mqtt_service.send_order_command(order_data)
        messages.info(request, "Auftrag gestartet. Bitte die Boxen bestätigen.")
    
    return render(request, 'order_detail.html', {'order': order})
