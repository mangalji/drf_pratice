#from django.shortcuts import render
#from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import ItemSerializer
from .models import Item
from rest_framework import status,serializers

#class ItemViewSet(viewsets.ViewSet):
 #   queryset = Item.objects.all()
  #  serializer_class = ItemSerializer
  # above code using viewset with class

@api_view(['GET'])
def apiOverview(request):
    api_urls = {
            'all_items':'/',
            'search by category':'/?category=category_name',
            'search by subcategory':'/?subcategory=category_name',
            'Add':'/create',
            'Update':'/update/pk',
            'Delete':'/item/pk/delete'
            }
    return Response(api_urls)

@api_view(['POST'])
def add_items(request):
    item = ItemSerializer(data=request.data)
    
    #validating for alreadt existing data
    if Item.objects.filter(**request.data).exists():
        raise serializers.ValidationError('This data already exists')

    if item.is_valid():
        item.save()
        return Response(item.data)
    else:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
@api_view(['GET'])
def view_items(request):
    
    #checking for the parameters from the url

    if request.query_params:
        items = Item.objects.filter(**request.query_params.dict())
    else:
        items = Item.objects.all()

    # if there is something in items else raise error
    if items:
        serializer = ItemSerializer(items,many=True)
        return Response(serializer.data)
    else:
        return Response(status=status.HTTP_404_NOT_FOUND)


@api_view(['POST'])
def update_items(request,pk):
    item = Item.objects.get(pk=pk)
    data = Itemserializer(instance=item,data=request.data)
    if data.is_valid():
        data.save()
        return Response(data.data)
    else:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
def delete_items(request,pk):
    item = get_object_or_404(Item,pk=pk)
    item.delete()
    return Response(status=status.HTTP_202_ACCEPTED)

