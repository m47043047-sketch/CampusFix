from django import forms
from .models import Ticket


class TicketForm(forms.ModelForm):

    class Meta:
        model = Ticket
        fields = [
            'title',
            'description',
            'priority',
            'category'
        ]

    def clean_title(self):
        title = self.cleaned_data.get('title')

        if len(title.strip()) < 5:
            raise forms.ValidationError(
                "Title must contain at least 5 characters."
            )

        return title