# GitHub Setup & Deployment Guide
## Quick Reference for Skill Cutz Barber College

---

## Step 1: Initialize Git Repository

```bash
cd "/Users/dontestevens/Desktop/CyNet Security & Design LLC/Sites/Barber_College"

# Initialize git
git init

# Add all files (respects .gitignore)
git add .

# Check what will be committed
git status

# Initial commit
git commit -m "Initial commit - Skill Cutz Barber College website with enterprise security"
```

---

## Step 2: Create GitHub Repository

### Option A: Using GitHub CLI (Recommended)
```bash
# Login to GitHub (if not already)
gh auth login

# Create repository
gh repo create skillcutz-barber-college --public --source=. --remote=origin --push

# Done! Repository created and pushed
```

### Option B: Using GitHub Web Interface

1. **Go to:** https://github.com/new
2. **Repository name:** `skillcutz-barber-college`
3. **Description:** "Professional barber college website with 100% security score - Flask, Python"
4. **Visibility:** Public (or Private)
5. **DO NOT** initialize with README, .gitignore, or license
6. **Click:** "Create repository"

Then push your code:
```bash
git remote add origin https://github.com/YOUR_USERNAME/skillcutz-barber-college.git
git branch -M main
git push -u origin main
```

---

## Step 3: Deploy to Render

### 1. Go to Render Dashboard
https://dashboard.render.com

### 2. New Web Service
- Click "New +" → "Web Service"
- Connect your GitHub account (if not connected)
- Select repository: `skillcutz-barber-college`
- Click "Connect"

### 3. Configure Service

**Basic Settings:**
- **Name:** `skillcutz-barber-college`
- **Environment:** `Python 3`
- **Region:** `Oregon (US West)` or closest to you
- **Branch:** `main`

**Build & Deploy:**
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app`

**Instance:**
- **Instance Type:** `Free`

### 4. Add Environment Variables

Click "Advanced" → "Add Environment Variable"

Add these **exactly**:

```
SECRET_KEY
FLASK_DEBUG
MAIL_SERVER
MAIL_PORT
MAIL_USE_TLS
MAIL_USERNAME
MAIL_PASSWORD
MAIL_DEFAULT_SENDER
```

**Values:**
```bash
SECRET_KEY = <generate using: python3 -c "import secrets; print(secrets.token_hex(32))">
FLASK_DEBUG = False
MAIL_SERVER = smtp.gmail.com
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_USERNAME = info@skillcutzcollege.com
MAIL_PASSWORD = <16-char Gmail app password>
MAIL_DEFAULT_SENDER = info@skillcutzcollege.com
```

### 5. Deploy!

- Click "Create Web Service"
- Wait 2-3 minutes for deployment
- Your site will be live at: `https://skillcutz-barber-college.onrender.com`

---

## Step 4: Generate SECRET_KEY

```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

Copy the output and use as `SECRET_KEY` in Render environment variables.

---

## Step 5: Create Gmail App Password

1. Go to: https://myaccount.google.com/security
2. Enable **2-Step Verification** (if not enabled)
3. Go to: https://myaccount.google.com/apppasswords
4. Select "Mail" and your device
5. Click "Generate"
6. Copy the 16-character password (no spaces)
7. Use as `MAIL_PASSWORD` in Render

---

## Step 6: Test Deployment

### Test Homepage
```bash
curl -I https://skillcutz-barber-college.onrender.com
```

**Should see:**
- Status: 200 OK
- X-Frame-Options: DENY
- X-Content-Type-Options: nosniff
- Strict-Transport-Security: max-age=31536000

### Test Sitemap
```bash
curl https://skillcutz-barber-college.onrender.com/sitemap.xml
```

### Test Robots
```bash
curl https://skillcutz-barber-college.onrender.com/robots.txt
```

### Test Forms
1. Visit: https://skillcutz-barber-college.onrender.com/contact
2. Fill out form
3. Submit
4. Check email for message

---

## Step 7: Monitor Deployment

### View Logs
- Go to Render dashboard
- Click on your service
- Click "Logs" tab
- Monitor for errors

### Check Status
- Green = Running
- Yellow = Deploying
- Red = Failed (check logs)

---

## Troubleshooting

### Build Failed
**Check:**
1. `requirements.txt` has all dependencies
2. Python version in `runtime.txt` is correct
3. No syntax errors in code

**Fix:**
```bash
# Test locally first
cd Barber_College
source venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

### App Crashed
**Check Render logs for:**
- Missing environment variables
- Import errors
- Configuration errors

**Common fixes:**
1. Verify all 8 environment variables are set
2. Check SECRET_KEY is generated
3. Verify Gmail app password is correct (16 chars, no spaces)

### Forms Not Sending Email
**Check:**
1. Gmail app password is correct
2. 2-Step Verification enabled
3. `MAIL_USERNAME` and `MAIL_PASSWORD` match

**Test Gmail credentials:**
```python
import smtplib
server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login('your-email@gmail.com', 'your-app-password')
print("✅ Login successful!")
server.quit()
```

---

## Updating the Site

### After Making Changes

```bash
# Add changes
git add .

# Commit with message
git commit -m "Description of changes"

# Push to GitHub
git push origin main
```

**Render will automatically:**
1. Detect the push
2. Rebuild the app
3. Deploy new version
4. Takes ~2-3 minutes

---

## Custom Domain (Later)

### 1. In Render
- Settings → Custom Domains
- Add: `www.skillcutzcollege.com`

### 2. In DNS Provider (Namecheap/etc)
```
Type: CNAME
Host: www
Value: skillcutz-barber-college.onrender.com
TTL: Automatic
```

### 3. SSL Certificate
Render automatically provisions SSL (free!)

---

## Quick Reference Commands

```bash
# View git status
git status

# Add all changes
git add .

# Commit changes
git commit -m "Your message here"

# Push to GitHub
git push origin main

# View remote URL
git remote -v

# Pull latest changes
git pull origin main

# View commit history
git log --oneline
```

---

## Important Files for Render

- ✅ `requirements.txt` - Python dependencies
- ✅ `Procfile` - Start command
- ✅ `runtime.txt` - Python version
- ✅ `.gitignore` - Don't commit venv, .env

---

## Environment Variables Checklist

Before deploying, ensure you have:

- [ ] SECRET_KEY (64 characters, randomly generated)
- [ ] FLASK_DEBUG=False
- [ ] MAIL_SERVER=smtp.gmail.com
- [ ] MAIL_PORT=587
- [ ] MAIL_USE_TLS=True
- [ ] MAIL_USERNAME (your email)
- [ ] MAIL_PASSWORD (Gmail app password, 16 chars)
- [ ] MAIL_DEFAULT_SENDER (same as MAIL_USERNAME)

---

## Next Steps After Deployment

1. ✅ Test all pages
2. ✅ Test contact form
3. ✅ Test application form
4. ✅ Verify security headers
5. ✅ Check sitemap
6. ✅ Submit to Google Search Console
7. ✅ Configure Google Analytics (when you get ID)
8. ✅ Share demo URL with client

---

## Support

**Need Help?**  
donte@frostpalmtechnologies.com

**Render Support:**  
https://render.com/docs/web-services

**GitHub Support:**  
https://docs.github.com/en/get-started

---

**Created:** October 22, 2025  
**Status:** Ready to Deploy 🚀

