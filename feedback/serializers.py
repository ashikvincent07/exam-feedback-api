from rest_framework import serializers

from django.contrib.auth.models import User

from feedback.models import Feedback



class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User
        fields = ['username', 'email', 'password']
        extra_kwargs = {'password':{'write_only':True}}

    

class FeedbackSerializer(serializers.ModelSerializer):

    class Meta:

        model = Feedback
        fields = "__all__"
        read_only_fields = ['owner']

