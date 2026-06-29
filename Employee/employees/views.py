from rest_framework.views import APIView, Response, status
from .models import Employee
from .serializers import EmployeeSerializer, EmployeePreviewSerializer


class EmployeeAPIView(APIView):
    def get(self, request):
        employee_list = Employee.objects.all()
        serializer = EmployeeSerializer(employee_list, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

class Employee2APIView(APIView):
    def get(self, request):
        employee_list = Employee.objects.filter(age__gt=25)
        serializer = EmployeeSerializer(employee_list, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

class Employee3APIView(APIView):
    def get(self, request):
        employee_list = Employee.objects.filter(age__gt=30)
        serializer = EmployeeSerializer(employee_list, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

class Employee4APIView(APIView):
    def get(self, request):
        employee_list = Employee.objects.order_by('salary')
        serializer = EmployeeSerializer(employee_list, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
class Employee5APIView(APIView):
    def get(self, requset):
        employee_list = Employee.objects.order_by('-salary')
        serializer = EmployeeSerializer(employee_list, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
class Employee6APIView(APIView):
    def get(self, requset):
        employee_list = Employee.objects.filter(is_manager=True).order_by('-salary')
        serializer = EmployeeSerializer(employee_list, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
class Employee7APIView(APIView):
    def get(self, request):
        employee_list = Employee.objects.filter(age__lt=40)
        serializer = EmployeeSerializer(employee_list, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

class Employee8APIView(APIView):
    def get(self, request):
        employee_list = Employee.objects.order_by('-salary')[:5]
        serializer = EmployeeSerializer(employee_list, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
class Employee9APIView(APIView):
    def get(self, request):
        employee_list = Employee.objects.order_by('full_name')
        serializers = EmployeeSerializer(employee_list, many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)
    
    
class Employee10APIView(APIView):
    def get(self, request):
        employee_list = Employee.objects.filter(is_manager=True, age__gt=30)
        serializers = EmployeeSerializer(employee_list, many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)    