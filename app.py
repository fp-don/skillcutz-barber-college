from flask import Flask, render_template, request, flash, redirect, url_for
from flask_mail import Mail, Message
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from werkzeug.middleware.proxy_fix import ProxyFix
from dotenv import load_dotenv
from markupsafe import escape
import os
import re

# Get the directory where app.py is located
basedir = os.path.abspath(os.path.dirname(__file__))

# Load environment variables FIRST before importing Config
load_dotenv(os.path.join(basedir, '.env'))

# NOW import Config after .env is loaded
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Tell Flask it's behind HTTPS proxy (for sitemap URLs)
app.config['PREFERRED_URL_SCHEME'] = 'https'

# Add ProxyFix middleware to handle Apache reverse proxy headers
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Initialize extensions
mail = Mail(app)
csrf = CSRFProtect(app)
limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"],
    storage_uri="memory://"
)

# Security headers
@app.after_request
def set_security_headers(response):
    """Add security headers to all responses"""
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    response.headers['Content-Security-Policy'] = "default-src 'self' https://fonts.googleapis.com https://fonts.gstatic.com https://cdnjs.cloudflare.com https://www.googletagmanager.com https://www.google-analytics.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://cdnjs.cloudflare.com; script-src 'self' 'unsafe-inline' https://www.googletagmanager.com https://www.google-analytics.com; img-src 'self' data: https://www.google-analytics.com; font-src 'self' https://fonts.gstatic.com https://cdnjs.cloudflare.com data:; connect-src 'self' https://www.google-analytics.com https://analytics.google.com;"
    
    # Remove X-Powered-By header for security
    response.headers.pop('X-Powered-By', None)
    response.headers.pop('Server', None)
    
    return response

def contains_malicious_patterns(text):
    """Check for obvious malicious patterns in user input"""
    if not text:
        return False
    
    malicious_patterns = [
        r'<script[^>]*>',
        r'javascript:',
        r'onerror\s*=',
        r'onload\s*=',
        r'onclick\s*=',
        r'onfocus\s*=',
        r'onmouseover\s*=',
        r'<iframe[^>]*>',
        r'<object[^>]*>',
        r'<embed[^>]*>',
        r'eval\s*\(',
        r'expression\s*\(',
    ]
    
    text_lower = text.lower()
    for pattern in malicious_patterns:
        if re.search(pattern, text_lower):
            return True
    
    return False

@app.route('/')
def index():
    """Homepage route"""
    return render_template('index.html')

@app.route('/about')
def about():
    """About page route"""
    return render_template('about.html')

@app.route('/program')
def program():
    """Program page route"""
    return render_template('program.html')

@app.route('/financing')
def financing():
    """Financing page route"""
    return render_template('financing.html')

@app.route('/application', methods=['GET', 'POST'])
@limiter.limit("3 per hour")
def application():
    """Application page route with form handling"""
    if request.method == 'POST':
        # Get and sanitize form data
        name = escape(request.form.get('name', '').strip())
        email = request.form.get('email', '').strip().lower()
        phone = escape(request.form.get('phone', '').strip())
        address = escape(request.form.get('address', '').strip())
        city = escape(request.form.get('city', '').strip())
        state = escape(request.form.get('state', '').strip())
        zip_code = escape(request.form.get('zip_code', '').strip())
        status = escape(request.form.get('status', '').strip())
        
        # Basic validation
        if not all([name, email, phone, address, city, state, zip_code, status]):
            flash('Please fill in all required fields.', 'error')
            return redirect(url_for('application'))
        
        # Check for malicious patterns
        fields_to_check = [name, phone, address, city, state]
        if any(contains_malicious_patterns(field) for field in fields_to_check):
            flash('Your submission contains invalid characters. Please remove any HTML or script tags and try again.', 'error')
            return redirect(url_for('application'))
        
        # Email format validation
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, email):
            flash('Please enter a valid email address.', 'error')
            return redirect(url_for('application'))
        
        # Length validation
        if (len(name) > 100 or len(email) > 100 or len(phone) > 20 or 
            len(address) > 200 or len(city) > 50 or len(state) > 2 or 
            len(zip_code) > 10 or len(status) > 50):
            flash('Form data exceeds maximum length. Please check your entries.', 'error')
            return redirect(url_for('application'))
        
        # Validate state (2-letter code)
        if not re.match(r'^[A-Z]{2}$', state.upper()):
            flash('Please enter a valid 2-letter state code (e.g., ND).', 'error')
            return redirect(url_for('application'))
        
        # Validate zip code (5 or 9 digits)
        if not re.match(r'^\d{5}(-\d{4})?$', zip_code):
            flash('Please enter a valid zip code (e.g., 58103 or 58103-1234).', 'error')
            return redirect(url_for('application'))
        
        try:
            # Create professional HTML email
            html_body = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <style>
                    body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                    .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                    .header {{ background: linear-gradient(135deg, #8B0000, #DC143C); color: white; padding: 30px; text-align: center; border-radius: 8px 8px 0 0; }}
                    .header h1 {{ margin: 0; font-size: 24px; }}
                    .content {{ background: #ffffff; padding: 30px; border: 1px solid #e0e0e0; }}
                    .field {{ margin-bottom: 15px; }}
                    .field-label {{ font-weight: bold; color: #8B0000; margin-bottom: 5px; }}
                    .field-value {{ padding: 10px; background: #f7f9fc; border-radius: 4px; }}
                    .footer {{ background: #f7f9fc; padding: 20px; text-align: center; font-size: 12px; color: #666; border-radius: 0 0 8px 8px; }}
                    .urgent {{ background: #FFF3CD; border: 2px solid #FFC107; padding: 15px; border-radius: 4px; margin-top: 20px; text-align: center; }}
                    .reply-button {{ display: inline-block; background: white; color: #DC143C; padding: 12px 30px; text-decoration: none; border-radius: 25px; margin-top: 15px; border: 2px solid #DC143C; }}
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h1>🎓 New Application - Skill Cutz Barber College</h1>
                        <p style="margin: 5px 0 0 0; font-size: 14px;">Student Pre-Enrollment Form</p>
                    </div>
                    
                    <div class="content">
                        <p><strong>You've received a new student application from the website!</strong></p>
                        
                        <div class="field">
                            <div class="field-label">👤 Name:</div>
                            <div class="field-value">{name}</div>
                        </div>
                        
                        <div class="field">
                            <div class="field-label">📧 Email:</div>
                            <div class="field-value">{email}</div>
                        </div>
                        
                        <div class="field">
                            <div class="field-label">📱 Phone:</div>
                            <div class="field-value">{phone}</div>
                        </div>
                        
                        <div class="field">
                            <div class="field-label">🏠 Address:</div>
                            <div class="field-value">{address}<br>{city}, {state.upper()} {zip_code}</div>
                        </div>
                        
                        <div class="field">
                            <div class="field-label">📋 Status:</div>
                            <div class="field-value">{status}</div>
                        </div>
                        
                        <div class="urgent">
                            <strong>⏰ Action Required:</strong> Please reach out to this applicant within 24 hours.
                        </div>
                        
                        <div style="text-align: center; margin-top: 30px;">
                            <a href="mailto:{email}?subject=Your Skill Cutz Application" class="reply-button">
                                Contact {name}
                            </a>
                        </div>
                    </div>
                    
                    <div class="footer">
                        <p>This email was sent from the application form on skillcutzcollege.com</p>
                        <p style="margin: 5px 0 0 0;">Skill Cutz Barber College | Fargo, ND</p>
                    </div>
                </div>
            </body>
            </html>
            """
            
            # Plain text fallback
            text_body = f"""
New Student Application - Skill Cutz Barber College

Name: {name}
Email: {email}
Phone: {phone}

Address:
{address}
{city}, {state.upper()} {zip_code}

Status: {status}

⏰ ACTION REQUIRED: Please reach out to this applicant within 24 hours.

---
Reply directly to: {email}
Sent from: skillcutzcollege.com application form
            """
            
            # Create email message
            msg = Message(
                subject=f'🎓 New Application from {name} - Skill Cutz Barber College',
                sender=('Skill Cutz Website', app.config['MAIL_DEFAULT_SENDER']),
                recipients=['info@skillcutzcollege.com'],
                body=text_body,
                html=html_body,
                reply_to=email
            )
            
            # Add custom headers
            msg.extra_headers = {
                'X-Mailer': 'Skill Cutz Application Form',
                'X-Priority': '1',
                'Importance': 'high'
            }
            
            # Send email
            mail.send(msg)
            flash('Thank you for your application! Our admissions team will contact you within 24 hours.', 'success')
            return redirect(url_for('application'))
            
        except Exception as e:
            flash('There was an error submitting your application. Please try again or call us at (701) 532-1892', 'error')
            return redirect(url_for('application'))
    
    return render_template('application.html')

@app.route('/faqs')
def faqs():
    """FAQs page route"""
    return render_template('faqs.html')

@app.route('/contact', methods=['GET', 'POST'])
@limiter.limit("5 per hour")
def contact():
    """Contact page route with form handling"""
    if request.method == 'POST':
        # Get and sanitize form data
        name = escape(request.form.get('name', '').strip())
        email = request.form.get('email', '').strip().lower()
        phone = escape(request.form.get('phone', '').strip())
        message = escape(request.form.get('message', '').strip())
        
        # Basic validation
        if not name or not email or not message:
            flash('Please fill in all required fields.', 'error')
            return redirect(url_for('contact'))
        
        # Check for malicious patterns
        if contains_malicious_patterns(name) or contains_malicious_patterns(phone) or contains_malicious_patterns(message):
            flash('Your submission contains invalid characters. Please remove any HTML or script tags and try again.', 'error')
            return redirect(url_for('contact'))
        
        # Email format validation
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, email):
            flash('Please enter a valid email address.', 'error')
            return redirect(url_for('contact'))
        
        # Length validation
        if len(name) > 50 or len(email) > 100 or len(phone) > 15 or len(message) > 2000:
            flash('Form data exceeds maximum length. Please shorten your message.', 'error')
            return redirect(url_for('contact'))
        
        try:
            # Create professional HTML email
            html_body = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <style>
                    body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                    .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                    .header {{ background: linear-gradient(135deg, #8B0000, #DC143C); color: white; padding: 30px; text-align: center; border-radius: 8px 8px 0 0; }}
                    .header h1 {{ margin: 0; font-size: 24px; }}
                    .content {{ background: #ffffff; padding: 30px; border: 1px solid #e0e0e0; }}
                    .field {{ margin-bottom: 20px; }}
                    .field-label {{ font-weight: bold; color: #8B0000; margin-bottom: 5px; }}
                    .field-value {{ padding: 10px; background: #f7f9fc; border-radius: 4px; }}
                    .message-box {{ padding: 15px; background: #f7f9fc; border-left: 4px solid #DC143C; border-radius: 4px; margin-top: 10px; }}
                    .footer {{ background: #f7f9fc; padding: 20px; text-align: center; font-size: 12px; color: #666; border-radius: 0 0 8px 8px; }}
                    .reply-button {{ display: inline-block; background: white; color: #DC143C; padding: 12px 30px; text-decoration: none; border-radius: 25px; margin-top: 15px; border: 2px solid #DC143C; }}
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h1>✂️ New Inquiry - Skill Cutz Barber College</h1>
                        <p style="margin: 5px 0 0 0; font-size: 14px;">Website Contact Form</p>
                    </div>
                    
                    <div class="content">
                        <p>You've received a new inquiry from the website:</p>
                        
                        <div class="field">
                            <div class="field-label">👤 Name:</div>
                            <div class="field-value">{name}</div>
                        </div>
                        
                        <div class="field">
                            <div class="field-label">📧 Email:</div>
                            <div class="field-value">{email}</div>
                        </div>
                        
                        <div class="field">
                            <div class="field-label">📱 Phone:</div>
                            <div class="field-value">{phone if phone else 'Not provided'}</div>
                        </div>
                        
                        <div class="field">
                            <div class="field-label">💬 Message:</div>
                            <div class="message-box">{message}</div>
                        </div>
                        
                        <div style="text-align: center; margin-top: 30px;">
                            <a href="mailto:{email}?subject=Re: Your Skill Cutz Inquiry" class="reply-button">
                                Reply to {name}
                            </a>
                        </div>
                    </div>
                    
                    <div class="footer">
                        <p>This email was sent from the contact form on skillcutzcollege.com</p>
                        <p style="margin: 5px 0 0 0;">Skill Cutz Barber College | Fargo, ND</p>
                    </div>
                </div>
            </body>
            </html>
            """
            
            # Plain text fallback
            text_body = f"""
New Contact Form Submission - Skill Cutz Barber College

Name: {name}
Email: {email}
Phone: {phone if phone else 'Not provided'}

Message:
{message}

---
Reply directly to: {email}
Sent from: skillcutzcollege.com contact form
            """
            
            # Create email message
            msg = Message(
                subject=f'✂️ New Inquiry from {name} - Skill Cutz Barber College',
                sender=('Skill Cutz Website', app.config['MAIL_DEFAULT_SENDER']),
                recipients=['info@skillcutzcollege.com'],
                body=text_body,
                html=html_body,
                reply_to=email
            )
            
            # Add custom headers
            msg.extra_headers = {
                'X-Mailer': 'Skill Cutz Contact Form',
                'X-Priority': '1',
                'Importance': 'high'
            }
            
            # Send email
            mail.send(msg)
            flash('Thank you for your message! We\'ll get back to you within 24 hours.', 'success')
            return redirect(url_for('contact'))
            
        except Exception as e:
            flash('There was an error sending your message. Please try again or call us at (701) 532-1892', 'error')
            return redirect(url_for('contact'))
    
    return render_template('contact.html')

@app.route('/robots.txt')
def robots():
    """Robots.txt for SEO"""
    from flask import make_response
    content = """User-agent: *
Allow: /

Sitemap: https://www.skillcutzcollege.com/sitemap.xml
"""
    response = make_response(content)
    response.headers['Content-Type'] = 'text/plain'
    return response

@app.route('/sitemap.xml')
def sitemap():
    """Generate sitemap for SEO"""
    from flask import make_response
    from datetime import datetime
    
    pages = []
    
    # Define all routes with their priorities and change frequencies
    routes = [
        ('index', 1.0, 'weekly'),
        ('about', 0.8, 'monthly'),
        ('program', 0.9, 'weekly'),
        ('financing', 0.8, 'monthly'),
        ('application', 0.9, 'weekly'),
        ('faqs', 0.7, 'monthly'),
        ('contact', 0.7, 'monthly'),
    ]
    
    for route, priority, changefreq in routes:
        pages.append({
            'loc': url_for(route, _external=True),
            'lastmod': datetime.now().strftime('%Y-%m-%d'),
            'changefreq': changefreq,
            'priority': priority
        })
    
    sitemap_xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    sitemap_xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    
    for page in pages:
        sitemap_xml += '  <url>\n'
        sitemap_xml += f'    <loc>{page["loc"]}</loc>\n'
        sitemap_xml += f'    <lastmod>{page["lastmod"]}</lastmod>\n'
        sitemap_xml += f'    <changefreq>{page["changefreq"]}</changefreq>\n'
        sitemap_xml += f'    <priority>{page["priority"]}</priority>\n'
        sitemap_xml += '  </url>\n'
    
    sitemap_xml += '</urlset>'
    
    response = make_response(sitemap_xml)
    response.headers['Content-Type'] = 'application/xml'
    return response

# Error handlers
@app.errorhandler(404)
def not_found(e):
    """404 error handler"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(e):
    """500 error handler"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5006)

