from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        data = {'input_number': 10}
        serializer = CalculatorSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculator = serializer.save()
        self.assertEqual(calculator.input_number, 10)
        self.assertEqual(calculator.result, 0)


    def test_serializer_invalid_data_non_numeric(self):
        data = {'input_number': 'abc'}
        serializer = CalculatorSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('input_number', serializer.errors)

    def test_serializer_invalid_data_empty(self):
        data = {}
        serializer = CalculatorSerializer(data=data)
        self.assertTrue(serializer.is_valid()) # This is valid because input_number has a default
        calc = serializer.save()
        self.assertEqual(calc.input_number, 0)

    def test_serializer_read_only_fields(self):
        data = {'input_number': 10, 'result': 5} # Attempting to set result on creation
        serializer = CalculatorSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculator = serializer.save()
        self.assertEqual(calculator.input_number, 10)
        self.assertEqual(calculator.result, 0) # Result should still be default value, 0.