from rest_framework import serializers
from .models import Node, Edge, RoutePath

class NodeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Node
        fields = '__all__'

    def validate_name(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError("Node name cannot be empty.")

        if Node.objects.filter(name__iexact=value).exists():
            raise serializers.ValidationError("Node with this name already exists.")
        
        return value

class EdgeSerializer(serializers.ModelSerializer):
    source = serializers.SlugRelatedField(slug_field='name', queryset=Node.objects.all())
    destination = serializers.SlugRelatedField(slug_field='name', queryset=Node.objects.all())
    latency = serializers.FloatField(min_value=0.000001)
    class Meta:
        model = Edge
        fields = '__all__'

    def validate_data(self, cleaned_data):
        source = cleaned_data.get('source')
        destination = cleaned_data.get('destination')
        latency = cleaned_data.get('latency')
        source = source.strip()
        destination = destination.strip()
        if not source or not destination:
            raise serializers.ValidationError("Source and destination nodes cannot be empty.")

        if Edge.objects.filter(source__iexact=source, destination__iexact=destination).exists():
            raise serializers.ValidationError("Edge with these nodes already exists.")

        if source == destination:
            raise serializers.ValidationError("Source and destination nodes cannot be the same.")

        if latency is not None and latency <= 0:
            raise serializers.ValidationError("Latency must be a positive number.")

        return cleaned_data

class ShortestRouteSerializer(serializers.Serializer):
    source = serializers.SlugRelatedField(slug_field='name', queryset=Node.objects.all())
    destination = serializers.SlugRelatedField(slug_field='name', queryset=Node.objects.all())

class RoutePathSerializer(serializers.ModelSerializer):
    source = serializers.SlugRelatedField(slug_field='name', read_only=True)
    destination = serializers.SlugRelatedField(slug_field='name', read_only=True)

    class Meta:
        model = RoutePath
        fields = ['source', 'destination', 'total_latency', 'path', 'created_at']