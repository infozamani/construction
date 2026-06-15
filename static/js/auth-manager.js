// static/js/auth-manager.js
class AuthManager {
    constructor() {
        this.keys = [
            'access_token',
            'refresh_token', 
            'user_email',
            'token_expires',
            'login_time',
            'pending_email'
        ];
    }
    
    // Check if user is logged in
    isLoggedIn() {
        return !!localStorage.getItem('access_token');
    }
    
    // Get current user email
    getUserEmail() {
        return localStorage.getItem('user_email');
    }
    
    // Get username (part before @)
    getUsername() {
        const email = this.getUserEmail();
        if (!email) return 'User';
        return email.split('@')[0];
    }
    
    // Login - save tokens
    login(data) {
        if (data.access) {
            localStorage.setItem('access_token', data.access);
        }
        if (data.refresh) {
            localStorage.setItem('refresh_token', data.refresh);
        }
        if (data.email) {
            localStorage.setItem('user_email', data.email);
        }
        
        // Set expiry (1 hour)
        const expiresAt = new Date();
        expiresAt.setHours(expiresAt.getHours() + 1);
        localStorage.setItem('token_expires', expiresAt.toISOString());
        localStorage.setItem('login_time', new Date().toISOString());
    }
    
    // Logout - clear all and redirect to home
    logout() {
        this.keys.forEach(key => {
            localStorage.removeItem(key);
        });
        sessionStorage.clear();
        
        // Redirect to home page
        window.location.href = '/';
    }
    
    // Get auth header for API requests
    getAuthHeader() {
        const token = localStorage.getItem('access_token');
        return token ? { 'Authorization': 'Bearer ' + token } : {};
    }
    
    // Validate token with server
    async validateToken() {
        const token = localStorage.getItem('access_token');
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

// Create global instance
window.authManager = new AuthManager();

// Auto-update header on page load
document.addEventListener('DOMContentLoaded', function() {
    updateAuthUI();
});

// Update UI based on auth status
function updateAuthUI() {
    const isLoggedIn = authManager.isLoggedIn();
    
    // Find guest and auth elements
    const guestElements = document.querySelectorAll('.guest-menu, .guest-link');
    const authElements = document.querySelectorAll('.auth-menu, .auth-link, .user-menu');
    const usernameElements = document.querySelectorAll('.username, .user-display-name');
    
    if (isLoggedIn) {
        // User is logged in
        guestElements.forEach(el => el.style.display = 'none');
        authElements.forEach(el => el.style.display = 'block');
        
        // Update username
        const username = authManager.getUsername();
        usernameElements.forEach(el => {
            if (el) el.textContent = username;
        });
    } else {
        // User is not logged in
        guestElements.forEach(el => el.style.display = 'block');
        authElements.forEach(el => el.style.display = 'none');
    }
}