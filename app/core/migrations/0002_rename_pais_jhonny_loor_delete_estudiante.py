# 0002_rename_pais_jhonny_loor_delete_estudiantes.py

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0001_initial'),
    ]

    operations = [
        # Renombrar modelo Pais a Rayo
        migrations.RenameModel(
            old_name='Pais',
            new_name='Rayo',
        ),
        # Crear nuevo modelo Jerson
        migrations.CreateModel(
            name='Jerson',
            fields=[
                ('id', models.BigAutoField(
                    auto_created=True,
                    primary_key=True,
                    serialize=False,
                    verbose_name='ID'
                )),
                ('nombre', models.CharField(max_length=100)),
                ('email', models.EmailField(max_length=254, unique=True)),
                ('direccion', models.CharField(max_length=200)),
                ('fecha_registro', models.DateTimeField(auto_now_add=True)),
                ('fecha_modificacion', models.DateTimeField(auto_now=True)),
                ('pais', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    to='core.rayo'  # Django lo registra en minúsculas
                )),
            ],
        ),
        # Eliminar modelo Estudiante
        migrations.DeleteModel(
            name='Estudiante',
        ),
    ]
