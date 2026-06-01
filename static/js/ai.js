// AI Assistant Chat Interface Logic

document.addEventListener('DOMContentLoaded', () => {
    const chatForm = document.getElementById('ai-chat-form');
    const chatInput = document.getElementById('ai-prompt');
    const chatBox = document.getElementById('ai-chat-box');
    const quickChips = document.querySelectorAll('.ai-chip');

    if (!chatForm || !chatBox) return;

    quickChips.forEach(chip => {
        chip.addEventListener('click', () => {
            const prompt = chip.getAttribute('data-prompt');
            if (prompt) {
                chatInput.value = prompt;
                chatForm.dispatchEvent(new Event('submit'));
            }
        });
    });

    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const prompt = chatInput.value.trim();
        if (!prompt) return;

        // Add user message
        appendMessage(prompt, 'user');
        chatInput.value = '';

        // Add typing indicator
        const typingId = appendMessage('...', 'ai', true);

        try {
            const res = await fetch('/api/ai/ask', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ prompt, context: document.title })
            });
            const data = await res.json();
            
            // Remove typing indicator
            document.getElementById(typingId)?.remove();

            appendMessage(data.response, 'ai');
        } catch (err) {
            document.getElementById(typingId)?.remove();
            appendMessage('Sorry, I encountered an error connecting to the AI service.', 'ai');
        }
    });

    function appendMessage(text, sender, isTyping = false) {
        const msgDiv = document.createElement('div');
        const id = `msg-${Date.now()}`;
        msgDiv.id = id;
        msgDiv.className = `ai-message ${sender} slide-up`;
        
        const content = sender === 'ai' ? marked.parse ? marked.parse(text) : text.replace(/\n/g, '<br>') : text;
        
        msgDiv.innerHTML = `
            <div class="msg-bubble ${isTyping ? 'typing pulse-glow' : ''}">
                ${content}
            </div>
        `;

        chatBox.appendChild(msgDiv);
        chatBox.scrollTop = chatBox.scrollHeight;
        return id;
    }
});
