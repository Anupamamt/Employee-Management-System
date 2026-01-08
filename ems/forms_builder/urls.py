from django.urls import path
from .views import (
    FormListCreateView,
    FormDetailView,
    FormFieldCreateView,
    FormFieldUpdateDeleteView,
    ReorderFormFieldsView
)

urlpatterns = [
    # Forms
    path('', FormListCreateView.as_view()),
    path('<int:pk>/', FormDetailView.as_view()),

    # Fields
    path('<int:form_id>/fields/', FormFieldCreateView.as_view()),
    path('fields/<int:pk>/', FormFieldUpdateDeleteView.as_view()),

    # Drag & Drop reorder
    path('<int:form_id>/fields/reorder/', ReorderFormFieldsView.as_view()),
]
