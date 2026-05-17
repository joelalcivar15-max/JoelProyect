from django.shortcuts import render

MI_PERFIL = {
    'mi_nombre': 'Joel Alcivar',
    'profesion': 'Estudiante Ingeniero en Sotfware ',
    'email': 'jalcivar0102@utm.edu.ec',
    'github': 'https://github.com/joelalcivar15-max',
    'youtube': 'https://www.youtube.com/@wweanimee',
    'instagram': 'https://www.instagram.com/joel_alcivar15/',
    'tiktok': 'https://www.tiktok.com/@olivaweb1',
}

def portada(request):
    return render(request, 'core/index.html', MI_PERFIL)

def about(request):
    context = {
        **MI_PERFIL,
        'biografia': 'Nací el 21 de abril de 2001'
                     ' en Manabi. Soy un apasionado desarrollador de software con experiencia en la creación de aplicaciones modernas y soluciones tecnológicas eficientes. Me especializo en el desarrollo con frameworks como Flutter y Django, combinando mi formación técnica con la creación de contenido digital. Mi enfoque se centra en construir herramientas innovadoras que optimicen procesos y brinden experiencias de usuario excepcionales.',
        'biografia_extra': '',
    }
    return render(request, 'core/about.html', context)

def contact(request):
    context = {
        **MI_PERFIL,
        'descripcion_contacto': "Ofrezco mis servicios para la ejecución de diversos trabajos según sus necesidades. Mi prioridad es brindar soluciones eficientes que se alineen perfectamente con los estándares de su requerimiento",
        'telefono': '+593 963633508',
        'honorarios': '2,5$/h',
    }
    return render(request, 'core/contact.html', context)