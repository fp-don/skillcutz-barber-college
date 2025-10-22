/**
 * Skill Cutz Barber College - JavaScript
 * FrostPalm Technologies LLC
 */

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Form validation helper
document.addEventListener('DOMContentLoaded', function() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const requiredFields = form.querySelectorAll('[required]');
            let isValid = true;
            
            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    isValid = false;
                    field.style.borderColor = 'var(--accent-red)';
                } else {
                    field.style.borderColor = '';
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                alert('Please fill in all required fields.');
            }
        });
    });
});

// Console branding
console.log('%cSkill Cutz Barber College', 'font-size: 20px; font-weight: bold; color: #b42a36;');
console.log('%cWebsite by FrostPalm Technologies LLC', 'font-size: 12px; color: #666;');
console.log('%chttps://frostpalmtechnologies.com', 'font-size: 12px; color: #b42a36;');

