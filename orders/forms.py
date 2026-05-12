from django import forms
import re

class OrderForm(forms.Form):
    address = forms.CharField(
        label='Адрес доставки',
        max_length=500,
        widget=forms.Textarea(attrs={'rows': 3, 'placeholder': 'г. Минск, ул. Белорусская, д. 19, кв. 710б'}),
        error_messages={
            'required': 'Пожалуйста, укажите адрес доставки',
            'max_length': 'Адрес не должен превышать 500 символов',
        }
    )
    
    phone = forms.CharField(
        label='Номер телефона',
        max_length=20,
        widget=forms.TextInput(attrs={'placeholder': '+7 (999) 123-45-67'}),
        error_messages={
            'required': 'Пожалуйста, укажите номер телефона',
            'max_length': 'Номер телефона слишком длинный',
        }
    )
    
    comment = forms.CharField(
        label='Комментарий к заказу',
        required=False,
        widget=forms.Textarea(attrs={'rows': 2, 'placeholder': 'Дополнительные пожелания...'})
    )
    
    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        
        cleaned_phone = re.sub(r'[\s\(\)\-]', '', phone)
        
        if cleaned_phone.startswith('+7'):
            cleaned_phone = cleaned_phone[2:]  
        elif cleaned_phone.startswith('8'):
            cleaned_phone = cleaned_phone[1:]  
        elif cleaned_phone.startswith('7'):
            cleaned_phone = cleaned_phone[1:]  
        else:
            raise forms.ValidationError('Номер телефона должен начинаться с +7, 8 или 7')
        
        if not cleaned_phone.isdigit():
            raise forms.ValidationError('Номер телефона может содержать только цифры и символы +, -, (, ), пробел')
        
        if len(cleaned_phone) != 10:
            raise forms.ValidationError(f'Номер телефона должен содержать 10 цифр после кода. Введено {len(cleaned_phone)} цифр.')
        
        formatted_phone = f'+7 ({cleaned_phone[:3]}) {cleaned_phone[3:6]}-{cleaned_phone[6:8]}-{cleaned_phone[8:10]}'
        
        return formatted_phone