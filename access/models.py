from django.db import models

class Role(models.Model):
    name = models.CharField(max_length=50)

class AccessRule(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)

    read_permission = models.BooleanField(default=False)
    create_permission = models.BooleanField(default=False)
    update_permission = models.BooleanField(default=False)
    delete_permission = models.BooleanField(default=False)
