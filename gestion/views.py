from django.shortcuts import render, get_object_or_404
from .models import Libro

def lista_libros(request):
    libros = Libro.objects.all()
    return render(request, 'gestion/lista_libros.html', {'libros': libros})

def detalle_libro(request, libro_id):
    libro = get_object_or_404(Libro, id=libro_id)

    # Recuperar lista de libros vistos de la sesión
    libros_vistos = request.session.get('libros_vistos', [])

    # Agregar este libro si no está ya en la lista
    if libro.id not in libros_vistos:
        libros_vistos.append(libro.id)

    # Guardar en la sesión
    request.session['libros_vistos'] = libros_vistos

    return render(request, 'gestion/detalle_libro.html', {
        'libro': libro,
        'libros_vistos': Libro.objects.filter(id__in=libros_vistos)
    })
