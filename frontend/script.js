const API_URL = 'http://127.0.0.1:8000';

// Функция для показа сообщений
function showMessage(message, type = 'error') {
    const alertDiv = document.getElementById('alertMessage');
    if (alertDiv) {
        alertDiv.textContent = message;
        alertDiv.className = `alert ${type}`;
    }
}

// Функция для сохранения userId
function saveUserId(userId) {
    localStorage.setItem('userId', userId);
}

// Функция для получения userId
function getUserId() {
    return localStorage.getItem('userId');
}

// Функция для проверки авторизации
function checkAuth() {
    const userId = getUserId();
    if (!userId && !window.location.pathname.includes('login.html') && 
        !window.location.pathname.includes('register.html')) {
        window.location.href = 'login.html';
    }
}

// Функция для выхода
function logout() {
    localStorage.removeItem('userId');
    window.location.href = 'login.html';
}