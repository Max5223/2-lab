document.addEventListener('DOMContentLoaded', function() {
    // Показываем уведомление о cookies при первом посещении
    if (!getCookie('cookies_accepted')) {
        showCookieNotice();
    }
    
    // Анимация карточек при загрузке
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.1}s`;
    });
    
    // Валидация форм
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const requiredFields = this.querySelectorAll('[required]');
            let isValid = true;
            
            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    isValid = false;
                    field.classList.add('is-invalid');
                } else {
                    field.classList.remove('is-invalid');
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                alert('Пожалуйста, заполните все обязательные поля!');
            }
        });
    });
    
    // Плавная прокрутка для якорей
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            if (targetId !== '#') {
                document.querySelector(targetId)?.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
});

function showCookieNotice() {
    const notice = document.createElement('div');
    notice.className = 'alert alert-info alert-dismissible fade show position-fixed bottom-0 end-0 m-3';
    notice.style.zIndex = '1050';
    notice.style.maxWidth = '350px';
    notice.innerHTML = `
        <h5><i class="fas fa-cookie-bite"></i> Использование Cookies</h5>
        <p>Мы используем cookies для сохранения ваших настроек.</p>
        <button type="button" class="btn btn-primary btn-sm" onclick="acceptCookies()">
            Принять
        </button>
    `;
    document.body.appendChild(notice);
}

function acceptCookies() {
    document.cookie = "cookies_accepted=true; max-age=" + (30*24*60*60);
    document.querySelector('.alert').remove();
}

function getCookie(name) {
    const cookies = document.cookie.split(';');
    for (let cookie of cookies) {
        const [key, value] = cookie.trim().split('=');
        if (key === name) return value;
    }
    return null;
}

// Функция для переключения темы
function toggleTheme() {
    const body = document.body;
    const currentTheme = body.classList.contains('dark-theme') ? 'dark' : 'light';
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    
    // Обновляем cookie с новой темой
    document.cookie = `theme=${newTheme}; max-age=${30*24*60*60}; path=/`;
    
    // Переключаем класс темы
    if (newTheme === 'dark') {
        body.classList.add('dark-theme');
    } else {
        body.classList.remove('dark-theme');
    }
    
    // Показываем уведомление
    showThemeChangedNotification(newTheme);
}

function showThemeChangedNotification(theme) {
    // Создаем временное уведомление
    const notification = document.createElement('div');
    notification.className = 'alert alert-success position-fixed top-0 end-0 m-3';
    notification.style.zIndex = '1050';
    notification.innerHTML = `
        <i class="fas fa-check-circle"></i> 
        Тема изменена на ${theme === 'dark' ? 'темную' : 'светлую'}
    `;
    document.body.appendChild(notification);
    
    // Удаляем уведомление через 3 секунды
    setTimeout(() => {
        notification.remove();
    }, 3000);
}

// Функция для изменения языка
function changeLanguage(lang) {
    // Сохраняем выбор языка в cookie
    document.cookie = `language=${lang}; max-age=${30*24*60*60}; path=/`;
    
    // В реальном приложении здесь была бы перезагрузка страницы
    // или AJAX-запрос для обновления контента
    alert(`Язык изменен на ${getLanguageName(lang)}. Для применения изменений страница будет перезагружена.`);
    
    // Перезагружаем страницу
    setTimeout(() => {
        window.location.reload();
    }, 1500);
}

function getLanguageName(code) {
    const languages = {
        'ru': 'Русский',
        'en': 'English',
        'es': 'Español',
        'fr': 'Français'
    };
    return languages[code] || code;
}

// Функция для сохранения последнего выбора
function saveLastChoice(type, value) {
    const key = `last_${type}`;
    document.cookie = `${key}=${value}; max-age=${7*24*60*60}; path=/`;
}

// Проверяем сохраненные настройки при загрузке
function loadSettings() {
    const theme = getCookie('theme') || 'light';
    const language = getCookie('language') || 'ru';
    
    // Применяем тему
    if (theme === 'dark') {
        document.body.classList.add('dark-theme');
    }
    
    // В реальном приложении здесь можно применить язык
    console.log(`Загружены настройки: тема=${theme}, язык=${language}`);
}

// Загружаем настройки при запуске
loadSettings();