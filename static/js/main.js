/**
 * AI Help Desk Assistant - Main JavaScript
 *
 * Contains shared utility functions used across all pages.
 */

/**
 * Toggle the mobile navigation menu.
 */
function toggleMobileMenu() {
    const menu = document.getElementById('mobileMenu');
    menu.classList.toggle('active');
}

/**
 * Close mobile menu when clicking outside.
 */
document.addEventListener('click', function(event) {
    const menu = document.getElementById('mobileMenu');
    const btn = document.querySelector('.mobile-menu-btn');

    if (menu && menu.classList.contains('active') &&
        !menu.contains(event.target) &&
        !btn.contains(event.target)) {
        menu.classList.remove('active');
    }
});

/**
 * Close modals when clicking outside the content area.
 */
document.addEventListener('click', function(event) {
    if (event.target.classList.contains('modal')) {
        event.target.classList.remove('active');
    }
});

/**
 * Close modals with Escape key.
 */
document.addEventListener('keydown', function(event) {
    if (event.key === 'Escape') {
        const modals = document.querySelectorAll('.modal.active');
        modals.forEach(function(modal) {
            modal.classList.remove('active');
        });
    }
});

/**
 * Escape HTML special characters so user-supplied text is displayed
 * as plain text instead of being interpreted as HTML (prevents XSS).
 * @param {string} text - Untrusted text to escape.
 * @returns {string} Safe HTML string.
 */
function escapeHtml(text) {
    return String(text)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#39;');
}

/**
 * Format a date string into a human-readable format.
 * @param {string} dateStr - ISO date string to format.
 * @returns {string} Formatted date string.
 */
function formatDate(dateStr) {
    try {
        const date = new Date(dateStr);
        return date.toLocaleDateString('en-US', {
            year: 'numeric',
            month: 'short',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
        });
    } catch (error) {
        return dateStr;
    }
}

/**
 * Show a brief notification message.
 * @param {string} message - The notification message.
 * @param {string} type - Type: 'success', 'error', or 'info'.
 */
function showNotification(message, type) {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type || 'info'}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 80px;
        right: 20px;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        background: ${type === 'error' ? '#fee2e2' : type === 'success' ? '#dcfce7' : '#dbeafe'};
        color: ${type === 'error' ? '#dc2626' : type === 'success' ? '#16a34a' : '#2563eb'};
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        z-index: 300;
        animation: slideIn 0.3s ease;
        font-weight: 500;
    `;

    document.body.appendChild(notification);

    // Auto-remove after 3 seconds
    setTimeout(function() {
        notification.style.animation = 'fadeOut 0.3s ease';
        setTimeout(function() {
            notification.remove();
        }, 300);
    }, 3000);
}

console.log('AI Help Desk Assistant loaded successfully.');
