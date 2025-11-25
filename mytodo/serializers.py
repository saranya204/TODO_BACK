from .models import Vegetable
from .models import Loginpage,Signuppage
from rest_framework import serializers

class UserSerializer(serializers.ModelSerializer):
    Product_image = serializers.ImageField(max_length=None, allow_empty_file=False, allow_null=True, required=False)
    class Meta:
        model=Vegetable
        fields='__all__'
    def get_Product_image(self, obj):
        request = self.context.get('request')
        if obj.Product_image:
            return request.build_absolute_uri(obj.Product_image.url)
        return None

class RegSerializer(serializers.ModelSerializer):
    class Meta:
        model=Loginpage
        fields='__all__'

class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Signuppage
        fields = "__all__"