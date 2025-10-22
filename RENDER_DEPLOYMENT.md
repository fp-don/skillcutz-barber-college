# Render Deployment Guide
## Skill Cutz Barber College Website

**Live Demo URL:** https://skillcutz-barber-college.onrender.com (after deployment)

---

## Quick Deployment Steps

### 1. Push to GitHub

```bash
cd Barber_College
git init
git add .
git commit -m "Initial commit - Skill Cutz Barber College website"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/skillcutz-barber-college.git
git push -u origin main
```

### 2. Deploy on Render

1. **Go to:** https://dashboard.render.com
2. **Click:** "New +" → "Web Service"
3. **Connect Repository:** Select your GitHub repo
4. **Configure:**
   - **Name:** `skillcutz-barber-college`
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Instance Type:** `Free`

### 3. Set Environment Variables

In Render dashboard, add these environment variables:

```bash
SECRET_KEY=your-super-secret-key-here-min-32-chars
FLASK_DEBUG=False
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=info@skillcutzcollege.com
MAIL_PASSWORD=your-gmail-app-password-here
MAIL_DEFAULT_SENDER=info@skillcutzcollege.com
```

**To generate SECRET_KEY:**
```python
import secrets
print(secrets.token_hex(32))
```

### 4. Deploy!

Click **"Create Web Service"** and wait 2-3 minutes for deployment.

---

## Post-Deployment

### ✅ Test Your Site

1. **Homepage:** https://your-app.onrender.com
2. **Sitemap:** https://your-app.onrender.com/sitemap.xml
3. **Robots:** https://your-app.onrender.com/robots.txt
4. **Security Headers:** 
   ```bash
   curl -I https://your-app.onrender.com
   ```

### ✅ Configure Google Analytics

1. Get GA4 Measurement ID from client
2. Update `templates/base.html` lines 103 & 108:
   ```javascript
   // Replace G-XXXXXXXXXX with actual ID
   gtag('config', 'G-ACTUAL-ID-HERE');
   ```
3. Push changes to GitHub (Render auto-deploys)

### ✅ Update Sitemap URLs

The sitemap will automatically use the Render URL. To update to custom domain later:
- Update `app.py` line 432 with custom domain
- Or configure custom domain in Render settings

---

## Render Free Tier Notes

### ⚠️ Important

- **Spins down after 15 minutes of inactivity**
- **First request after sleep takes ~30 seconds**
- **750 hours/month free** (enough for demo)

### For Production

**Upgrade to Render Starter Plan:**
- Always-on (no sleep)
- Custom domain support
- $7/month

---

## Gmail Setup for Contact Forms

### Create App Password

1. Go to: https://myaccount.google.com/security
2. Enable **2-Step Verification** (if not already)
3. Go to: https://myaccount.google.com/apppasswords
4. Create app password for "Mail"
5. Copy 16-character password
6. Add to Render environment variables as `MAIL_PASSWORD`

---

## Custom Domain Setup (Optional)

### 1. In Render Dashboard

- Go to your service settings
- Click "Custom Domains"
- Add: `www.skillcutzcollege.com`

### 2. In Namecheap/DNS Provider

Add CNAME record:
```
Type: CNAME
Host: www
Value: skillcutz-barber-college.onrender.com
TTL: Automatic
```

### 3. SSL Certificate

Render automatically provisions SSL for custom domains (free!)

---

## Monitoring & Logs

### View Logs

```bash
# In Render dashboard
Services → skillcutz-barber-college → Logs
```

### Monitor Uptime

```bash
# Use UptimeRobot (free)
https://uptimerobot.com
Monitor: https://your-app.onrender.com
Check interval: 5 minutes
```

---

## Troubleshooting

### Issue: Site Not Loading

**Check:**
1. Render logs for errors
2. Environment variables are set correctly
3. `requirements.txt` has all dependencies

### Issue: Forms Not Sending Email

**Check:**
1. Gmail app password is correct (16 chars, no spaces)
2. 2-Step Verification is enabled on Gmail
3. `MAIL_USERNAME` matches email used for app password

### Issue: Security Headers Missing

**Check:**
1. App is running (check logs)
2. ProxyFix middleware is configured
3. `PREFERRED_URL_SCHEME` is set to 'https'

---

## File Structure

```
Barber_College/
├── app.py                    # Main Flask application
├── config.py                 # Configuration settings
├── wsgi.py                   # WSGI entry point
├── requirements.txt          # Python dependencies
├── Procfile                  # Render start command
├── runtime.txt              # Python version
├── .gitignore               # Git ignore rules
├── README.md                # Project documentation
├── SECURITY.md              # Security documentation
├── RENDER_DEPLOYMENT.md     # This file
├── templates/               # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   ├── program.html
│   ├── financing.html
│   ├── application.html
│   ├── contact.html
│   ├── faqs.html
│   ├── 404.html
│   └── 500.html
└── static/                  # Static assets
    ├── css/
    │   └── styles.css
    ├── js/
    │   └── scripts.js
    └── images/
        ├── skill-cutz-barber-college-logo.png
        ├── about-logo.png
        └── skill-cutz-will-dort-straight-razor.jpg
```

---

## Environment Variables Reference

| Variable | Required | Description | Example |
|----------|----------|-------------|---------|
| SECRET_KEY | ✅ Yes | Flask session encryption | 64-char hex string |
| FLASK_DEBUG | ✅ Yes | Debug mode (False for prod) | False |
| MAIL_SERVER | ✅ Yes | SMTP server | smtp.gmail.com |
| MAIL_PORT | ✅ Yes | SMTP port | 587 |
| MAIL_USE_TLS | ✅ Yes | Use TLS encryption | True |
| MAIL_USERNAME | ✅ Yes | Email address | info@skillcutzcollege.com |
| MAIL_PASSWORD | ✅ Yes | Gmail app password | 16-char password |
| MAIL_DEFAULT_SENDER | ✅ Yes | From email address | info@skillcutzcollege.com |

---

## Cost Breakdown

### Render Deployment (Demo)
- **Free Tier:** $0/month
  - 750 hours/month
  - Spins down after inactivity
  - SSL included
  - Perfect for demo

### Render Deployment (Production)
- **Starter Plan:** $7/month
  - Always-on
  - Custom domain
  - SSL included
  - Better performance

### Total Monthly Cost (Production)
- **Render:** $7/month
- **Domain:** $12/year (~$1/month)
- **Email:** $0 (using Gmail)
- **Total:** ~$8/month

---

## Security Checklist

Before going live:

- [x] SECRET_KEY is random and secure (64+ chars)
- [x] FLASK_DEBUG=False in production
- [x] Gmail app password configured
- [x] All security headers present
- [x] CSRF protection enabled
- [x] Rate limiting configured
- [x] XSS prevention active
- [x] HTTPS/SSL enabled
- [x] Environment variables secured

---

## Next Steps After Deployment

1. ✅ **Test all pages** and forms
2. ✅ **Submit sitemap** to Google Search Console
3. ✅ **Configure Google Analytics** (when you get Measurement ID)
4. ✅ **Test contact form** (send test email)
5. ✅ **Test application form** (check rate limiting)
6. ✅ **Verify security headers** with curl
7. ✅ **Set up monitoring** (UptimeRobot)
8. ✅ **Share demo URL** with client

---

## Support

**Questions or Issues?**  
FrostPalm Technologies LLC  
Email: donte@frostpalmtechnologies.com  
Website: https://frostpalmtechnologies.com

---

**Created:** October 22, 2025  
**Status:** Ready for Deployment 🚀

