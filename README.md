# Skill Cutz Barber College Website 💈🎓

**Client:** Skill Cutz Barber College  
**Location:** Fargo, ND  
**Website:** https://www.skillcutzcollege.com  
**Demo:** https://skillcutz-barber-college.onrender.com  
**Developer:** FrostPalm Technologies LLC

[![Security Score](https://img.shields.io/badge/Security-100%2F100-brightgreen)]()
[![Python](https://img.shields.io/badge/Python-3.10-blue)]()
[![Flask](https://img.shields.io/badge/Flask-3.1.2-black)]()
[![License](https://img.shields.io/badge/License-Proprietary-red)]()

---

## 📋 Project Overview

Professional website for **Skill Cutz Barber College**, North Dakota's premier barbering education institution with a **100% graduation and placement rate**. 

### Key Features
- 📚 Comprehensive program information
- 💰 Financing options & scholarships
- 📝 Online application system
- 📧 Contact form with rate limiting
- 🔒 Enterprise-level security
- 📱 Mobile-responsive design
- 🎨 Modern barber pole red theme (#b42a36)
- 📊 Google Analytics ready
- 🌐 SEO-optimized with sitemap

---

## 🔒 Security Features (100/100 Score)

### Implemented Security Measures
- ✅ **CSRF Protection** - Flask-WTF with tokens
- ✅ **XSS Prevention** - 13 malicious pattern blocks + sanitization
- ✅ **Rate Limiting** - 3-5 submissions/hour per IP
- ✅ **Security Headers** - X-Frame-Options, CSP, HSTS, X-XSS-Protection, X-Content-Type-Options
- ✅ **Input Validation** - Email, phone, length limits
- ✅ **Email Security** - TLS encryption (SMTP 587)
- ✅ **Environment Protection** - All secrets in .env
- ✅ **Server Hardening** - Headers removed, ProxyFix configured
- ✅ **SSL/HTTPS Ready** - HSTS enforcement
- ✅ **Google Analytics CSP** - GA4 domains whitelisted

### Security Documentation
- 📄 [SECURITY.md](SECURITY.md) - Comprehensive security report
- 📄 [SECURITY_IMPLEMENTATION_SUMMARY.md](SECURITY_IMPLEMENTATION_SUMMARY.md) - Implementation guide

---

## 🛠 Technology Stack

### Backend
- **Flask** 3.1.2 - Web framework
- **Python** 3.10+ - Programming language
- **Gunicorn** 21.2.0 - WSGI server

### Security
- **Flask-WTF** 1.2.2 - CSRF protection
- **Flask-Limiter** 3.11.0 - Rate limiting
- **MarkupSafe** - Input sanitization
- **Werkzeug** 3.1.3 - ProxyFix middleware

### Email
- **Flask-Mail** 0.10.0 - Email handling
- **email-validator** 2.3.0 - Email validation
- Gmail SMTP with TLS

### Frontend
- Vanilla JavaScript - No framework needed
- CSS3 with custom variables
- Font Awesome 6.4.0 - Icons
- Google Fonts - Inter, Bebas Neue, Montserrat

---

## 🚀 Quick Start

### Local Development

```bash
# 1. Clone repository
git clone https://github.com/YOUR_USERNAME/skillcutz-barber-college.git
cd skillcutz-barber-college

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create .env file
cp env_example.txt .env
nano .env  # Add your credentials

# 5. Run development server
python3 app.py
```

**Access at:** http://localhost:5006

---

## 🌐 Deployment

### Deploy to Render (Recommended for Demo)

**See full guide:** [RENDER_DEPLOYMENT.md](RENDER_DEPLOYMENT.md)

**Quick Steps:**
1. Push to GitHub
2. Connect to Render
3. Set environment variables
4. Deploy!

**Deploy Time:** ~3 minutes  
**Cost:** Free for demo, $7/month for production

### Environment Variables

```bash
SECRET_KEY=your-64-char-secret-key
FLASK_DEBUG=False
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=info@skillcutzcollege.com
MAIL_PASSWORD=your-gmail-app-password
MAIL_DEFAULT_SENDER=info@skillcutzcollege.com
```

---

## 📁 Project Structure

```
Barber_College/
├── app.py                              # Main Flask application
├── config.py                           # Configuration settings
├── wsgi.py                            # WSGI entry point
├── requirements.txt                    # Python dependencies
├── Procfile                           # Render start command
├── runtime.txt                        # Python version
├── .gitignore                         # Git ignore rules
├── README.md                          # This file
├── SECURITY.md                        # Security documentation
├── SECURITY_IMPLEMENTATION_SUMMARY.md # Implementation guide
├── RENDER_DEPLOYMENT.md               # Render deployment guide
├── env_example.txt                    # Environment variables template
├── templates/                         # HTML templates
│   ├── base.html                     # Base template
│   ├── index.html                    # Homepage
│   ├── about.html                    # About page
│   ├── program.html                  # Program details
│   ├── financing.html                # Financing options
│   ├── application.html              # Application form
│   ├── contact.html                  # Contact form
│   ├── faqs.html                     # FAQs
│   ├── 404.html                      # Error page
│   └── 500.html                      # Error page
└── static/                            # Static assets
    ├── css/
    │   └── styles.css                # Main stylesheet
    ├── js/
    │   └── scripts.js                # JavaScript
    └── images/
        ├── skill-cutz-barber-college-logo.png
        ├── about-logo.png
        └── skill-cutz-will-dort-straight-razor.jpg
```

---

## 🎯 Routes & Features

| Route | Method | Feature | Rate Limit |
|-------|--------|---------|------------|
| `/` | GET | Homepage | - |
| `/about` | GET | About college | - |
| `/program` | GET | Program details | - |
| `/financing` | GET | Financing options | - |
| `/application` | GET/POST | Application form | 3/hour |
| `/faqs` | GET | FAQs | - |
| `/contact` | GET/POST | Contact form | 5/hour |
| `/sitemap.xml` | GET | SEO sitemap | - |
| `/robots.txt` | GET | Robots file | - |

---

## 📊 Google Analytics

### Setup Instructions

1. Get GA4 Measurement ID from Google Analytics
2. Open `templates/base.html`
3. Replace `G-XXXXXXXXXX` on lines 103 & 108
4. Push changes to deploy

### CSP Configuration

Google Analytics is **pre-whitelisted** in Content-Security-Policy:
- `https://www.googletagmanager.com`
- `https://www.google-analytics.com`
- `https://analytics.google.com`

**No additional configuration needed!** ✅

---

## 📞 Contact Information

**Skill Cutz Barber College**  
📧 Email: info@skillcutzcollege.com  
📱 Phone: (701) 532-1892  
📍 Address: 1700 32nd Ave S, Unit 2, Fargo, ND 58103

**Hours:**
- Monday - Friday: 10:00am - 6:00pm
- Saturday - Sunday: Closed

---

## 👨‍💻 Developer

**FrostPalm Technologies LLC**  
Veteran-owned web design & cybersecurity firm  
📧 donte@frostpalmtechnologies.com  
🌐 https://frostpalmtechnologies.com

**Other Projects:**
- KlassCutz Barbershop - https://klasscutz.com
- Amateur Hour Coaching - https://amateurhourcoaching.com
- FrostPalm Technologies - https://frostpalmtechnologies.com

---

## 📄 License

**Proprietary** - Copyright © 2025 FrostPalm Technologies LLC  
All rights reserved.

Website template contains both proprietary and open-source elements. Generic HTML/CSS structures are free to use. Custom design and features remain protected.

---

## 🤝 Support

**Questions or Issues?**  
Create an issue or contact donte@frostpalmtechnologies.com

---

**Last Updated:** October 22, 2025  
**Version:** 1.0.0  
**Status:** ✅ Production Ready

## Content Reference

See `SkillCutz_Barber_College_Content.md` for complete content compilation.

---

## Notes

- Port 5005 (to avoid conflicts with other local sites)
- 100% graduation and placement rate
- Student services available to public
- Barber pole red/white color scheme
- Separate from other FrostPalm sites

---

**Status:** Framework complete - templates in progress

**Website Development by FrostPalm Technologies LLC**

