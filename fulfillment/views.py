import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.db import transaction

from .models import Order, OrderItem, Product
from .services import get_best_box_for_order, NoSuitableBoxFound

@csrf_exempt
@require_POST
def recommend_box_view(request):
    """
    Accepts a JSON payload of items, creates an order, 
    and returns the recommended box.
    """
    try:
        # 1. Parse the incoming JSON request
        data = json.loads(request.body)
        items_data = data.get('items', [])
        
        if not items_data:
            return JsonResponse({"error": "No items provided."}, status=400)
            
        # 2. Safely create the order and items in the database
        # transaction.atomic() ensures that if anything fails inside this block,
        # the database rolls back and doesn't save a partial order.
        with transaction.atomic():
            order = Order.objects.create()
            
            for item in items_data:
                product_id = item.get('product_id')
                quantity = item.get('quantity', 1)
                
                product = Product.objects.get(id=product_id)
                OrderItem.objects.create(order=order, product=product, quantity=quantity)
        
        # 3. Call our service layer to do the heavy lifting
        box = get_best_box_for_order(order)
        
        # 4. Return a successful JSON response
        return JsonResponse({
            "order_id": str(order.id),
            "recommended_box": {
                "id": box.id,
                "name": box.name,
                "cost": str(box.cost)  # Convert Decimal to string for JSON serialization
            }
        }, status=200)

    # 5. Handle all expected failure states gracefully
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON payload."}, status=400)
    except Product.DoesNotExist:
        # If product isn't found, the transaction is rolled back automatically
        return JsonResponse({"error": f"Product with ID {product_id} not found."}, status=404)
    except NoSuitableBoxFound as e:
        return JsonResponse({"error": str(e)}, status=400)
    except Exception as e:
        # Catch-all for unexpected server errors
        return JsonResponse({"error": "An unexpected error occurred."}, status=500)