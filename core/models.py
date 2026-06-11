from django.db import models
from django.contrib.auth.models import User


class Nodes(models.Model):
    ########

    title = models.CharField(
        verbose_name="",
        max_length=512
    )

    address = models.CharField(
        verbose_name="",
        max_length=512,
        unique=True
    )

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="Администратор точки"
    )

    chat_id = models.BigIntegerField()

    username = models.CharField(
        verbose_name="",
        max_length=1024
    )

    class Meta:
        verbose_name = ""
        verbose_name_plural = ""

    def __str__(self):

        return self.title