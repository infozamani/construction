<!-- templates/test_api.html -->
<!DOCTYPE html>
<html>
<head>
    <title>API Test</title>
    <script>
    async function testContact() {
        const response = await fetch('/api/auth/contact/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCSRFToken()
            },
            body: JSON.stringify({
                name: 'API Test',
                email: 'test@example.com',
                subject: 'Test Subject',
                message: 'Test Message'
            })
        });
        
        const result = await response.json();
        document.getElementById('contact-result').innerHTML = 
            `<pre>${JSON.stringify(result, null, 2)}</pre>`;
    }
    
    function getCSRFToken() {
        return document.cookie.match(/csrftoken=([^;]+)/)?.[1] || '';
    }
    
    function checkLocalStorage() {
        let html = '<h3>LocalStorage:</h3><ul>';
        for (let i = 0; i < localStorage.length; i++) {
            const key = localStorage.key(i);
            const value = localStorage.getItem(key);
            html += `<li><strong>${key}:</strong> ${value ? value.substring(0, 50) + '...' : 'empty'}</li>`;
        }
        html += '</ul>';
        document.getElementById('storage-info').innerHTML = html;
    }
    
    window.onload = checkLocalStorage;
    </script>
</head>
<body>
    <h1>API Tests</h1>
    
    <button onclick="testContact()">Test Contact API</button>
    <div id="contact-result"></div>
    
    <div id="storage-info"></div>
    
    <h3>Test Token:</h3>
    <input type="text" id="token-input" placeholder="Paste token here" style="width: 300px;">
    <button onclick="testWithToken()">Test Profile API</button>
    <div id="profile-result"></div>
    
    <script>
    async function testWithToken() {
        const token = document.getElementById('token-input').value;
        if (!token) return alert('Enter token first');
        
        const response = await fetch('/api/auth/profile/api/', {
            headers: {
                'Authorization': 'Bearer ' + token
            }
        });
        
        const result = await response.json();
        document.getElementById('profile-result').innerHTML = 
            `<pre>${JSON.stringify(result, null, 2)}</pre>`;
    }
    </script>
</body>
</html>