from django import forms
class FormComentario(forms.Form):


    # Nombre, Contraseña, Horas jugadas, Texto del comentario, Recomendado o no
    # Crear un <input> con un label y una restricción de 100 caracteres
    nombre = forms.CharField(label='Introduce tu nombre', max_length=25)
    # Crear un <input> con type=”email”
    contraseña = forms.CharField(label = 'Introduce tu contraseña', max_length=25)
    horasJugadas = forms.IntegerField(label = 'Introduce la cantidad de horas jugadas')
    textoComentario = forms.CharField(label = 'Introduce tu reseña', max_length=1000)
    recomendado = forms.CharField(label = '¿Recomiendas este juego? (Sí/No)')