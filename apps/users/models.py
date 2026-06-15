# apps/users/models.py
from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
import random


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    
    # OTP verification fields
    otp_code = models.CharField(max_length=6, blank=True, default='')
    is_verified = models.BooleanField(default=False)
    
    # Additional user info
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.email} - {'Verified' if self.is_verified else 'Not Verified'}"
    
    @property
    def full_name(self):
        name = f"{self.user.first_name} {self.user.last_name}".strip()
        return name if name else self.user.email
    
    def generate_otp(self):
        """Generate a 6-digit random code and save it."""
        code = str(random.randint(100000, 999999))
        self.otp_code = code
        self.save()
        return code
    
    def verify_otp(self, code):
        """Verify the OTP code."""
        if self.otp_code == code:
            self.is_verified = True
            self.otp_code = ''  # Clear after verification
            self.save()
            self.user.is_active = True
            self.user.save()
            return True
        return False


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Message from {self.name} - {self.subject}"


# Signals
@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    """
    Create or update the user profile.
    """
    if created:
        Profile.objects.create(user=instance)
    else:
        # Ensure profile exists for existing users
        if not hasattr(instance, 'profile'):
            Profile.objects.create(user=instance)
        else:
            instance.profile.save()