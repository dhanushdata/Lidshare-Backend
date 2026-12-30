from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

def home(request):
    return HttpResponse("Welcome to LidShare Backend!")

@csrf_exempt
def api_info(request):

    if request.method == "GET":
        data = {
            "name" : "lidshare",
            "message" : "you sent a GET request"
        }

    elif request.method == "POST":
        data = {
            "name" : "lidshare",
            "message" : "you sent a POST request"
        }

    else:
        return JsonResponse(
            {"error" : "Method not allowed"},
            status = 405
        )

    return JsonResponse(data)