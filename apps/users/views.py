# apps/users/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth.models import User
from django.views.generic import TemplateView
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Profile
import random


# ============ API Views ============
class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        try:
            email = request.data.get('email')
            password = request.data.get('password')
            password_confirm = request.data.get('password_confirm')

            if password != password_confirm:
                return Response({'error': 'Passwords do not match'}, status=status.HTTP_400_BAD_REQUEST)

            if User.objects.filter(username=email).exists():
                return Response({'error': 'Email already registered'}, status=status.HTTP_400_BAD_REQUEST)

            user = User.objects.create_user(username=email, email=email, password=password, is_active=False)
            
            otp = str(random.randint(100000, 999999))
            
            profile, created = Profile.objects.get_or_create(user=user)
            profile.otp_code = otp
            profile.save()

            print(f"\n{'='*60}")
            print(f"NEW REGISTRATION")
            print(f"Email: {email}")
            print(f"OTP: {otp}")
            print(f"User ID: {user.id}")
            print(f"{'='*60}\n")

            return Response({
                'success': True,
                'message': 'Verification code sent',
                'email': email,
                'otp': otp  # For development only
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            print(f"Register Error: {e}")
            return Response({'error': 'Internal server error'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class VerifyOTPView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        try:
            email = request.data.get('email')
            code = request.data.get('code')
            
            print(f"\n{'='*60}")
            print(f"VERIFICATION ATTEMPT")
            print(f"Email: {email}")
            print(f"Code entered: {code}")
            
            if not email or not code:
                return Response({"error": "Email and code required"}, status=400)
            
            try:
                user = User.objects.get(username=email)
                
                if user.profile.otp_code == code:
                    user.is_active = True
                    user.profile.is_verified = True
                    user.profile.otp_code = ""
                    user.save()
                    user.profile.save()
                    
                    print(f"VERIFICATION SUCCESSFUL")
                    return Response({
                        "success": True,
                        "message": "Account verified successfully"
                    }, status=200)
                else:
                    return Response({"error": "Invalid verification code"}, status=400)
                    
            except User.DoesNotExist:
                return Response({"error": "User not found"}, status=404)
                
        except Exception as e:
            print(f"Verify Error: {e}")
            return Response({"error": "Server error"}, status=500)


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        
        from django.contrib.auth import authenticate
        user = authenticate(username=email, password=password)
        
        if user:
            if not user.is_active:
                return Response({"error": "Account not verified"}, status=status.HTTP_403_FORBIDDEN)
            
            refresh = RefreshToken.for_user(user)
            
            return Response({
                'success': True,
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'email': user.email,
                'user_id': user.id
            })
        
        return Response({"error": "Invalid email or password"}, status=status.HTTP_401_UNAUTHORIZED)


class ProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Get user profile"""
        user = request.user
        profile = user.profile
        
        return Response({
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'phone_number': profile.phone_number or '',
            'city': profile.city or '',
            'is_verified': profile.is_verified
        })

    def patch(self, request):
        """Update user profile"""
        user = request.user
        profile = user.profile
        
        # Update user fields
        if 'first_name' in request.data:
            user.first_name = request.data['first_name']
        if 'last_name' in request.data:
            user.last_name = request.data['last_name']
        
        # Update profile fields
        if 'phone_number' in request.data:
            profile.phone_number = request.data['phone_number']
        if 'city' in request.data:
            profile.city = request.data['city']
        
        user.save()
        profile.save()
        
        return Response({
            'success': True,
            'message': 'Profile updated successfully'
        })


# ============ HTML Template Views ============
class ProfileView(TemplateView):
    template_name = 'auth/profile.html'


class DashboardView(TemplateView):
    template_name = 'auth/dashboard.html'


class ContactPageView(TemplateView):
    template_name = 'auth/contact.html'

class ContactPageView(TemplateView):
    template_name = 'auth/contact.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # اضافه کردن داده‌های اضافی اگر نیاز است
        context['page_title'] = 'Contact Us'
        return context
 
class ContactView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        """برای GET request - صفحه HTML"""
        return Response({
            'message': 'Use POST to submit contact form'
        })
    
    def post(self, request):
        """برای POST request - دریافت فرم"""
        print("🔍 Contact POST API called")
        print(f"📧 Request data: {request.data}")
        
        try:
            name = request.data.get('name', '').strip()
            email = request.data.get('email', '').strip()
            subject = request.data.get('subject', '').strip()
            message = request.data.get('message', '').strip()
            
            print(f"📝 Form data: name={name}, email={email}, subject={subject}")
            
            # Validation
            if not all([name, email, subject, message]):
                print("❌ Validation failed: missing fields")
                return Response({
                    'success': False,
                    'error': 'All fields are required'
                }, status=400)
            
            # Create contact message
            from .models import ContactMessage
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            
            print(f"✅ Contact message saved: {name} - {subject}")
            
            return Response({
                'success': True,
                'message': 'Message sent successfully! We will contact you soon.'
            }, status=200)
            
        except Exception as e:
            print(f"❌ Contact form error: {e}")
            import traceback
            traceback.print_exc()
            return Response({
                'success': False,
                'error': 'Failed to send message'
            }, status=500)
 

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        try:
            refresh_token = request.data.get("refresh")
            if refresh_token:
                token = RefreshToken(refresh_token)
                token.blacklist()  # اگر blacklist فعال است
            
            return Response({
                'success': True,
                'message': 'Successfully logged out'
            })
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=400)