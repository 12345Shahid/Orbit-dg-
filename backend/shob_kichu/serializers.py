from rest_framework import serializers
from .models import Jagga, Path, Kam, Shokol
from django.contrib.auth.models import User

class BandaSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class JaggaSerializer(serializers.ModelSerializer):
    malik_naami = serializers.ReadOnlyField(source='malik.username')
    
    class Meta:
        model = Jagga
        fields = ['id', 'naam', 'jinish', 'malik', 'malik_naami', 'shomoy']

class PathSerializer(serializers.ModelSerializer):
    class Meta:
        model = Path
        fields = ['id', 'naam', 'jagga', 'kakhon']

class KamSerializer(serializers.ModelSerializer):
    bondhu_naami = serializers.ReadOnlyField(source='bondhu.username')
    
    class Meta:
        model = Kam
        fields = ['id', 'matha', 'bolen', 'poth', 'obostha', 'gurotto', 'bondhu', 'bondhu_naami', 'shomoy_hoyeche']

class ShokolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shokol
        fields = '__all__'
