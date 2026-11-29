from django import forms
class FormComentario(forms.Form):


    # Nombre, Contraseña, Horas jugadas, Texto del comentario, Recomendado o no
    # Crear un <input> con un label y una restricción de 100 caracteres
    username = forms.CharField(label='Introduce tu usuario', max_length=25)
    # Crear un <input> con type=”email”
    password = forms.CharField(label = 'Introduce tu contraseña', max_length=25)
    hours_played = forms.IntegerField(label = 'Introduce la cantidad de horas jugadas')
    comment_text = forms.CharField(label = 'Introduce tu reseña', max_length=1000)
    recomended = forms.CharField(label = '¿Recomiendas este juego? (Sí/No)')