from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name="Post", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("title", models.CharField(max_length=150)), ("body", models.TextField(max_length=4000)), ("approved", models.BooleanField(db_index=True, default=False)), ("created_at", models.DateTimeField(auto_now_add=True)), ("author", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))], options={"ordering":["-created_at","-pk"]}),
        migrations.CreateModel(name="Ticket", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("subject", models.CharField(max_length=150)), ("body", models.TextField(max_length=4000)), ("status", models.CharField(choices=[("open","Open"),("in_progress","In progress"),("closed","Closed")], default="open", max_length=20)), ("staff_reply", models.TextField(blank=True,max_length=4000)), ("created_at", models.DateTimeField(auto_now_add=True)), ("owner", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))], options={"ordering":["-created_at","-pk"]}),
        migrations.CreateModel(name="News", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("title", models.CharField(max_length=150)), ("summary", models.CharField(max_length=300)), ("body", models.TextField(max_length=20000)), ("published", models.BooleanField(db_index=True,default=False)), ("created_at", models.DateTimeField(auto_now_add=True))], options={"verbose_name_plural":"news","ordering":["-created_at","-pk"]}),
    ]
