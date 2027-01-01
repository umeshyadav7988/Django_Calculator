from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .payload import parse_payload

from .calculations import calculate_result


@csrf_exempt
def calculate(request):
    if request.method != "POST":
        response = JsonResponse({"error": "Invalid request method"}, status=405)
        response["Allow"] = "POST"
        return response

    try:
        data = parse_payload(request.body)
    except ValueError:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    try:
        result = calculate_result(data)
    except ValueError as error:
        return JsonResponse({"error": str(error)}, status=400)

    return JsonResponse({"result": result})

