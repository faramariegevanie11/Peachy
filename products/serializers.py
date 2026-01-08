from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    author = serializers.PrimaryKeyRelatedField(read_only=True)
    author_name = serializers.CharField(source='author.username', read_only=True)
    total_likes = serializers.IntegerField(source='likes.count', read_only=True)
    images = serializers.ListField(
        child=serializers.URLField(),
        required=False,
        allow_empty=True
    )
    tags = serializers.JSONField(
        required=False,
        allow_null=True
    )
    
    class Meta:
        model = Product
        fields = (
            'id',
            'title',
            'images',
            'price',
            # 'description',
            'tags',
            'author',
            'author_name',
            'likes',
            'total_likes',
            'adresse',
            'created_at',
            'updated_at'
        )
        read_only_fields = (
            'id',
            'author',
            'author_name',
            'likes',
            'total_likes',
            'created_at',
            'updated_at'
        )
    
    def validate_images(self, value):
        """Valide la liste d'URLs d'images"""
        if value and len(value) > 10:
            raise serializers.ValidationError("Maximum 10 images autorisées")
        return value
    
    



class ProductSerializerDetail(serializers.ModelSerializer):
    author = serializers.PrimaryKeyRelatedField(read_only=True)
    author_name = serializers.CharField(source='author.username', read_only=True)
    total_likes = serializers.IntegerField(source='likes.count', read_only=True)
    images = serializers.ListField(
        child=serializers.URLField(),
        required=False,
        allow_empty=True
    )
    tags = serializers.JSONField(
        required=False,
        allow_null=True
    )


    class Meta:
        model = Product
        fields = (
            'id',
            'title',
            'images',
            'price',
            # 'description',
            'author',
            'author_name',
            'likes',
            'total_likes',
            'adresse',
            'tags',
            'created_at',
            'updated_at',
        )
        read_only_fields = (
            'id',
            'author',
            'author_name',
            'likes',
            'total_likes',
            'created_at',
            'updated_at',
        )



    def validate_images(self, value):
        if value and len(value) > 10:
            raise serializers.ValidationError("Maximum 10 images autorisées")
        return value

    


#  Serializer simplifié pour les suggestions (pour éviter de renvoyer trop d'infos)
class ProductSuggestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ('id', 'title', 'images', 'price')

