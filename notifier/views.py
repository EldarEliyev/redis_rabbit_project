from rest_framework.response import Response
from rest_framework.decorators import api_view
from.tasks import send_email_task


@api_view(['POST'])
def register_user(request):
    email = request.data.get('email')
    send_email_task.delay(email)

    return Response({
        "message": "Qeydiyyat uğurludur. Email arxa planda göndərilir.",
        "broker_status": "Mesaj Redis-ə ötürüldü"
    })

