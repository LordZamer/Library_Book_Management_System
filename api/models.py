from django.db import models
from django.contrib.auth.models import AbstractUser
from datetime import date, timedelta
# Create your models here.
class User(AbstractUser):
    pass

class Author(models.Model):
    name= models.CharField(max_length=50 ,unique=True)
    biography = models.CharField(max_length=255)
    birth_date = models.DateField()

class Category(models.Model):
    class CategoryChoices(models.TextChoices):
        FICTION = "Fiction", "Fiction"
        NON_FICTION = "Non-Fiction", "Non-Fiction"
        MYSTERY = "Mystery", "Mystery"
        THRILLER = "Thriller", "Thriller"
        ROMANCE = "Romance", "Romance"
        SCIENCE_FICTION = "Science Fiction", "Science Fiction"
        FANTASY = "Fantasy", "Fantasy"
        HISTORICAL_FICTION = "Historical Fiction", "Historical Fiction"
        YOUNG_ADULT = "Young Adult", "Young Adult"
        CHILDRENS = "Children's", "Children's"
        BIOGRAPHY = "Biography", "Biography"
        SELF_HELP = "Self-Help", "Self-Help"
        HEALTH = "Health", "Health"
        BUSINESS = "Business", "Business"
        COOKBOOK = "Cookbook", "Cookbook"
        TRAVEL = "Travel", "Travel"
        POETRY = "Poetry", "Poetry"
        ART = "Art", "Art"
        RELIGION = "Religion", "Religion"
        SCIENCE = "Science", "Science"
        TECHNOLOGY = "Technology", "Technology"
        DEFAULT = "Other"
    name = models.CharField(choices=CategoryChoices.choices, default=CategoryChoices.DEFAULT, unique=True)
    description = models.CharField(max_length=255)

class Book(models.Model):
    title= models.CharField(max_length=15)
    isbn = models.CharField(max_length=13, unique=True)
    publication_date= models.DateField()
    available_copies = models.PositiveIntegerField()
    total_copies = models.PositiveIntegerField()
    authors= models.ManyToManyField(Author, related_name='books')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    @property
    def is_avilable(self):
        return self.available_copies > 0

class BorrowRecord(models.Model):
    user= models.ForeignKey(User, on_delete=models.CASCADE) 
    book= models.ForeignKey(Book, on_delete=models.CASCADE)
    borrowed_date= models.DateField(default=date.today())
    due_date= models.DateField(default= (date.today() + timedelta(weeks=2)))
    returned_date = models.DateField(null=True)
    is_returned= models.BooleanField(default=False)