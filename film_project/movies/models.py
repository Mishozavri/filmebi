from django.db import models

class IMDBRating(models.Model):
    score = models.FloatField()

    def __str__(self):
        return f"Rating: {self.score}"

class Director(models.Model):
    name = models.CharField(max_length=100)
    birth_date = models.DateField()

    def __str__(self):
        return self.name

class Actor(models.Model):
    name = models.CharField(max_length=100)
    birth_date = models.DateField()

    def __str__(self):
        return self.name

class Genre(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Studio(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField(max_length=100)
    release_year = models.IntegerField()
    director = models.ForeignKey(Director, on_delete=models.CASCADE, related_name="movies")
    imdb_rating = models.OneToOneField(IMDBRating, on_delete=models.CASCADE, related_name="movie")
    actors = models.ManyToManyField(Actor, related_name="movies")
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, null=True, related_name="movies")
    studio = models.ForeignKey(Studio, on_delete=models.SET_NULL, null=True, related_name="movies")

    def __str__(self):
        return self.title