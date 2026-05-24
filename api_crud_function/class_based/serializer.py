from rest_framework import serializers
from class_based.models import *

class Empser(serializers.ModelSerializer):
    class Meta:
        model = Emp
        fields = "__all__"