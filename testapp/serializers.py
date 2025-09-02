from rest_framework import serializers
from .models import Calculator
from django.contrib.auth.models import User

class CalculatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculator
        fields = ['id', 'input_number', 'result']
        read_only_fields = ['result']

    def validate(self, data):
        """
        Check that the input_number is valid.
        """
        if not isinstance(data.get('input_number'), (int, float, str)):
            raise serializers.ValidationError("Input must be a number or a string representing a number")
        try:
            float(data.get('input_number'))
        except ValueError:
            raise serializers.ValidationError("Input must be a valid number")

        return data