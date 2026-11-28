from django.shortcuts import render
from .models import Node, Edge, RoutePath
from .serializers import NodeSerializer, EdgeSerializer, ShortestRouteSerializer, RoutePathSerializer
from .services import find_shortest_path
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class NodeCreateView(APIView):
    def get(self, request):
        nodes = Node.objects.all()
        serializer = NodeSerializer(nodes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer=NodeSerializer(data=request.data)
        if serializer.is_valid():
            node=serializer.save()
            return Response(NodeSerializer(node).data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        try:
            node = Node.objects.get(pk=pk)
            node.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Node.DoesNotExist:
            return Response({"error": "Node not found."}, status=status.HTTP_404_NOT_FOUND)

class EdgeCreateView(APIView):
    def get(self, request):
        edges = Edge.objects.all()
        serializer = EdgeSerializer(edges, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer=EdgeSerializer(data=request.data)
        if serializer.is_valid():
            edge=serializer.save()
            return Response(EdgeSerializer(edge).data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        try:
            edge = Edge.objects.get(pk=pk)
            edge.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Edge.DoesNotExist:
            return Response({"error": "Edge not found."}, status=status.HTTP_404_NOT_FOUND)

class ShortestRouteView(APIView):
    def post(self, request):
        serializer = ShortestRouteSerializer(data=request.data)
        if serializer.is_valid():
            source = serializer.validated_data['source']
            destination = serializer.validated_data['destination']

            total_latency, path_ids = find_shortest_path(source.id, destination.id)

            if total_latency is None:
                return Response({"error": f"No path found between {source.name} and {destination.name}."}, status=status.HTTP_404_NOT_FOUND)

            nodes = Node.objects.in_bulk(path_ids)

            path = [nodes[node_id].name for node_id in path_ids]
            print("Total latency:", total_latency)
            print("Path:", path)

            route_path = RoutePath.objects.create(
                source=source,
                destination=destination,
                total_latency=total_latency,
                path=path
            )

            return Response({
                "total_latency": total_latency,
                "path": path
            }, status=status.HTTP_200_OK)

class RouteHistoryView(APIView):
    def get(self, request):
        route_path = RoutePath.objects.all()
        serializer = RoutePathSerializer(route_path, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)