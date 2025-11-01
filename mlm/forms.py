from django import forms
from django.contrib.auth import get_user_model

User = get_user_model()

TIERS = (
    ('1999', '1999'),
    ('2999', '2999'),
    ('5999', '5999'),
)

class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    referral_code = forms.CharField(required=False)
    tier = forms.ChoiceField(choices=TIERS)

    class Meta:
        model = User
        fields = ('username', 'first_name', 'email', 'phone', 'password', 'referral_code', 'tier')

    def clean_referral_code(self):
        code = self.cleaned_data.get('referral_code')
        if not code:
            return code
        if not User.objects.filter(referral_code=code).exists():
            raise forms.ValidationError('Invalid referral code')
        return code
