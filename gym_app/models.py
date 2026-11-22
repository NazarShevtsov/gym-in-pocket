from django.db import models

class ExerciseCategory(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = "exercise category"
        verbose_name_plural = "exercise categories"


    def __str__(self) -> str:
        return self.name


class Exercise(models.Model):
    name = models.CharField(max_length=255, null=False, blank=False, unique=True)
    image = models.ImageField(null=True, blank=True)
    description = models.CharField()
    exercise_category = models.ForeignKey(ExerciseCategory, on_delete=models.CASCADE)

    def __str__(self) -> str:
        return f"{self.name} {self.exercise_category.name}"
