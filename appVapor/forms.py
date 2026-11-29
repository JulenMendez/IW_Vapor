from django import forms
class FormComentario(forms.Form):


    # Nombre, Contraseña, Horas jugadas, Texto del comentario, Recomendado o no
    # Crear un <input> con un label y una restricción de 100 caracteres
    username = forms.CharField(label='Introduce tu usuario', max_length=25, required=True)
    # Crear un <input> con type=”email”
    password = forms.CharField(label = 'Introduce tu contraseña', max_length=25, required=True, widget=forms.PasswordInput)
    hours_played = forms.IntegerField(label = 'Introduce la cantidad de horas jugadas', required=True)
    comment_text = forms.CharField(label = 'Introduce tu reseña', max_length=1000, widget=forms.Textarea, required=True)
    recomended = forms.ChoiceField(label = '¿Recomiendas este juego? (Sí/No)', required=True, choices=[("Sí", "Sí"), ("No", "No")])