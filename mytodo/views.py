from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Vegetable
from django.db.models import Q  
from .serializers import UserSerializer,RegSerializer,SignupSerializer
from django.core.mail import send_mail
from django.conf import settings
from .models import Loginpage,Signuppage
import random
# Create your views here.

# loginpage
@api_view(['GET']) #method type
def getlogin_user(request):
    users=Loginpage.objects.all()
    serializer=RegSerializer(users,many=True)
    return Response(serializer.data)


@api_view(['POST'])
def createlogin_user(request):
    frontend_email=request.data.get('email')
    frontend_name=request.data.get('name')
    try:
       #check if user exists in database
     logindata=Loginpage.objects.get(name=frontend_name,email=frontend_email)
     otp=''
     for i in range(6):
        digit=random.randint(0,9)
        otp+=str(digit)

    # serializer=RegSerializer(data=request.data)
    # if serializer.is_valid():
    # send mail to the user
        subject="Welcome to Alo Infotech – You're In!"
        message=f"Hi {frontend_name},Thanks for subscribing to Alo Infotech news_letter!{otp}"
        recipient_list=[frontend_email]
        send_mail(subject,message,settings.EMAIL_HOST_USER,recipient_list,fail_silently=True)
        # serializer.save()
        return Response({'message': 'user found. OTP send succesfully', 'user':{'name':frontend_name,'email':frontend_email}})
    except Loginpage.DoesNotExist:
       return Response({'message': 'user not found. please signup first'},status=status.HTTP_404_NOT_FOUND)

@api_view(['PUT'])
def updatelogin_user(request,pk):
   product=Loginpage.objects.get(pk=pk)
   serializer=RegSerializer(product,data=request.data)
   if serializer.is_valid():
      serializer.save()
      return Response({'message': 'user updated', "user": serializer.data},status=status.HTTP_201_CREATED)
   return Response(serializer.error_messages,status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def deletelogin_user(request,pk):
   product=Loginpage.objects.get(pk=pk)
   product.delete()
   return Response(status=status.HTTP_204_NO_CONTENT)

#signuppage

@api_view(['POST'])
def signup_user(request):
    password = request.data.get('password')
    confirm_password = request.data.get('confirmpassword')
    if password!=confirm_password:
       return Response({"error": "Passwords do not match"}, status=status.HTTP_400_BAD_REQUEST)
    serializer=SignupSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Signup successful", "data": serializer.data}, status=200)
    return Response(serializer.error_messages,status=status.HTTP_400_BAD_REQUEST)

# vegetable 
@api_view(['GET'])
def get_user(request):
    search = request.GET.get('search', '') 
     # get ?search=value from URL
    if search:
        veg = Vegetable.objects.filter(
            Q(name__icontains=search) 
        )
    else:
     veg=Vegetable.objects.all()
    serializer=UserSerializer(veg,many=True,context={'request':request})
    return Response(serializer.data)


@api_view(['POST'])
def create_user(request):
    email=request.data.get('email')
    name=request.data.get('name')
    otp=''
    for i in range(6):
        digit=random.randint(0,9)
        otp+=str(digit)

    serializer=UserSerializer(data=request.data,context={'request':request})
    if serializer.is_valid():
        subject="Welcome to Alo Infotech – You're In!"
        message=f"Hi {name},Thanks for subscribing to Alo Infotech news_letter!{otp}"
        recipient_list=[email]
        send_mail(subject,message,settings.EMAIL_HOST_USER,recipient_list,fail_silently=True)
        serializer.save()
        return Response({'message': 'Contact created', 'Contact': serializer.data},status=status.HTTP_201_CREATED)
    return Response(serializer.error_messages,status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def update_user(request,pk):
   product=Vegetable.objects.get(pk=pk)
   serializer=UserSerializer(product,data=request.data)
   if serializer.is_valid():
    serializer.save() 
    return Response({'message': 'user updated', 'user': serializer.data},status=status.HTTP_201_CREATED)
   return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
@api_view(['DELETE'])
def delete_user(request,pk):
   product=Vegetable.objects.get(pk=pk)
   product.delete()
   return Response(status=status.HTTP_204_NO_CONTENT) 