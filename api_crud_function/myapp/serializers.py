from rest_framework import serializers
from myapp.models import *

class Studentser(serializers.ModelSerializer):
    class Meta:
        model = Stud
        fields = '__all__'