// Session management
let currentSessionId = localStorage.getItem('ragSessionId') || generateSessionId();
let conversationHistory = JSON.parse(localStorage.getItem('conversationHistory') || '[]');

// Generate unique session ID
function generateSessionId() {
    return 'session_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9);
}

// Save session data
function saveSessionData() {
    localStorage.setItem('ragSessionId', currentSessionId);
    localStorage.setItem('conversationHistory', JSON.stringify(conversationHistory));
}

// Update status display
function updateStatus(message, type = 'normal') {
    const statusEl = document.getElementById('status');
    if (statusEl) {
        statusEl.textContent = message;
        statusEl.className = type;
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    // Load conversation history
    loadConversationHistory();

    // Set up event listeners
    const sendButton = document.getElementById('send-button');
    const userInput = document.getElementById('user-input');
    const newChatBtn = document.getElementById('new-chat-btn');

    if (sendButton) sendButton.addEventListener('click', sendMessage);
    if (userInput) {
        userInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        });
        userInput.addEventListener('input', toggleSendButton);
    }
    if (newChatBtn) newChatBtn.addEventListener('click', startNewChat);

    // Initial status
    updateStatus('Ready');
});

function toggleSendButton() {
    const input = document.getElementById('user-input');
    const button = document.getElementById('send-button');
    if (input && button) {
        button.disabled = input.value.trim().length === 0;
    }
}

function loadConversationHistory() {
    const chatMessages = document.getElementById('chat-messages');
    if (!chatMessages) return;

    // Clear existing messages except the initial one
    const initialMessage = chatMessages.querySelector('.assistant-message');
    chatMessages.innerHTML = '';
    if (initialMessage) {
        chatMessages.appendChild(initialMessage);
    }

    // Load conversation history
    conversationHistory.forEach(msg => {
        addMessage(msg.role, msg.content, false);
    });

    scrollToBottom();
}

async function sendMessage() {
    const message = document.getElementById('user-input')?.value?.trim();
    if (!message) return;

    // Add user message
    addMessage('user', message);
    conversationHistory.push({ role: 'user', content: message, timestamp: new Date().toISOString() });
    saveSessionData();

    // Clear input and disable send button
    const userInput = document.getElementById('user-input');
    if (userInput) userInput.value = '';
    toggleSendButton();

    // Show loading state
    updateStatus('Thinking...', 'loading');
    const sendButton = document.getElementById('send-button');
    if (sendButton) {
        sendButton.disabled = true;
        sendButton.textContent = 'Sending...';
    }

    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                sessionId: currentSessionId,
                message: message
            })
        });

        const data = await response.json();

        if (response.ok) {
            // Add assistant response
            addMessage('assistant', data.reply);
            conversationHistory.push({
                role: 'assistant',
                content: data.reply,
                timestamp: new Date().toISOString(),
                metadata: {
                    tokensUsed: data.tokensUsed,
                    retrievedChunks: data.retrievedChunks,
                    similarityScores: data.similarityScores
                }
            });
            saveSessionData();

            // Update status with metadata
            updateStatus(`Tokens: ${data.tokensUsed || 0} | Chunks: ${data.retrievedChunks || 0}`);
        } else {
            // Handle error
            const errorMsg = data.error || 'Sorry, I encountered an error.';
            addMessage('assistant', errorMsg, true);
            updateStatus('Error occurred', 'error');
        }

    } catch (error) {
        console.error('Error:', error);
        addMessage('assistant', 'Sorry, there was a network error. Please try again.', true);
        updateStatus('Network error', 'error');
    } finally {
        // Reset button
        if (sendButton) {
            sendButton.disabled = false;
            sendButton.textContent = 'Send';
        }
    }
}

function addMessage(sender, message, isError = false) {
    const chatMessages = document.getElementById('chat-messages');
    if (!chatMessages) return;

    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message ${isError ? 'error' : ''}`;

    const senderLabel = sender === 'user' ? 'You' : 'Assistant';
    messageDiv.innerHTML = `<strong>${senderLabel}:</strong> ${message}`;

    chatMessages.appendChild(messageDiv);
    scrollToBottom();
}

function scrollToBottom() {
    const chatMessages = document.getElementById('chat-messages');
    if (chatMessages) {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
}

async function startNewChat() {
    if (conversationHistory.length > 0) {
        if (!confirm('Start a new conversation? This will clear the current chat.')) {
            return;
        }
    }

    try {
        // Reset session on server
        await fetch('/api/new-chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                sessionId: currentSessionId
            })
        });

        // Generate new session ID
        currentSessionId = generateSessionId();
        conversationHistory = [];

        // Clear local storage
        localStorage.removeItem('ragSessionId');
        localStorage.removeItem('conversationHistory');

        // Clear chat messages (keep initial message)
        const chatMessages = document.getElementById('chat-messages');
        if (chatMessages) {
            const initialMessage = chatMessages.querySelector('.assistant-message');
            chatMessages.innerHTML = '';
            if (initialMessage) {
                chatMessages.appendChild(initialMessage.cloneNode(true));
            }
        }

        updateStatus('New conversation started');
        saveSessionData();

    } catch (error) {
        console.error('Error starting new chat:', error);
        updateStatus('Error starting new chat', 'error');
    }
}

// Handle page visibility changes to save session
document.addEventListener('visibilitychange', function() {
    if (document.visibilityState === 'hidden') {
        saveSessionData();
    }
});

// Auto-save every 30 seconds
setInterval(saveSessionData, 30000);