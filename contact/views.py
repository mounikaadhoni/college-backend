from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Contact, ChatbotFlow
import json

# Main UI view render
def index(request):
    return render(request, 'index.html')

# Dynamic Flow Capture View Endpoint
@csrf_exempt
def save_flow_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            bot_id = data.get('botId', 'default_bot')
            flow = data.get('flow', data)
            
            # Direct insertion to database storage table
            ChatbotFlow.objects.create(
                bot_id=bot_id,
                flow_data=json.dumps(flow)
            )
            return JsonResponse({'status': 'success', 'message': 'Questions mapped to Django backend!'}, status=201)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
            
    return JsonResponse({'status': 'error', 'message': 'Invalid Method'}, status=405)