from django.db import models
from django.contrib.auth.models import User

class Calculator(models.Model):
    input_number = models.DecimalField(max_digits=20, decimal_places=10, default=0)
    result = models.DecimalField(max_digits=20, decimal_places=10, default=0)

    def add(self, num):
        self.result = self.input_number + num
        self.save()

    def subtract(self, num):
        self.result = self.input_number - num
        self.save()

    def multiply(self, num):
        self.result = self.input_number * num
        self.save()

    def divide(self, num):
        if num == 0:
            raise ValueError("Cannot divide by zero.")
        self.result = self.input_number / num
        self.save()

    def reset(self):
        self.input_number = 0
        self.result = 0
        self.save()

    def __str__(self):
        return f"Input: {self.input_number}, Result: {self.result}"