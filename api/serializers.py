from rest_framework import serializers
from .models import Author, Book, BorrowRecord, Category
from django.db import IntegrityError
    
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
          model = Category
          fields = ('name','description')
          extra_kwargs = {
            'name': {'validators': []}  # Disable automatic unique validator
        }
    
    def create(self, validated_data):
        try:
            return super().create(validated_data)
        except IntegrityError:
            raise serializers.ValidationError({
                "name": "Category with this name already exists."
            })

class AuthorSerializer(serializers.ModelSerializer):
     book_count = serializers.SerializerMethodField(method_name='bookCount')

     def bookCount(self, object):
          books = object.books.all()
          return len(books)

     class Meta:
          model = Author
          fields = ('name','biography','birth_date', 'book_count')
          extra_kwargs = {
            'name': {'validators': []}  # Disable automatic unique validator
        }
    
     def create(self, validated_data):
        try:
            return super().create(validated_data)
        except IntegrityError:
            raise serializers.ValidationError({
                "name": "Author with this name already exists."
            })

class CreateBookSerializer(serializers.ModelSerializer):
    category = CategorySerializer()
    authors = AuthorSerializer(many=True)
    class Meta:
        model = Book
        fields = (
            'title', 'publication_date', 'available_copies', 'total_copies', 'authors', 'category', 'is_avilable', 'isbn'
        )
        


    def create(self, validated_data):
        category_data = validated_data.pop('category')
        authors_data = validated_data.pop('authors')
        category, created = Category.objects.get_or_create(
                                    name=category_data['name'],
                                    defaults=category_data
                                )
        book = Book.objects.create(category=category, **validated_data)
        for author_data in authors_data:
            author, created =  Author.objects.get_or_create(
                                    name=author_data['name'],
                                    defaults=author_data
                                )
            book.authors.add(author)
        return book

    def validate_available_copies(self, value):
            if value < 0:
                 raise serializers.ValidationError(
                      "available_copies must be >= 0"
                )
            return value
    def validate_total_copies(self, value):
            if value < 0:
                 raise serializers.ValidationError(
                      "total_copies must be >= 0"
                )
            return value

class BookSerializer(serializers.ModelSerializer):
    genre = serializers.CharField(source='category.name')
    authors = serializers.SlugRelatedField(
        many=True,
        read_only=True,
        slug_field='name'
    )
    class Meta:
        model = Book
        fields = (
            'title', 'genre', 'is_avilable', 'authors'
        )
    def validate_available_copies(self, value):
            if value < 0:
                 raise serializers.ValidationError(
                      "available_copies must be >= 0"
                )
            return value
    def validate_total_copies(self, value):
            if value < 0:
                 raise serializers.ValidationError(
                      "total_copies must be >= 0"
                )
            return value

class SingleBookSerializer(serializers.ModelSerializer):
    genre = serializers.CharField(source='category.name')
    authors = AuthorSerializer(many=True, read_only=True)
    class Meta:
        model = Book
        fields = (
            'title', 'publication_date', 'available_copies', 'total_copies', 'authors', 'genre', 'is_avilable', 'isbn'
        )
    def validate_available_copies(self, value):
            if value < 0:
                 raise serializers.ValidationError(
                      "available_copies must be >= 0"
                )
            return value
    def validate_total_copies(self, value):
            if value < 0:
                 raise serializers.ValidationError(
                      "total_copies must be >= 0"
                )
            return value
    
class CreateBorrowRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = BorrowRecord
        fields = (
            'book',
        )
    def create(self, validated_data):
        book = validated_data.get('book')
        record = BorrowRecord.objects.get(user=validated_data.get('user'),book=book)
        if record:
             raise serializers.ValidationError({
                "you already borrowd this book"
            })
        book.available_copies -= 1
        book.save()
        return super().create(validated_data)

class UpdateBorrowRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = BorrowRecord
        fields = (
            'returned_date', 'is_returned'
        )
    def update(self, instance, validated_data):
        book = validated_data.get('book')
        book.available_copies += 1
        book.save()
        return super().update(instance, validated_data)

class ListBorrowRecordSerializer(serializers.ModelSerializer):
    book = serializers.CharField(source='book.title')
    class Meta:
        model = BorrowRecord
        fields = (
            'book','borrowed_date','due_date',
        )

class ListOverdueSerializer(serializers.ModelSerializer):
    book = serializers.CharField(source='book.title')
    user = serializers.CharField(source='user.username')
    class Meta:
        model = BorrowRecord
        fields = (
            'user', 'book','borrowed_date','due_date',
        )

class AnalyticsSerializer(serializers.Serializer):
    books = ListBorrowRecordSerializer(many=True)
    count = serializers.IntegerField()
     