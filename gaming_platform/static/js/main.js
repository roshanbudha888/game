// File: static/js/main.js
// Initialize tooltips
document.addEventListener('DOMContentLoaded', function() {
    // Tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'))
    var tooltipList = tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl)
    })

    // Real-time updates for game sessions
    if (document.getElementById('game-session-container')) {
        setInterval(updateGameSessions, 30000); // Update every 30 seconds
    }

    // Support chat auto-scroll
    const chatMessages = document.getElementById('chat-messages');
    if (chatMessages) {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
});

function updateGameSessions() {
    fetch('/games/api/active_sessions/')
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById('game-session-container');
            if (container) {
                container.innerHTML = data.html;
            }
        });
}

// Handle support chat messages
function sendSupportMessage(roomId) {
    const messageInput = document.getElementById('message-input');
    const message = messageInput.value.trim();
    const fileInput = document.getElementById('image-upload');
    const file = fileInput.files[0];

    if (!message && !file) return;

    const formData = new FormData();
    formData.append('message', message);
    if (file) {
        formData.append('image', file);
    }

    fetch(`/support/send_message/${roomId}/`, {
            method: 'POST',
            body: formData,
            headers: {
                'X-CSRFToken': getCookie('csrftoken'),
            }
        })
        .then(response => response.json())
        .then(data => {
                if (data.status === 'success') {
                    messageInput.value = '';
                    fileInput.value = '';
                    // Add new message to chat
                    const chatMessages = document.getElementById('chat-messages');
                    const messageDiv = document.createElement('div');
                    messageDiv.className = 'chat-message sent';
                    messageDiv.innerHTML = `
                <strong>You</strong> (just now)<br>
                ${data.message.text ? data.message.text : ''}
                ${data.message.image ? `<br><img src="${data.message.image}" class="img-thumbnail mt-2" width="200">` : ''}
            `;
            chatMessages.appendChild(messageDiv);
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }
    });
}

// Utility function to get CSRF token
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}