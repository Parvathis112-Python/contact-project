from django import forms

def check_for_m(value):
    if value.lower()[0]=='m':
        raise forms.ValidationError('name is stratwith m')
    
g=[('MALE','male'),['FEMALE','female']]
   
class ContacForm(forms.Form):
    name=forms.CharField(validators=[check_for_m])
    age=forms.IntegerField()
    email=forms.EmailField(validators=[check_for_m])
    address=forms.CharField(widget=forms.Textarea(attrs={'cols':4,'rows':3}))
    #DOB=forms.DateField()
    #gender=forms.ChoiceField(choices=g,widget=forms.RadioSelect)
    #password=forms.CharField(widget=forms.PasswordInput)
    courses=forms.MultipleChoiceField(choices=[['python','python'],('html','html'),['sql','sql'],('django','django')])
