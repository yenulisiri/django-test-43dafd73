from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create(input_number=5)

    def test_get_endpoint(self):
        url = reverse('calculator-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

        url = reverse('calculator-detail', args=[self.calculator.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['input_number'], '5.0000000000')

    def test_get_endpoint_not_found(self):
        url = reverse('calculator-detail', args=[999])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)


    def test_post_endpoint(self):
        url = reverse('calculator-list')
        data = {'input_number': 10}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculator.objects.count(), 2) # Increased by 1
        self.assertEqual(Calculator.objects.get(pk=2).input_number, 10)


    def test_post_endpoint_invalid_data(self):
        url = reverse('calculator-list')
        data = {'input_number': 'abc'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_put_endpoint(self):
        url = reverse('calculator-detail', args=[self.calculator.pk])
        data = {'input_number': 20}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.calculator.refresh_from_db() # Reload from DB
        self.assertEqual(self.calculator.input_number, 20)

    def test_put_endpoint_not_found(self):
        url = reverse('calculator-detail', args=[999])
        data = {'input_number': 20}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_endpoint(self):
        url = reverse('calculator-detail', args=[self.calculator.pk])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculator.objects.count(), 0)

    def test_delete_endpoint_not_found(self):
        url = reverse('calculator-detail', args=[999])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_calculate_operation_add(self):
        url = reverse('calculator-operation', args=[self.calculator.pk, 'add'])
        data = {'number': 3}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], '8.0000000000')
        self.calculator.refresh_from_db()
        self.assertEqual(self.calculator.result, 8)

    def test_calculate_operation_subtract(self):
        url = reverse('calculator-operation', args=[self.calculator.pk, 'subtract'])
        data = {'number': 3}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], '2.0000000000')
        self.calculator.refresh_from_db()
        self.assertEqual(self.calculator.result, 2)


    def test_calculate_operation_multiply(self):
        url = reverse('calculator-operation', args=[self.calculator.pk, 'multiply'])
        data = {'number': 3}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], '15.0000000000')
        self.calculator.refresh_from_db()
        self.assertEqual(self.calculator.result, 15)


    def test_calculate_operation_divide(self):
        url = reverse('calculator-operation', args=[self.calculator.pk, 'divide'])
        data = {'number': 2}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], '2.5000000000')
        self.calculator.refresh_from_db()
        self.assertEqual(self.calculator.result, 2.5)


    def test_calculate_operation_divide_by_zero(self):
        url = reverse('calculator-operation', args=[self.calculator.pk, 'divide'])
        data = {'number': 0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Cannot divide by zero.", str(response.data['error']))

    def test_calculate_operation_invalid_operation(self):
        url = reverse('calculator-operation', args=[self.calculator.pk, 'invalid'])
        data = {'number': 3}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid operation.", str(response.data['error']))

    def test_calculate_operation_no_number(self):
        url = reverse('calculator-operation', args=[self.calculator.pk, 'add'])
        response = self.client.post(url, {}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Number is required for operation.", str(response.data['error']))


    def test_reset_calculator(self):
        self.calculator.result = 10
        self.calculator.save()
        url = reverse('calculator-reset', args=[self.calculator.pk])
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['input_number'], '0.0000000000')
        self.assertEqual(response.data['result'], '0.0000000000')
        self.calculator.refresh_from_db()
        self.assertEqual(self.calculator.input_number, 0)
        self.assertEqual(self.calculator.result, 0)

    def test_reset_calculator_not_found(self):
        url = reverse('calculator-reset', args=[999])
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)