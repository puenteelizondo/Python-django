from django.contrib.auth.models import User
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.permissions import IsAuthenticated
from django.http import JsonResponse
import json


@api_view(['POST'])
@permission_classes([AllowAny])
def registro(request):
    datos = request.data

    if User.objects.filter(username=datos.get('usuario')).exists():
        return JsonResponse({'error': 'Usuario ya existe'}, status=400)

    user = User.objects.create_user(
        username=datos.get('usuario'),
        email=datos.get('email'),
        password=datos.get('contraseña')
    )

    return JsonResponse({'mensaje': 'Usuario creado'}, status=201)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def perfil(request):
    return JsonResponse({
        "id": request.user.id,
        "usuario": request.user.username,
        "email": request.user.email
    })