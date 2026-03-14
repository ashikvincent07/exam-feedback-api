from django.shortcuts import render, get_list_or_404, get_object_or_404
from django.contrib.auth.models import User

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication, permissions

from feedback.models import Feedback
from feedback.serializers import UserSerializer, FeedbackSerializer


class UserRegisterView(APIView):

    permission_classes = [permissions.AllowAny]

    def post(self, request, *args, **kwargs):

        serializer_instance = UserSerializer(data=request.data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            User.objects.create_user(**cleaned_data)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        


class FeedbackCreateListView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]


    def post(self, request, *args, **kwargs):

        serializer_instance = FeedbackSerializer(data=request.data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            Feedback.objects.create(**cleaned_data, owner=request.user)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        

    def get(self, request, *args, **kwargs):

        qs = get_list_or_404(Feedback, owner=request.user)

        serializer_instance = FeedbackSerializer(qs, many=True)

        return Response(data=serializer_instance.data)
    


class FeedbackRetrieveUpdateDeleteView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]


    def get(self, request, *args, **kwargs):

        feedback_object = get_object_or_404(Feedback, id=kwargs.get("pk"))

        serializer_instance = FeedbackSerializer(feedback_object)

        return Response(data=serializer_instance.data)



    def put(self, request, *args, **kwargs):

        feedback_object = Feedback.objects.filter(id=kwargs.get("pk"))

        serializer_instance = FeedbackSerializer(data=request.data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            feedback_object.update(**cleaned_data)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        
    

    def delete(self, request, *args, **kwargs):

        feedback_object = get_object_or_404(Feedback, id=kwargs.get("pk"))

        feedback_object.delete()

        return Response(data={"message":"deleted"})





            