from django import forms

class HousePriceForm(forms.Form):
    Area = forms.IntegerField(
        label='متراژ',
        min_value=1,
        max_value=500
    )
    Room = forms.IntegerField(
        label='تعداد اتاق',
        min_value=0
    )

    Parking = forms.ChoiceField(
        label='پارکینگ',
        choices=[(1, 'دارد'), (0, 'ندارد')]
    )
    Warehouse = forms.ChoiceField(
        label='انباری',
        choices=[(1, 'دارد'), (0, 'ندارد')]
    )
    Elevator = forms.ChoiceField(
        label='آسانسور',
        choices=[(1, 'دارد'), (0, 'ندارد')]
    )

    Address = forms.CharField(
        label='محله',
        max_length=100
    )
