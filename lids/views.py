from django.http import JsonResponse

def lid_list(request):

    if request.method == "GET":

        username = request.GET.get("username")

        return JsonResponse({
            'username' : username,
            'lids' : []
        })

    return JsonResponse(
        {'error' : 'Method not allowed'},
        status = 405,
    )