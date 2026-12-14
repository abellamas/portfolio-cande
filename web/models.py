from django.db import models


class Proyecto(models.Model):
    """Un trabajo del portfolio. Se carga desde el admin; en la página solo se ven los publicados."""
    titulo = models.CharField('título', max_length=120)
    resumen = models.CharField(max_length=250, help_text='Una o dos líneas: se ve en la tarjeta.')
    descripcion = models.TextField('descripción', blank=True)
    tecnologias = models.CharField('tecnologías', max_length=200, blank=True, help_text='Separadas por coma. Ej.: Django, PostgreSQL, Vercel')
    imagen = models.URLField('imagen (URL)', blank=True, help_text='Dirección de una captura (Vercel no guarda archivos subidos).')
    repositorio = models.URLField(blank=True)
    demo = models.URLField('sitio / demo', blank=True)
    destacado = models.BooleanField(default=False)
    publicado = models.BooleanField(default=True)
    orden = models.PositiveIntegerField(default=0, help_text='Los números más chicos van primero.')

    class Meta:
        ordering = ['orden', 'titulo']
        verbose_name_plural = 'proyectos'

    def __str__(self):
        return self.titulo

    @property
    def lista_tecnologias(self):
        return [t.strip() for t in self.tecnologias.split(',') if t.strip()]
