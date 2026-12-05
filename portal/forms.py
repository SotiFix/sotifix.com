from django import forms
from .models import Post, Ticket
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ("title", "body")
class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ("subject", "body")
