from rest_framework import serializers
from .models import Item

class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        #fields = '__al__' this is for all fields
        fields = ('category','subcategory','name','amount')

