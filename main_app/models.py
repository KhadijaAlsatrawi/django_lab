from django.db import models

# Create your models here.
class Genre(models.Model):
    name = models.CharField(max_length=80)
    description = models.TextField()

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'genre'


class Book(models.Model):
    title =  models.CharField(max_length=150)
    description =  models.TextField()
    author = models.CharField(max_length=80)
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, related_name='bokks', null=True)

    def __str__(self):
        return f'{self.title} by {self.author}'

    class Meta:
        db_table = 'book'