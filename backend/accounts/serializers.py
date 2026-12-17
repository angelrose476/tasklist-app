
from django.contrib.auth import get_user_model, password_validation
from rest_framework import serializers

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    """
    Checks the registration form and creates the user
    with a hashed password.
    """

    email = serializers.EmailField(required=True)

    password = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}
    )

    password2 = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}
    )

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'password',
            'password2',
        ]

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                'An account with this email already exists.'
            )

        return value

    def validate_password(self, value):
        # Runs Django's password rules.
        password_validation.validate_password(value)
        return value

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({
                'password2': 'Passwords do not match.'
            })

        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')

        # create_user() hashes the password.
        # Never save a raw password.
        return User.objects.create_user(**validated_data)


class UserSerializer(serializers.ModelSerializer):
    """
    The safe public information about a user (no password).
    """

    full_name = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'full_name',
        ]

    def get_full_name(self, obj):
        return obj.get_full_name() or obj.username
