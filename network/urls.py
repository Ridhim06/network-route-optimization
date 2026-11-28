from django.urls import path
from .views import NodeCreateView, EdgeCreateView, ShortestRouteView, RouteHistoryView

urlpatterns=[
    path('nodes/', NodeCreateView.as_view(), name='node-create'),
    path('nodes/<int:pk>/', NodeCreateView.as_view(), name='node-create'),
    path('edges/', EdgeCreateView.as_view(), name='edge-create'),
    path('edges/<int:pk>/', EdgeCreateView.as_view(), name='edge-create'),
    path('shortest-route/', ShortestRouteView.as_view(), name='shortest-route'),
    path('route-history/', RouteHistoryView.as_view(), name='route-history')
]