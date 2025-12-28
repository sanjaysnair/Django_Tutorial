from django.http import HttpResponse
from django.shortcuts import render
from django.views import View
from rest_framework.permissions import IsAuthenticated

from .models import Book
from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response

from .serializers import BookSerializer


class BookViewSet(viewsets.ModelViewSet):
    serializer_class = BookSerializer
    queryset = Book.objects.all()
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

class Another(View):

    def get(self, request):
        #books = Book.objects.all()
        #book = Book.objects.get(id=1)
        books = Book.objects.filter(is_published=True)
        book_list = ""
        for book in books:
            book_list += book.title + ", "
        return HttpResponse(f'Books list: {book_list}')
def first(request):
    return HttpResponse("First: Hello World")
def second(request):
    books = Book.objects.all()
    return render(request, 'first_temp.html', {'books': books})

