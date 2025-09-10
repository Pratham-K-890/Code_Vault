from django import forms
from .models import Snippet

class SnippetForm(forms.ModelForm):
  class Meta:
    model = Snippet
    fields = ['title','code','language','tags','attachment']

  def clean_attachment(self):
        file = self.cleaned_data.get('attachment')
        if file:
            # Example: allow only PDFs and images up to 5MB
            if not file.content_type in ['application/pdf', 'image/jpeg', 'image/png']:
                raise forms.ValidationError("Only PDF or image files are allowed.")
            if file.size > 5*1024*1024:
                raise forms.ValidationError("File size must be <= 5MB.")
        return file  

  def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})  