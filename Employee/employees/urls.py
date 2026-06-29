from django.urls import path
from .views import(
    EmployeeAPIView,
    Employee2APIView,
    Employee3APIView,
    Employee4APIView,
    Employee5APIView,
    Employee6APIView, 
    Employee7APIView,
    Employee8APIView,
    Employee9APIView,
    Employee10APIView
)


urlpatterns = [
    path(
        'api/v1/employee1/', EmployeeAPIView.as_view()
    ),
    path(
        'api/v1/employee2/', Employee2APIView.as_view()
    ),
    path(
        'api/v1/employee3/', Employee3APIView.as_view()
    ),
    path(
        'api/v1/employee4/', Employee4APIView.as_view()
    ),
    path(
        'api/v1/employee5/', Employee5APIView.as_view()
    ),
    path(
        'api/v1/employee6/', Employee6APIView.as_view()
    ),
    path(
        'api/v1/employee7/', Employee7APIView.as_view()
    ),
    path(
        'api/v1/employee8/', Employee8APIView.as_view()
    ),
    path(
        'api/v1/employee9/', Employee9APIView.as_view()
    ),
    path(
        'api/v1/employee10/', Employee10APIView.as_view()
    ),
]
