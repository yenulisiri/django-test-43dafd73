from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Calculator
from .serializers import CalculatorSerializer

@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def calculator_api_view(request, pk=None):
    if request.method == 'GET':
        if pk is not None:
            try:
                calculator = Calculator.objects.get(pk=pk)
                serializer = CalculatorSerializer(calculator)
                return Response(serializer.data)
            except Calculator.DoesNotExist:
                return Response({"error": "Calculator instance not found."}, status=status.HTTP_404_NOT_FOUND)
        else:
            calculators = Calculator.objects.all()
            serializer = CalculatorSerializer(calculators, many=True)
            return Response(serializer.data)

    elif request.method == 'POST':
        serializer = CalculatorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'PUT':
        try:
            calculator = Calculator.objects.get(pk=pk)
        except Calculator.DoesNotExist:
            return Response({"error": "Calculator instance not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = CalculatorSerializer(calculator, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        try:
            calculator = Calculator.objects.get(pk=pk)
        except Calculator.DoesNotExist:
            return Response({"error": "Calculator instance not found."}, status=status.HTTP_404_NOT_FOUND)
        calculator.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['POST'])
def calculate_operation(request, pk, operation):
    try:
        calculator = Calculator.objects.get(pk=pk)
    except Calculator.DoesNotExist:
        return Response({"error": "Calculator instance not found."}, status=status.HTTP_404_NOT_FOUND)

    num = request.data.get('number')
    if num is None:
        return Response({"error": "Number is required for operation."}, status=status.HTTP_400_BAD_REQUEST)

    try:
        num = float(num)
    except ValueError:
        return Response({"error": "Invalid number provided."}, status=status.HTTP_400_BAD_REQUEST)

    try:
        if operation == 'add':
            calculator.add(num)
        elif operation == 'subtract':
            calculator.subtract(num)
        elif operation == 'multiply':
            calculator.multiply(num)
        elif operation == 'divide':
            calculator.divide(num)
        else:
            return Response({"error": "Invalid operation."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data)

    except ValueError as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def reset_calculator(request, pk):
    try:
        calculator = Calculator.objects.get(pk=pk)
    except Calculator.DoesNotExist:
        return Response({"error": "Calculator instance not found."}, status=status.HTTP_404_NOT_FOUND)

    calculator.reset()
    serializer = CalculatorSerializer(calculator)
    return Response(serializer.data)