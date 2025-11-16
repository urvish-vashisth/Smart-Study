# home/forms.py
from django import forms
from home.models import Note, Library

class LibraryForm(forms.ModelForm):
    class Meta:
        model = Library
        fields = ['name', 'description', 'is_public']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Library name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Optional description'}),
            'is_public': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['library', 'title', 'file']
        widgets = {
            'library': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Note title'}),
            'file': forms.FileInput(attrs={'class': 'form-control'}),
        }
