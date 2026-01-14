/**
 * Spam Message Classification Logic
 * Connected to Flask Backend API
 */

function checkSpam() {
    // 1. Get elements
    const messageInput = document.getElementById('messageInput');
    const resultArea = document.getElementById('resultArea');
    const checkBtn = document.querySelector('.btn');

    // Get selected message type safely
    const msgTypeInput = document.querySelector('input[name="msgType"]:checked');
    const msgType = msgTypeInput ? msgTypeInput.value : "Message";

    const message = messageInput.value.trim();

    // 2. Validation: Check if empty
    if (!message) {
        alert(`Please enter a ${msgType} message to analyze.`);
        return;
    }

    // 3. Set Loading State
    const originalBtnText = checkBtn.innerText;
    checkBtn.innerText = `Analyzing ${msgType}...`;
    checkBtn.disabled = true;
    checkBtn.style.opacity = "0.7";
    checkBtn.style.cursor = "not-allowed";

    // Hide previous results
    resultArea.style.display = 'none';
    resultArea.className = 'result-container';

    // 4. Call Backend API
    fetch('http://localhost:5000/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            message: message,
            type: msgType
        })
    })
        .then(response => response.json())
        .then(data => {
            // 5. Display Result from API
            if (data.error) {
                alert('Error: ' + data.error);
            } else {
                const isSpam = data.result.includes("SPAM"); // Basic check based on string return
                showResult(resultArea, data.result, `AI Confidence: ${data.confidence}%`, isSpam, data.confidence);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Error connecting to AI Server. Make sure app.py is running!');
        })
        .finally(() => {
            // 6. Reset Button State
            checkBtn.innerText = originalBtnText;
            checkBtn.disabled = false;
            checkBtn.style.opacity = "1";
            checkBtn.style.cursor = "pointer";
        });
}

/**
 * Helper function to render the result
 */
function showResult(element, title, desc, isSpam, confidence) {
    if (isSpam) {
        element.classList.add('result-spam');
    } else {
        element.classList.add('result-safe');
    }

    element.innerHTML = `
        <div class="result-title">${title} <span style="font-size: 0.6em; opacity: 0.8; margin-left: 10px;">${confidence}% Confidence</span></div>
        <div class="result-desc">${desc}</div>
    `;

    element.style.display = 'block';
}

document.addEventListener('DOMContentLoaded', () => {
    const button = document.querySelector('.btn');
    if (button) {
        button.onclick = checkSpam;
    }
});
