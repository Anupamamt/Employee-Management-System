from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Form, FormField
from .serializers import FormSerializer, FormFieldSerializer
from rest_framework import status

class FormListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        forms = Form.objects.all()
        serializer = FormSerializer(forms, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = FormSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(created_by=request.user)
        return Response(serializer.data)
class FormDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        form = Form.objects.get(pk=pk)
        serializer = FormSerializer(form)
        return Response(serializer.data)

    def delete(self, request, pk):
        form = Form.objects.get(pk=pk)
        form.delete()
        return Response({"message": "Form deleted"})
    
    def put(self, request, pk):
        try:
            form = Form.objects.get(pk=pk)
        except Form.DoesNotExist:
            return Response(
                {"error": "Form not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = FormSerializer(
            form,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Form updated successfully"}
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class FormFieldCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, form_id):
        form = Form.objects.get(id=form_id)

        serializer = FormFieldSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(form=form)

        return Response(serializer.data)
class FormFieldUpdateDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request, pk):
        try:
            field = FormField.objects.get(pk=pk)
        except FormField.DoesNotExist:
            return Response(
                {"error": "Field not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = FormFieldSerializer(
            field,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Field updated successfully"}
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        field = FormField.objects.get(pk=pk)
        field.delete()
        return Response({"message": "Field deleted"})

class ReorderFormFieldsView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, form_id):
        form = Form.objects.get(id=form_id)

        for item in request.data:
            FormField.objects.filter(
                id=item['id'],
                form=form
            ).update(order=item['order'])

        return Response({"message": "Fields reordered successfully"})
