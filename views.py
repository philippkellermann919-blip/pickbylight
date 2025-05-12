from django.shortcuts import render, get_object_or_404, redirect
from .models import Order, OrderItem
from django.contrib import messages
from .controllers.system_controller import Microcontroller
import time

controller = Microcontroller()

def run_single_task(request):
    controller.excecuteTask(controller.lcd1, 80, controller.led_strip)
    return redirect('/orders')

def orders(request):
    controller.initial()
    orders = Order.objects.filter(is_completed=False).order_by('created_at')
    return render(request, 'all_orders.html', {'orders': orders})

def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    if request.method == 'POST':
        if 'cancel_order' in request.POST:
            # Autor Atdhe Shabani: Neuer Zweig für Abbrechen-Button hinzugefügt
            messages.warning(request, "Der Auftrag wurde abgebrochen.")
            controller.led_strip.clear()
            controller.lcd1.clear()
            return redirect('orders')

        # 1. Sammle alle eindeutigen Boxen aus den OrderItems
        involved_boxes = []
        for item in order.items.all():
            if item.box not in involved_boxes:
                involved_boxes.append(item.box)

        # 2. Aktiviere LEDs für jede betroffene Box in rot
        for box in involved_boxes:
            start_led = (box.position - 1) * 6
            end_led = start_led + 5
            controller.led_strip.set_pixel(start_led, end_led, (255, 0, 0))  # Rot

        # 3. Warte auf Touch
        while not controller.touch_sensor.check_state():
            time.sleep(0.1)

        # 4. Prüfe Bestand
        for item in order.items.all():
            if item.quantity > item.box.stock:
                messages.error(request, f"Nicht genug Teile für {item.box.form} {item.box.color} in Box {item.box.position}")
                controller.led_strip.clear()
                return render(request, 'order_detail.html', {'order': order})

        # 5. Bestand reduzieren
        for item in order.items.all():
            item.box.stock -= item.quantity
            item.box.save()

        # 6. Auftrag als abgeschlossen markieren
        order.is_completed = True
        order.save()

        # 7. Hardwareaktion ausführen
        controller.excecuteOrder(order)

        # 8. LEDs & LCD zurücksetzen
        controller.led_strip.clear()
        controller.lcd1.clear()

        messages.success(request, "Auftrag wurde erfolgreich abgeschlossen.")
        return redirect('orders')

    return render(request, 'order_detail.html', {'order': order})

