from django.db import models

class Node(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Edge(models.Model):
    source = models.ForeignKey(
        Node, related_name='outgoing_edges', on_delete=models.CASCADE
    )
    destination = models.ForeignKey(
        Node, related_name='incoming_edges', on_delete=models.CASCADE
    )
    latency = models.FloatField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['source', 'destination'], name='unique_edge')
        ]

class RoutePath(models.Model):
    source = models.ForeignKey(Node, related_name='route_paths_from', on_delete=models.PROTECT)
    destination = models.ForeignKey(Node, related_name='route_paths_to', on_delete=models.PROTECT)
    total_latency = models.FloatField()
    path = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]