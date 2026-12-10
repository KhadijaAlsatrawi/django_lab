from django.shortcuts import render, redirect
from .models import Book, Genre
from .form import BookForm, GenreForm
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin


from django.contrib.auth.forms import UserCreationForm


class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login/"  # or your home


# Create your views here.
def homepage(request):
    return render(request, 'homepage.html')

def book_list(request):
    books = Book.objects.all()
    return render(request, 'books/book_list.html', {'books': books})

def book_details(request, id):
    book = Book.objects.get(id=id)
    return render(request, 'books/book_details.html', {'book': book})

@login_required
def create_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save()
            return redirect('/books')

    form = BookForm()
    return render(request, 'books/book_form.html', {'form': form})

@login_required
def update_book(request, id):
    book = Book.objects.get(id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            book = form.save()
            return redirect('/books')

    form = BookForm(instance=book)
    return render(request, 'books/book_form.html', {'form': form})

@login_required
def delete_book(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('/books')


class GenreCreateView(LoginRequiredMixin, CreateView):
    model = Genre
    template_name = 'genres/genre_form.html'
    form_class = GenreForm
    success_url = '/genres/'

class GenreListView(ListView):
    model = Genre
    template_name = 'genres/genre_list.html'
    context_object_name = 'genres'

class GenreDetailsView(DetailView):
    model = Genre
    template_name = 'genres/genre_details.html'
    pk_url_kwarg = 'id'
    context_object_name = 'genre'

class GenreUpdateView(LoginRequiredMixin, UpdateView):
    model = Genre
    template_name = 'genres/genre_form.html'
    form_class = GenreForm
    pk_url_kwarg = 'id'
    success_url = '/genres/'    


class GenreDeleteView(LoginRequiredMixin, DeleteView):
    model = Genre
    pk_url_kwarg = 'id'
    success_url = '/genres/'