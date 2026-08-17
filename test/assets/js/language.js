/**
 * language.js — Визначення мови браузера та застосування перекладів
 * 
 * Логіка:
 * - Якщо мова браузера українська (uk/uk-UA) → застосовується український переклад
 * - Якщо мова браузера російська (ru/ru-RU) → застосовується російський переклад
 * - Якщо мова браузера англійська або будь-яка інша → застосовується англійський переклад
 */
(function () {
    'use strict';

    /**
     * Визначає мову браузера
     * @returns {string} 'uk', 'ru' або 'en'
     */
    function detectLanguage() {
        // Отримуємо мову браузера (наприклад: 'uk-UA', 'en-US', 'ru-RU', 'de-DE')
        const browserLang = (navigator.language || navigator.userLanguage || 'en').toLowerCase();

        // Якщо мова починається з 'uk' — українська
        if (browserLang.startsWith('uk')) {
            return 'uk';
        }

        // Якщо мова починається з 'ru' — російська
        if (browserLang.startsWith('ru')) {
            return 'ru';
        }

        // Всі інші мови (включаючи англійську) → англійська
        return 'en';
    }

    /**
     * Застосовує переклади до елементів сторінки
     * @param {string} lang - мова ('uk', 'ru' або 'en')
     */
    function applyTranslations(lang) {
        const dict = translations[lang] || translations.en;

        // Оновлюємо заголовок сторінки
        if (dict['page-title']) {
            document.title = dict['page-title'];
        }

        // Оновлюємо атрибут lang у <html>
        document.documentElement.lang = lang;

        // Перекладаємо елементи з data-i18n
        document.querySelectorAll('[data-i18n]').forEach(function (el) {
            const key = el.getAttribute('data-i18n');
            if (dict[key]) {
                el.textContent = dict[key];
            }
        });

        // Перекладаємо placeholder'и з data-i18n-placeholder
        document.querySelectorAll('[data-i18n-placeholder]').forEach(function (el) {
            const key = el.getAttribute('data-i18n-placeholder');
            if (dict[key]) {
                el.setAttribute('placeholder', dict[key]);
            }
        });
    }

    // Виконуємо після завантаження DOM
    document.addEventListener('DOMContentLoaded', function () {
        const lang = detectLanguage();
        applyTranslations(lang);
    });
})();
