// static/js/components.js

/**
 * کامپوننت‌های قابل استفاده مجدد برای پروژه
 */

class FormComponents {
    /**
     * اضافه کردن دکمه Close به صفحه
     * @param {string} targetUrl - آدرس مقصد (پیش‌فرض: '/')
     * @param {string} position - موقعیت ('top-right', 'top-left')
     */
    static addCloseButton(targetUrl = '/', position = 'top-right') {
        // اگر دکمه از قبل وجود دارد، اضافه نکن
        if (document.getElementById('form-close-btn')) {
            return;
        }
        
        const closeBtn = document.createElement('a');
        closeBtn.id = 'form-close-btn';
        closeBtn.className = 'form-close-btn';
        closeBtn.href = targetUrl;
        closeBtn.innerHTML = '&times;';
        closeBtn.title = 'Close and go back';
        closeBtn.setAttribute('aria-label', 'Close form');
        
        // تنظیم موقعیت
        const positions = {
            'top-right': { top: '20px', right: '20px', left: 'auto' },
            'top-left': { top: '20px', left: '20px', right: 'auto' },
            'bottom-right': { bottom: '20px', right: '20px', top: 'auto' },
            'bottom-left': { bottom: '20px', left: '20px', top: 'auto' }
        };
        
        const posStyle = positions[position] || positions['top-right'];
        Object.assign(closeBtn.style, posStyle);
        
        document.body.appendChild(closeBtn);
        
        // اضافه کردن event listener برای پیشگیری از default behavior اگر نیاز است
        closeBtn.addEventListener('click', function(e) {
            if (this.getAttribute('data-prevent-default') === 'true') {
                e.preventDefault();
                if (window.history.length > 1) {
                    window.history.back();
                } else {
                    window.location.href = targetUrl;
                }
            }
        });
        
        return closeBtn;
    }
    
    /**
     * ایجاد Alert Container
     * @param {string} containerId - ID برای container
     * @param {string} position - موقعیت ('top-right', 'top-center')
     */
    static createAlertContainer(containerId = 'alert-container', position = 'top-right') {
        let container = document.getElementById(containerId);
        
        if (!container) {
            container = document.createElement('div');
            container.id = containerId;
            container.className = 'alert-container';
            
            const positions = {
                'top-right': { top: '80px', right: '20px', left: 'auto', bottom: 'auto' },
                'top-center': { top: '80px', left: '50%', transform: 'translateX(-50%)', right: 'auto' },
                'top-left': { top: '80px', left: '20px', right: 'auto', bottom: 'auto' }
            };
            
            const posStyle = positions[position] || positions['top-right'];
            Object.assign(container.style, posStyle);
            
            document.body.appendChild(container);
        }
        
        return container;
    }
    
    /**
     * نمایش Alert
     * @param {string} message - متن پیام
     * @param {string} type - نوع ('success', 'danger', 'warning', 'info')
     * @param {number} autoDismiss - زمان بستن خودکار به میلی‌ثانیه (0 = غیرفعال)
     * @param {string} containerId - ID container
     */
    static showAlert(message, type = 'info', autoDismiss = 5000, containerId = 'alert-container') {
        const container = this.createAlertContainer(containerId);
        
        // پاک کردن alertهای قبلی اگر بیش از 3 تا باشد
        if (container.children.length >= 3) {
            container.removeChild(container.firstChild);
        }
        
        const alertDiv = document.createElement('div');
        alertDiv.className = `alert alert-${type} alert-dismissible fade show alert-form-${type}`;
        alertDiv.setAttribute('role', 'alert');
        
        // آیکون بر اساس نوع
        const icons = {
            success: 'bi-check-circle-fill',
            danger: 'bi-exclamation-triangle-fill',
            warning: 'bi-exclamation-circle-fill',
            info: 'bi-info-circle-fill'
        };
        
        const iconClass = icons[type] || 'bi-info-circle-fill';
        
        alertDiv.innerHTML = `
            <div class="d-flex align-items-center">
                <i class="bi ${iconClass} me-2"></i>
                <div>${message}</div>
                <button type="button" class="btn-close ms-auto" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        `;
        
        container.appendChild(alertDiv);
        
        // بستن خودکار
        if (autoDismiss > 0) {
            setTimeout(() => {
                if (alertDiv.parentNode) {
                    const bsAlert = new bootstrap.Alert(alertDiv);
                    bsAlert.close();
                }
            }, autoDismiss);
        }
        
        return alertDiv;
    }
    
    /**
     * مدیریت loading state برای دکمه‌ها
     * @param {HTMLElement} button - المان دکمه
     * @param {boolean} isLoading - وضعیت loading
     * @param {string} loadingText - متن هنگام loading
     */
    static setButtonLoading(button, isLoading, loadingText = 'Loading...') {
        if (!button) return;
        
        if (isLoading) {
            button.setAttribute('data-original-text', button.innerHTML);
            button.disabled = true;
            button.innerHTML = `
                <span class="spinner-btn"></span>
                ${loadingText}
            `;
            button.classList.add('loading');
        } else {
            const originalText = button.getAttribute('data-original-text');
            if (originalText) {
                button.innerHTML = originalText;
            }
            button.disabled = false;
            button.classList.remove('loading');
        }
    }
    
    /**
     * اعتبارسنجی فرم
     * @param {HTMLFormElement} form - المان فرم
     * @returns {boolean} - آیا فرم معتبر است
     */
    static validateForm(form) {
        let isValid = true;
        
        // بررسی فیلدهای required
        const requiredFields = form.querySelectorAll('[required]');
        requiredFields.forEach(field => {
            if (!field.value.trim()) {
                this.showFieldError(field, 'This field is required');
                isValid = false;
            } else {
                this.clearFieldError(field);
            }
            
            // اعتبارسنجی email
            if (field.type === 'email' && field.value.trim()) {
                const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
                if (!emailRegex.test(field.value.trim())) {
                    this.showFieldError(field, 'Please enter a valid email address');
                    isValid = false;
                }
            }
        });
        
        return isValid;
    }
    
    /**
     * نمایش خطا برای فیلد
     */
    static showFieldError(field, message) {
        field.classList.add('is-invalid');
        
        let feedback = field.nextElementSibling;
        if (!feedback || !feedback.classList.contains('invalid-feedback')) {
            feedback = document.createElement('div');
            feedback.className = 'invalid-feedback';
            field.parentNode.appendChild(feedback);
        }
        feedback.textContent = message;
    }
    
    /**
     * پاک کردن خطای فیلد
     */
    static clearFieldError(field) {
        field.classList.remove('is-invalid');
        const feedback = field.nextElementSibling;
        if (feedback && feedback.classList.contains('invalid-feedback')) {
            feedback.remove();
        }
    }
}

/**
 * مدیریت Authentication
 */
class AuthManager {
    constructor() {
        this.tokenKey = 'access_token';
        this.refreshKey = 'refresh_token';
        this.emailKey = 'user_email';
    }
    
    isLoggedIn() {
        return !!localStorage.getItem(this.tokenKey);
    }
    
    getToken() {
        return localStorage.getItem(this.tokenKey);
    }
    
    getEmail() {
        return localStorage.getItem(this.emailKey);
    }
    
    saveLoginData(data) {
        if (data.access) {
            localStorage.setItem(this.tokenKey, data.access);
        }
        if (data.refresh) {
            localStorage.setItem(this.refreshKey, data.refresh);
        }
        if (data.email) {
            localStorage.setItem(this.emailKey, data.email);
        }
        
        // ذخیره زمان login
        localStorage.setItem('login_time', new Date().toISOString());
        
        // تنظیم expiry (1 ساعت)
        const expiresAt = new Date();
        expiresAt.setHours(expiresAt.getHours() + 1);
        localStorage.setItem('token_expires', expiresAt.toISOString());
    }
    
    logout() {
        // پاک کردن همه کلیدهای authentication
        const keys = [
            this.tokenKey,
            this.refreshKey,
            this.emailKey,
            'login_time',
            'token_expires',
            'pending_email'
        ];
        
        keys.forEach(key => localStorage.removeItem(key));
        sessionStorage.clear();
        
        // ریدایرکت به home
        window.location.href = '/';
    }
    
    getAuthHeader() {
        const token = this.getToken();
        return token ? { 'Authorization': 'Bearer ' + token } : {};
    }
    
    async validateToken() {
        const token = this.getToken();
        if (!token) return false;
        
        try {
            const response = await fetch('/api/auth/validate-token/', {
                headers: this.getAuthHeader()
            });
            return response.ok;
        } catch (error) {
            console.error('Token validation error:', error);
            return false;
        }
    }
}

// ایجاد instance های global
window.FormComponents = FormComponents;
window.authManager = new AuthManager();

// اضافه کردن event listener برای Escape key
document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') {
        const closeBtn = document.getElementById('form-close-btn');
        if (closeBtn) {
            closeBtn.click();
        }
    }
});

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    console.log('Components initialized');
});