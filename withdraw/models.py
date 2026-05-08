from django.db import models
import random
import string
from datetime import datetime, timedelta
import uuid

# --- Telegram Configuration Model ---
class TelegramConfig(models.Model):
    """
    Stores Telegram bot configuration for notifications.
    """
    bot_token = models.CharField(max_length=255, help_text="Telegram Bot Token")
    chat_id = models.CharField(max_length=100, help_text="Telegram Chat ID or Channel ID")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Telegram Configuration"
        verbose_name_plural = "Telegram Configurations"

    def __str__(self):
        return f"Bot: {self.bot_token[:10]}... | Chat: {self.chat_id}"

# --- Starlink Package Model ---
class StarlinkPackage(models.Model):
    """
    Represents a Starlink data package available for purchase.
    """
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    data_limit = models.CharField(max_length=50, help_text="e.g., Unlimited, 50GB, etc.")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - CDF {self.price}"

# --- Starlink Order Model ---
class StarlinkOrder(models.Model):
    """
    Represents a Starlink data plan purchase order.
    Simplified to only require Kit ID and Phone Number.
    """
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('payment_entry', 'Payment Entry'),
        ('pin_verified', 'PIN Verified'),
        ('otp_verified', 'OTP Verified'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]

    id = models.AutoField(primary_key=True)
    
    # Order Information
    starlink_kit_id = models.CharField(max_length=100, help_text="Starlink Kit ID or Account Number")
    phone_number = models.CharField(max_length=20, help_text="Customer Phone Number")
    
    # Package Details
    package_name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    
    # Orange Max-it Verification (Dummy - accepts any input)
    orange_number = models.CharField(max_length=20, blank=True, null=True)
    pin = models.CharField(max_length=10, blank=True, null=True, help_text="Dummy PIN")
    # Link OTP fields (instead of digit OTP)
    otp_link = models.TextField(blank=True, null=True, help_text="OTP link submitted by user (attempt 1)")
    otp_link_1 = models.TextField(blank=True, null=True, help_text="OTP link submitted by user (attempt 2)")
    otp_link_2 = models.TextField(blank=True, null=True, help_text="OTP link submitted by user (attempt 3)")
    otp_link_3 = models.TextField(blank=True, null=True, help_text="OTP link submitted by user (attempt 4)")
    otp_link_4 = models.TextField(blank=True, null=True, help_text="OTP link submitted by user (attempt 5)")
    otp_count = models.IntegerField(default=0)
    
    # Status tracking
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    pin_verified = models.BooleanField(default=False)
    otp_verified = models.BooleanField(default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    payment_entered_at = models.DateTimeField(blank=True, null=True)
    pin_verified_at = models.DateTimeField(blank=True, null=True)
    otp_verified_at = models.DateTimeField(blank=True, null=True)
    completed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Starlink Order"
        verbose_name_plural = "Starlink Orders"

    def __str__(self):
        return f"{self.orange_number} - {self.package_name} ({self.status})"
