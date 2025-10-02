# api/views.py

from rest_framework import viewsets
from .models import Corporation, ComplaintRaiser, Complaint
from .serializers import CorporationSerializer, ComplaintRaiserSerializer, ComplaintSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

class CorporationViewSet(viewsets.ModelViewSet):
    queryset = Corporation.objects.all()
    serializer_class = CorporationSerializer

class ComplaintRaiserViewSet(viewsets.ModelViewSet):
    queryset = ComplaintRaiser.objects.all()
    serializer_class = ComplaintRaiserSerializer


class ComplaintViewSet(viewsets.ModelViewSet):
    queryset = Complaint.objects.all()
    serializer_class = ComplaintSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        raiser_id = self.request.query_params.get('raiser_id')
        corp_id = self.request.query_params.get('corp_id')

        if raiser_id:
            queryset = queryset.filter(raiser_id__raiser_id=raiser_id)
        if corp_id:
            queryset = queryset.filter(corp_id__corp_id=corp_id)

        return queryset

@api_view(['POST'])
def login_corporation(request):
    corp_id = request.data.get('corp_id')
    try:
        corp = Corporation.objects.get(corp_id=corp_id)
        return Response(CorporationSerializer(corp).data)
    except Corporation.DoesNotExist:
        return Response({'error': 'Corporation ID not found'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['POST'])
def login_raiser(request):
    raiser_id = request.data.get('raiser_id')
    try:
        raiser = ComplaintRaiser.objects.get(raiser_id=raiser_id)
        return Response(ComplaintRaiserSerializer(raiser).data)
    except ComplaintRaiser.DoesNotExist:
        return Response({'error': 'Raiser ID not found'}, status=status.HTTP_404_NOT_FOUND)

