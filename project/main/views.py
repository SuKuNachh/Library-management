from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from . helpers import is_valid_phone_number
from django.views.decorators.http import require_http_methods
from . import models
from .models import Book
      
         

@login_required
def book_view(request):
    if request.method=="POST":
       form_data = request.POST
       name = form_data['name']
       author = form_data['author']
       class_ = form_data['class']
       stock = form_data['stock']
       category = form_data['category']
       description = form_data['description']

       book = Book()
       book.name = name
       book.author = author
       book.c_class = class_
       book.stock = stock
       book.category = category
       book.description= description
       book.save()

       messages.success(request,'Book added successfully')
       return redirect('main:book_view')
    
    categories = Book.get_categories()
    book = Book.objects.all()
    context = {
       'categories' : categories,
       'book' : book,
    }
    return render(request, 'main/book.html',context)  


@login_required
def book_update(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if request.method == "POST":
        form_data = request.POST
        book.name = form_data.get('name')
        book.author = form_data.get('author')
        book.c_class = form_data.get('class')
        book.stock = form_data.get('stock')
        book.category = form_data.get('category')
        book.description = form_data.get('description')
        book.save()

        messages.success(request, 'Book updated successfully.')
        return redirect('main:book_view') 
    categories = Book.get_categories()
    books = Book.objects.all()
    context = {
       'categories' : categories,
       'books' : book,
    }
    return render(request, 'main/book.html',context)  



@require_http_methods("POST")
@login_required
def profile_pic_upload(request):
      request.method == "POST"
      image= request.FILES.get('profile_img')

      if image:
        try:
         profile = models.Profile.objects.get(user=request.user)
        except models.Profile.DoesNotExist:
         profile = models.Profile.objects.create(user=request.user)

        if profile:
            profile.image = image
            profile.save()
            messages.success(request,'profile picture updated successfully')
            return redirect('main:profile',permanent=True)
        else:
            messages.error(request,'Error updating profile pic')
            return redirect('main:profile',permanent=True)
      else:
         messages.error(request,'image not found')
         return redirect('main:profile', permanent=True)


@login_required
def profile_view(request):
 if request.method=="POST":
    first_name = request.POST['first_name']
    last_name = request.POST['last_name']
    mobile_number = request.POST['mobile_number']

    if not is_valid_phone_number(mobile_number):
        messages.error(request,'please enter a valid phone number')
        return redirect('main:profile')
    
    if (request.user.first_name == "" or request.user.last_name == ""):
      if len(first_name)<2 or len(last_name) <2:
        messages.error(request,'first and last names must be at least 2 character long')
        return redirect('main:profile',permanent=True)
    user = request.user
    user.first_name = first_name if first_name!="" else user.first_name
    user.last_name = last_name if last_name!="" else user.last_name
    user.save()

    try:
     profile = models.Profile.objects.get(user=user)
     profile.mobile_number = mobile_number
     profile.save()
        
    except models.Profile.DoesNotExist:
     models.Profile.objects.create(
        user=user,
        mobile_number=mobile_number
    )
    messages.success(request,'profile updated successfully')
    return redirect('main:profile',permanent=True)

 return render(request,'main/profile.html')

@login_required
def dashboard(request):
    return render(request, 'main/dashboard.html')



def login_view(request):

    if request.method == "POST":
        data = request.POST
        username = data['username']
        password = data['password']

        #user = User.objects.filter(username=username).first()
        user = authenticate(request, username=username, password=password)

        if user:
            #if user.check_password(password):
            login(request, user)
            return redirect('main:dashboard')
        
        
        else:
            messages.error(request,'invalid user')    
            return redirect('main:login')    


    return render(request, 'main/login.html')



def signup_view(request):
    # Initialize context at the start
    context = {
        'old_data': {}
    }

    if request.method == "POST":
        data = request.POST
        username = data['username']

        # user validation
        try:
            User.objects.get(username=username)
            messages.error(request, f'User with {username} already exists')
            context['old_data'] = data
            return render(request, 'main/signup.html', context)
            
        except User.DoesNotExist:
            # Validate username length
            if len(username) < 6:
                messages.error(request, 'Username must be greater than 6 characters')
                context['old_data'] = data
                return render(request, 'main/signup.html', context)
                
            # Validate password length
            if len(data['password']) < 6:
                messages.error(request, 'Password must be greater than 6 characters')
                context['old_data'] = data
                return render(request, 'main/signup.html', context)
                
            # Validate password match
            if data['password'] != data['confirm_password']:
                messages.error(request, 'Passwords do not match')
                context['old_data'] = data
                return render(request, 'main/signup.html', context)
                
            # If all validations pass, create user
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password']
            )
            messages.success(request, f'Account with {username} is created successfully')
            return redirect('main:login')

    # GET request
    return render(request, 'main/signup.html', context)

def logout_view(request):
    logout(request)
    return redirect('main:login')