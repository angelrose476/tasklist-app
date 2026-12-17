from django.contrib.auth import get_user_model, password_validation
from rest_framework import serializers

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(
        write_only=True,
        style={"input_type": "password"},
        trim_whitespace=False
    )
    password2 = serializers.CharField(
        write_only=True,
        style={"input_type": "password"},
        trim_whitespace=False
    )

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "password",
            "password2",
        ]

    # Validate email
    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("An account with this email already exists.")
        return value
    # Validate password
    def validate_password(self, value):
        password_validation.validate_password(value)
        return value
    # Check if passwords match
    def validate(self, attrs):
        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError({"password2": "Passwords do not match."})
        return attrs
    # Create user
    def create(self, validated_data):
        validated_data.pop("password2")
        password = validated_data.pop("password")
        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        return user


# --------------------------------------------------
# USER SERIALIZER
# --------------------------------------------------

class UserSerializer(serializers.ModelSerializer):
    """
    Returns safe public information about the user.
    Does not expose the user's password.
    """

    full_name = serializers.SerializerMethodField()

    class Meta:
        model = User

        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "full_name",
        ]

        read_only_fields = fields

    def get_full_name(self, obj):

        return obj.get_full_name() or obj.username
