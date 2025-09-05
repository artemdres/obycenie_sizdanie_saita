from django import forms
from  test_sait.models import Rabotniki, Book, Event




class Dobavlenir_rabotnika_form(forms.ModelForm):
   class Meta: 
        model=Rabotniki
        fields=["ima", "vozrast", "dolznost", "zarplata" ]
        
        
class Dobavlenir_knigi_form(forms.ModelForm):
   class Meta: 
        model=Book
        fields=["nazvanie_book", "avtor", "stranic", "stoimost" ]


class Dobavlenie_event_from(forms.ModelForm):
   class Meta:
      model=Event
      fields=["nazvanie", "data", "opesanie", "stimost"]