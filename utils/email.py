# utils/email.py
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List
import logging

logger = logging.getLogger(__name__)

# Email configuration
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USERNAME = os.getenv("SMTP_USERNAME", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
FROM_EMAIL = os.getenv("FROM_EMAIL", SMTP_USERNAME)

def send_email(
    to_emails: List[str],
    subject: str,
    body: str,
    is_html: bool = False
) -> bool:
    """Send email using SMTP"""
    try:
        # Create message
        msg = MIMEMultipart('alternative')
        msg['From'] = FROM_EMAIL
        msg['To'] = ', '.join(to_emails)
        msg['Subject'] = subject
        
        # Add body
        if is_html:
            msg.attach(MIMEText(body, 'html'))
        else:
            msg.attach(MIMEText(body, 'plain'))
        
        # Send email
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USERNAME, SMTP_PASSWORD)
            server.send_message(msg)
        
        logger.info(f"Email sent successfully to {', '.join(to_emails)}")
        return True
    
    except Exception as e:
        logger.error(f"Failed to send email: {str(e)}")
        return False

def send_password_reset_email(email: str, username: str, reset_token: str) -> bool:
    """Send password reset email"""
    # For testing - provide API instructions instead of broken frontend link
    api_docs_url = "http://localhost:8000/docs"
    
    subject = "Password Reset Request"
    
    html_body = f"""
    <html>
        <body>
            <h2>🔐 Password Reset Request</h2>
            <p>Hello <strong>{username}</strong>,</p>
            <p>You have requested to reset your password.</p>
            
            <div style="background-color: #f8f9fa; padding: 20px; border-radius: 8px; margin: 20px 0;">
                <h3>📋 How to Reset Your Password:</h3>
                <ol>
                    <li><strong>Copy this reset token:</strong> 
                        <br><code style="background-color: #e9ecef; padding: 8px; border-radius: 4px; font-family: monospace; font-size: 14px;">{reset_token}</code>
                    </li>
                    <li><strong>Go to the API documentation:</strong> 
                        <br><a href="{api_docs_url}" target="_blank">{api_docs_url}</a>
                    </li>
                    <li><strong>Find the POST /api/auth/reset-password endpoint</strong></li>
                    <li><strong>Click "Try it out"</strong></li>
                    <li><strong>Use this JSON format:</strong></li>
                </ol>
                
                <div style="background-color: #ffffff; padding: 15px; border: 1px solid #dee2e6; border-radius: 4px; margin: 10px 0;">
                    <pre style="margin: 0; font-family: monospace;">{{
  "token": "{reset_token}",
  "new_password": "YourNewPassword123"
}}</pre>
                </div>
            </div>
            
            <div style="background-color: #fff3cd; padding: 15px; border-radius: 4px; border-left: 4px solid #ffc107; margin: 20px 0;">
                <p><strong>⚠️ Important:</strong></p>
                <ul>
                    <li>This token will expire in <strong>1 hour</strong></li>
                    <li>New password must be at least 8 characters with uppercase and digit</li>
                    <li>If you didn't request this, ignore this email</li>
                </ul>
            </div>
            
            <hr style="margin: 30px 0;">
            <p>Best regards,<br><strong>Your App Team</strong></p>
        </body>
    </html>
    """
    
    plain_body = f"""
    Password Reset Request
    
    Hello {username},
    
    You have requested to reset your password.
    
    📋 HOW TO RESET YOUR PASSWORD:
    
    1. Copy this reset token: 
       {reset_token}
    
    2. Go to: {api_docs_url}
    
    3. Find the POST /api/auth/reset-password endpoint
    
    4. Click "Try it out" and use this JSON:
    
    {{
      "token": "{reset_token}",
      "new_password": "YourNewPassword123"
    }}
    
    ⚠️ IMPORTANT:
    - This token expires in 1 hour
    - New password must be 8+ characters with uppercase and digit
    - If you didn't request this, ignore this email
    
    Reset Token: {reset_token}
    
    Best regards,
    Your App Team
    """
    
    return send_email([email], subject, html_body, is_html=True)

def send_welcome_email(email: str, username: str) -> bool:
    """Send welcome email to new user"""
    subject = "Welcome to Our Platform!"
    
    html_body = f"""
    <html>
        <body>
            <h2>Welcome to Our Platform!</h2>
            <p>Hello {username},</p>
            <p>Thank you for signing up! Your account has been created successfully.</p>
            <p>You can now log in and start using our platform.</p>
            <br>
            <p>Best regards,<br>Your App Team</p>
        </body>
    </html>
    """
    
    return send_email([email], subject, html_body, is_html=True)