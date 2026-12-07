from django import forms


class MatchForm(forms.Form):
    game_name = forms.CharField(max_length=30, required=True)

    