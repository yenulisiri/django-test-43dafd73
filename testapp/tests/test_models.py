from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

        self.calculator = Calculator.objects.create(input_number=5)

    def test_model_creation(self):
        calculator = Calculator.objects.create(input_number=10)
        self.assertEqual(calculator.input_number, 10)
        self.assertEqual(calculator.result, 0)

    def test_model_methods(self):
        self.calculator.add(3)
        self.assertEqual(self.calculator.result, 8)

        self.calculator.input_number = 10
        self.calculator.subtract(3)
        self.assertEqual(self.calculator.result, 7)

        self.calculator.input_number = 5
        self.calculator.multiply(3)
        self.assertEqual(self.calculator.result, 15)

        self.calculator.input_number = 10
        self.calculator.divide(2)
        self.assertEqual(self.calculator.result, 5)

        self.calculator.input_number = 10
        self.calculator.result = 5
        self.calculator.reset()
        self.assertEqual(self.calculator.input_number, 0)
        self.assertEqual(self.calculator.result, 0)

    def test_divide_by_zero(self):
        self.calculator.input_number = 10
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

    def test_str_representation(self):
        self.calculator.input_number = 5
        self.calculator.result = 8
        self.assertEqual(str(self.calculator), "Input: 5.0000000000, Result: 8.0000000000")