from django.shortcuts import render
from .models import Book, Customer, Order


def home(request):
    books = Book.objects.all()
    customers = Customer.objects.all()
    orders = Order.objects.all()

    return render(
        request,
        'books/home.html',
        {
            'books': books,
            'customers': customers,
            'orders': orders
        }
    )