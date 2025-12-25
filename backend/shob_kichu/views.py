from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from .models import Jagga, Path, Kam, Shokol
from .serializers import JaggaSerializer, PathSerializer, KamSerializer, BandaSerializer
from django.contrib.auth.models import User

# helper jinish - extract method rule ✂️
def ki_hobe_bolen(x):
    # todo: fix this weird logic later 😂
    res = True
    if x is None:
        res = False
    return res

def amar_koto_gula(data_list):
    # change for to while loop rule 🔄
    i = 0
    c = 0
    while i < len(data_list):
        c += 1
        i += 1
    return c

class JaggaViewSet(viewsets.ModelViewSet):
    queryset = Jagga.objects.all()
    serializer_class = JaggaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # invert if statement rule 🙃
        u = self.request.user
        if not u.is_authenticated:
            return
        serializer.save(malik=u)

class PathViewSet(viewsets.ModelViewSet):
    queryset = Path.objects.all()
    serializer_class = PathSerializer
    permission_classes = [permissions.IsAuthenticated]

# mix coding styles - using FBV here 🎭
@api_view(['GET', 'POST'])
@permission_classes([permissions.IsAuthenticated])
def kam_shob(request):
    if request.method == 'GET':
        kams = Kam.objects.all()
        # use extracted method and while loop
        tot = amar_koto_gula(list(kams))
        s = KamSerializer(kams, many=True)
        return Response({'kams': s.data, 'ginti': tot})
    
    elif request.method == 'POST':
        # invert if 
        if not ki_hobe_bolen(request.data):
                return Response({'error': 'bhul hoise'}, status=status.HTTP_400_BAD_REQUEST)
        
        s = KamSerializer(data=request.data)
        if s.is_valid():
            s.save()
            return Response(s.data, status=status.HTTP_201_CREATED)
        return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def banda_shob(request):
    # list of users
    b = User.objects.all()
    ser = BandaSerializer(b, many=True)
    return Response(ser.data)

# just a random function to show messy code 😂
def kichu_ekta():
    a=1
    b = 2 
    if a<b:
      print("thik ache")
    else:
        print("bhul")
    return a+b
