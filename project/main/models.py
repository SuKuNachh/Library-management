from django.db import models
from django.contrib.auth.models import User
import datetime

# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    image = models.ImageField(upload_to='profile_pics', blank=True, null=True)
    is_librarian = models.BooleanField(default=False)
    mobile_number = models.IntegerField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username
    
class Book(models.Model):
    name = models.CharField(max_length=50)
    author = models.CharField(max_length=50)
    c_class = models.CharField(max_length=50)
    stock = models.IntegerField()

    category_choices=[
        ('Information Technology','Information Technology'),
        ('Science','Science'),
        ('Management','Management'),
        ('Economy','Economy'),
        ('Literature','Literature'),
        ('Engineer','Engineer'),
    ]

    category = models.CharField(max_length=50, choices=category_choices)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name + ' by ' + self.author
    @classmethod
    def get_categories(cls):
        return [category for category, _ in cls.category_choices]


class Book_ISBN(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.book.name + '| ISBN: ' + self.id

class Checkout(models.Model):
    user = models.ForeignKey(User, on_delete=models.DO_NOTHING, null=True, related_name='checkouts')
    book_isbn = models.ForeignKey(Book_ISBN, on_delete=models.DO_NOTHING, null=True, related_name='checkouts')
    issued_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, related_name='checkouts_done', null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expiry_date = models.DateTimeField()

    def set_expiry_date(self):
        self.expiry_date = self.created_at + datetime.timedelta(days=60)

    def set_issued_by(self, user):
        self.issued_by = user


    def __str__(self):
        return self.book.name + ' _ ' + self.user.username

    def save(self, *args, **kwargs):
        self.set_expiry_date()
        #zself.ser_issued_by()

        super(Checkout, self).save(*args, **kwargs)