from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    summary = models.TextField()
    linkedin = models.URLField(blank=True, null=True)
    github = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name

class Education(models.Model):
    degree = models.CharField(max_length=200)
    institution = models.CharField(max_length=200)
    date_range = models.CharField(max_length=100)
    score = models.CharField(max_length=100)
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.degree

    class Meta:
        ordering = ['order']

class SkillCategory(models.Model):
    name = models.CharField(max_length=100)
    skills = models.TextField(help_text="Comma-separated skills")
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['order']

class Project(models.Model):
    name = models.CharField(max_length=200)
    tagline = models.CharField(max_length=200)
    description = models.TextField()
    date = models.CharField(max_length=100, blank=True, null=True)
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['order']

class Experience(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    date_range = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    link = models.URLField(blank=True, null=True)
    order = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.title} at {self.company}"

    class Meta:
        ordering = ['order']

