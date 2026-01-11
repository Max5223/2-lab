from django import forms

class TravelPlanForm(forms.Form):
    DESTINATION_CHOICES = [
        ('paris', 'Париж, Франция'),
        ('tokyo', 'Токио, Япония'),
        ('newyork', 'Нью-Йорк, США'),
        ('bali', 'Бали, Индонезия'),
        ('rome', 'Рим, Италия'),
        ('dubai', 'Дубай, ОАЭ'),
    ]
    
    TRAVEL_TYPE_CHOICES = [
        ('relax', 'Отдых на пляже'),
        ('adventure', 'Приключения'),
        ('cultural', 'Культурный туризм'),
        ('business', 'Бизнес-поездка'),
        ('family', 'Семейный отдых'),
    ]
    
    name = forms.CharField(
        label='Ваше имя',
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите ваше имя'})
    )
    
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@mail.com'})
    )
    
    destination = forms.ChoiceField(
        label='Пункт назначения',
        choices=DESTINATION_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    travel_type = forms.ChoiceField(
        label='Тип путешествия',
        choices=TRAVEL_TYPE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    start_date = forms.DateField(
        label='Дата начала',
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )
    
    end_date = forms.DateField(
        label='Дата окончания',
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )
    
    budget = forms.IntegerField(
        label='Бюджет ($)',
        min_value=100,
        max_value=100000,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '1000'})
    )
    
    notes = forms.CharField(
        label='Дополнительные пожелания',
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Особые требования, предпочтения...'})
    )