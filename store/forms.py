from django import forms
from django.core.mail import send_mail
from .models import Car, CarConfiguration  # Убедитесь, что у вас CarConfiguration вместо Configuration

class OrderForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        label='Ваше имя',
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )
    phone = forms.CharField(
        max_length=20,
        label='Телефон',
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    address = forms.CharField(
        label='Адрес доставки',
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3})
    )

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        # Простая валидация номера телефона
        if not phone.isdigit():
            raise forms.ValidationError("Номер телефона должен содержать только цифры")
        return phone


def send_order_confirmation(email, order_id):
    send_mail(
        'Ваш заказ принят!',
        f'Спасибо за заказ! Номер вашего заказа: {order_id}\n\nС уважением,\nКоманда CarShop',
        'noreply@car-shop.ru',  # Замените на ваш реальный email
        [email],
        fail_silently=False,
    )


class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ['name', 'price', 'description', 'image']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'name': 'Модель автомобиля',
            'price': 'Цена (руб)',
            'description': 'Описание',
            'image': 'Изображение',
        }

    def clean_price(self):
        price = self.cleaned_data['price']
        if price <= 0:
            raise forms.ValidationError("Цена должна быть положительной")
        return price


class CarConfigurationForm(forms.ModelForm):
    class Meta:
        model = CarConfiguration
        fields = ['car', 'name', 'additional_price']
        widgets = {
            'car': forms.Select(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'additional_price': forms.NumberInput(attrs={'class': 'form-control'}),
        }