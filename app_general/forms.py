from django import forms

from app_general.models import Sponsor


class SponsorForm(forms.ModelForm):
    def clean(self):
        cleaned_data = super().clean()
        name = cleaned_data.get('name')
        
        # หากอยู่หน้า 'แก้ไข' (change page)
        if self.instance.pk:
            pass
        # หากอยู่หน้า 'เพิ่ม' (add page)
        else:
            if name:
                exist = Sponsor.objects.filter(name__iexact=name.strip()).exists()
                if exist:
                    self.add_error('name', 'มีผู้สนับสนุนชื่อนี้แล้วไม่สามารถเพิ่มได้')

        return cleaned_data