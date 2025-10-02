from django.core.exceptions import ValidationError
import re

def phone_validator(value):
    if not bool(re.fullmatch(r'09[0-9]{9}', value)):
        raise ValidationError(
            'please enter a valid phone number'
        )