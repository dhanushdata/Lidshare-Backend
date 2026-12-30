import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def register(request):

    # Only allow POST requests
    if request.method != "POST":
        return JsonResponse(
            {"error": "Method not allowed"},
            status=405
        )

    # Parse incoming JSON
    try:
        data = json.loads(request.body)

    except json.JSONDecodeError:
        return JsonResponse(
            {"error": "Invalid JSON"},
            status=400
        )

    # Ensure the request body is a JSON object
    if not isinstance(data, dict):
        return JsonResponse(
            {"error": "Request body must be a JSON object"},
            status=400
        )

    # Get registration fields
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    # Validate required fields
    if not username or not email or not password:
        return JsonResponse(
            {
                "error": "Username, email and password are required"
            },
            status=400
        )

    # Temporary response until account creation is implemented
    return JsonResponse({
        "message": "Registration data received",
        "username": username,
        "email": email
    })