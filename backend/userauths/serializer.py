from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from userauths.models import Profile, User
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

# টোকেন সিরিয়ালাইজার
class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['full_name'] = user.full_name
        token['email'] = user.email
        token['username'] = user.username
        return token

# রেজিস্ট্রেশন সিরিয়ালাইজার
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ['full_name', 'email', 'phone', 'password', 'password2']

    def validate(self, attrs):
        # পাসওয়ার্ড যাচাই
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "password does not match"})
        return attrs

    def create(self, validated_data):
        # নতুন ইউজার তৈরি
        user = User.objects.create(
            full_name=validated_data['full_name'],
            email=validated_data['email'],
            phone=validated_data['phone'],
        )
        # ইমেইল থেকে ইউজারনেম সেট
        email_user, _ = user.email.split("@")
        user.username = email_user
        user.set_password(validated_data['password'])  # পাসওয়ার্ড সেট
        user.save()  # ইউজার সংরক্ষণ
        return user

# ইউজার সিরিয়ালাইজার
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"

# প্রোফাইল সিরিয়ালাইজার
class ProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = Profile
        fields = "__all__"

    def to_representation(self, instance):
        # JSON ফরম্যাটে ডেটা রিটার্ন
        response = super().to_representation(instance)
        response['user'] = UserSerializer(instance.user).data
        return response
