

const API_BASE_URL = 'http://127.0.0.1:8000/api';
let accessToken = null;



document.getElementById('registerForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const username = document.getElementById('reg-username').value;
    const email = document.getElementById('reg-email').value;
    const password = document.getElementById('reg-password').value;
    const messageEl = document.getElementById('reg-message');

    try {
        const response = await fetch(`${API_BASE_URL}/auth/register/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ username, email, password })
        });
        const data = await response.json();
        messageEl.style.color = response.ok ? 'green' : 'red';
        messageEl.textContent = response.ok ? 'Registration successful!' : JSON.stringify(data, null, 2);
    } catch (error) {
        messageEl.style.color = 'red';
        messageEl.textContent = 'An error occurred. Check console.';
        console.error('Error:', error);
    }
});

document.getElementById('loginForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const username = document.getElementById('login-username').value;
    const password = document.getElementById('login-password').value;
    const messageEl = document.getElementById('login-message');

    try {
        const response = await fetch(`${API_BASE_URL}/auth/login/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ username, password })
        });
        const data = await response.json();
        if (response.ok) {
            accessToken = data.access;
            messageEl.style.color = 'green';
            messageEl.textContent = `Login successful! Access token stored.`;
        } else {
            messageEl.style.color = 'red';
            messageEl.textContent = JSON.stringify(data, null, 2);
        }
    } catch (error) {
        messageEl.style.color = 'red';
        messageEl.textContent = 'An error occurred. Check console.';
        console.error('Error:', error);
    }
});

document.getElementById('testForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const url = document.getElementById('api-url').value;
    const method = document.getElementById('api-method').value;
    const body = document.getElementById('api-body').value;
    const responseEl = document.getElementById('api-response');

    let headers = {};
    if (accessToken) {
        headers['Authorization'] = `Bearer ${accessToken}`;
    }
    if (method === 'POST') {
        headers['Content-Type'] = 'application/json';
    }

    const options = {
        method: method,
        headers: headers,
    };

    if (method === 'POST' && body) {
        options.body = body;
    }

    try {
        const response = await fetch(`${API_BASE_URL}${url}`, options);
        const data = await response.json();
        responseEl.textContent = JSON.stringify(data, null, 2);
    } catch (error) {
        responseEl.textContent = 'An error occurred. Check console.';
        console.error('Error:', error);
    }
});