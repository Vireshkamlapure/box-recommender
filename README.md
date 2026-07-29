# Ecommerce Box Recommendation Service

A lightweight, Django-based REST service that calculates and recommends the most cost-effective shipping box for an ecommerce order based on item dimensions, weight capacities, and box dimensions.

---

## Features

* **Cost-Optimal Selection:** Evaluates available shipping boxes ordered by cost to always return the cheapest suitable option.
* **Service Layer Architecture:** Decouples core packing logic from HTTP views into an isolated `services.py` layer for testability and reusability.
* **Database Optimization:** Prevents N+1 database queries using `select_related` when fetching order items and product specifications.
* **Transactional Safety:** Wraps order creation in `transaction.atomic()` to guarantee atomic DB operations on request failures.
* **Django Admin Integration:** Dedicated admin interfaces for managing products, boxes, and orders with tabular inlines.
* **Automated Test Suite:** Comprehensive unit and integration test coverage for success and edge-case scenarios.

---

## Project Structure

```plaintext
box_recommender/
├── manage.py
├── requirements.txt
├── README.md
├── box_recommender/          # Project configuration
│   ├── settings.py
│   ├── urls.py
│   └── ...
└── fulfillment/             # Main application
    ├── admin.py             # Custom Django Admin configuration
    ├── models.py            # Product, Box, Order, OrderItem models
    ├── services.py          # Core box recommendation algorithm
    ├── views.py             # API endpoint request & response handling
    ├── urls.py              # App routing
    └── tests.py             # Unit and integration test suite
```

## Installation & Setup
### Prerequisites
- Python 3.10+
- Git

## Steps
0. Clone the repository and enter the directory:
```Bash
    git clone <your-repo-url>
cd box_recommender
```
1. Create and activate a virtual environment:
- Windows:
```Bash
python -m venv venv
venv\Scripts\activate
```
- Linux/macOS:
```Bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:
```Bash
pip install -r requirements.txt
```
3. Apply database migrations:
```Bash
python manage.py migrate
```
4. Create a superuser to access the admin panel:
```Bash
python manage.py createsuperuser
```
5. Start the development server:
```Bash
python manage.py runserver
```
## API Documentation
### Recommend Box
- Endpoint: POST ```Bash /api/recommend-box/ ```
- Content-Type: ```Bash application/json ```

### Example Request
```Bash
{
  "items": [
    { "product_id": 1, "quantity": 2 },
    { "product_id": 2, "quantity": 1 }
  ]
}
```

### Example Successful Response (200 OK)
```Bash
{
  "order_id": "c9bf9e57-1685-4c89-bafb-ff5af830be8a",
  "recommended_box": {
    "id": 3,
    "name": "Medium Box",
    "cost": "3.50"
  }
}
```
### Example Error Response (400 Bad Request)
```Bash 
{
  "error": "No box is large enough or strong enough to hold this order."
}
```
## Running Tests
To run the automated test suite execute:
```Bash 
python manage.py test
```
The test suite covers:
- Correct selection of the cheapest valid box.
- Proper rejection when an order exceeds weight or dimension capacities (400 Bad Request).
- Graceful handling of invalid or missing product IDs (404 Not Found).

## Key Assumptions & Algorithm Design
3D Bin Packing is a known NP-Hard problem. To balance computation speed with physical real-world constraints within the scope of this assignment, the recommendation service uses a heuristic approach:
- Units: Dimensions are stored in millimeters (mm) and weight in grams (g) as PositiveIntegerField to eliminate floating-point calculation errors.
- Rotation: Items are assumed to be fully rotatable in any axis inside the box.
- Evaluation Criteria: A box is considered valid for an order if and only if:
    - Weight Capacity: Total order weight ≤ Box maximum weight.
    - Volume Capacity: Total order volume ≤ Box internal volume.
    - Dimension Fit: The maximum dimension of any single item in the order ≤ the maximum internal dimension of the box.
- Single-Box Scope: Orders are currently packed into a single box. If an order exceeds the capacity of the largest box, the system raises an exception rather than attempting multi-box splitting.

## Future Improvements
- Multi-Box Splitting: Integrate full 3D Bin Packing libraries (e.g., py3bp) to handle splitting oversized orders across multiple boxes.
- Fragile Item Handling: Support stacking rules and fragile item placement flags in the database schema.
- Authentication & Rate Limiting: Migrate views to Django REST Framework (DRF) to introduce token/API key authentication and throttling.