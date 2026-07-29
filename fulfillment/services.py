from .models import Box

class NoSuitableBoxFound(Exception):
    """Custom exception raised when an order cannot fit in any available box."""
    pass

def get_best_box_for_order(order):
    """
    Calculates the cheapest box that can fit the given order based on 
    weight, volume, and maximum dimension constraints.
    """
    
    # 1. Fetch items efficiently
    # select_related('product') prevents the "N+1 query" problem by fetching 
    # the product data in the same database query as the order items.
    items = order.items.select_related('product').all()
    
    if not items:
        raise ValueError("Cannot pack an empty order.")
        
    total_volume = 0
    total_weight = 0
    max_item_dimension = 0
    
    # 2. Calculate the order's total requirements
    for item in items:
        product = item.product
        quantity = item.quantity
        
        total_volume += (product.volume * quantity)
        total_weight += (product.weight * quantity)
        
        # Find the absolute longest side of this specific product
        product_max_side = max(product.length, product.width, product.height)
        if product_max_side > max_item_dimension:
            max_item_dimension = product_max_side
            
    # 3. Evaluate available boxes, starting with the cheapest
    available_boxes = Box.objects.order_by('cost')
    
    for box in available_boxes:
        # Check 1: Can the box support the weight?
        if total_weight > box.max_weight:
            continue
            
        # Check 2: Is the box voluminous enough?
        if total_volume > box.volume:
            continue
            
        # Check 3: Will the longest item physically fit inside?
        box_max_side = max(box.internal_length, box.internal_width, box.internal_height)
        if max_item_dimension > box_max_side:
            continue
            
        # Because we ordered by cost, the first box that passes all checks is our winner!
        return box
        
    # 4. If the loop finishes without returning, no box was big/strong enough.
    raise NoSuitableBoxFound("No box is large enough or strong enough to hold this order.")