
function initReactionGame() {
    const gameBox = document.getElementById('game-box');
    const startBtn = document.getElementById('start-btn');
    const resultDiv = document.getElementById('result');
    const resultTimeSpan = document.getElementById('result-time');
    const playerNameInput = document.getElementById('player-name');
    const saveBtn = document.getElementById('save-btn');
    const saveMessage = document.getElementById('save-message');


    if (!startBtn || !gameBox) {
        if (gameBox) gameBox.textContent = "Помилка: елементи гри не знайдені в HTML!";
        console.error("Кнопка #start-btn или #game-box не найдены!");
        return;
    }

    let gameState = 'idle'; 
    let timeoutId = null;
    let startTime = null;
    let finalReactionTime = null;


    function resetGame() {
        clearTimeout(timeoutId);
        gameState = 'idle';
        gameBox.className = 'game-box game-box--idle';
        gameBox.textContent = 'Натисни «Старт», щоб почати';
        startBtn.disabled = false;
        if (resultDiv) resultDiv.hidden = true;
        if (saveMessage) saveMessage.textContent = '';
        if (saveBtn) saveBtn.disabled = false;
    }


    startBtn.onclick = function(e) {
        e.preventDefault();
        e.stopPropagation();

        resetGame();
        gameState = 'waiting';
        startBtn.disabled = true; 
        
        gameBox.className = 'game-box game-box--waiting';
        gameBox.textContent = 'Зачекай зеленого кольору...';

        const randomDelay = Math.random() * 3000 + 2000; 
        timeoutId = setTimeout(() => {
            gameState = 'click-now';
            gameBox.className = 'game-box game-box--click';
            gameBox.textContent = 'КЛІКАЙ!';
            startTime = performance.now();
        }, randomDelay);
    };


    gameBox.onclick = function() {
        if (gameState === 'waiting') {

            clearTimeout(timeoutId);
            gameState = 'finished';
            gameBox.className = 'game-box game-box--idle';
            gameBox.textContent = 'Занадто рано! Натисни «Старт», щоб спробувати знову.';
            startBtn.disabled = false;
        } 
        else if (gameState === 'click-now') {

            const endTime = performance.now();
            finalReactionTime = Math.round(endTime - startTime);
            gameState = 'finished';
            
            gameBox.className = 'game-box game-box--finished';
            gameBox.textContent = `Твій результат: ${finalReactionTime} мс!`;
            
            if (resultTimeSpan) resultTimeSpan.textContent = finalReactionTime;
            if (resultDiv) resultDiv.hidden = false;
            startBtn.disabled = false;
        }
    };


    if (saveBtn) {
        saveBtn.onclick = function() {
            const playerName = playerNameInput.value.trim() || 'Анонім';
            const csrfToken = window.CSRF_TOKEN;

            if (!csrfToken) {
                saveMessage.textContent = 'Помилка: CSRF-токен не знайдено.';
                return;
            }

            saveBtn.disabled = true;
            saveMessage.textContent = 'Збереження...';

            fetch('/game/save-score/', { 
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': csrfToken
                },
                body: JSON.stringify({
                    player_name: playerName,
                    score: finalReactionTime
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.status === 'success') {
                    saveMessage.textContent = 'Результат успішно збережено!';
                } else {
                    saveMessage.textContent = 'Помилка: ' + (data.message || 'невідома помилка');
                    saveBtn.disabled = false;
                }
            })
            .catch(error => {
                saveMessage.textContent = 'Помилка з\'єднання з сервером.';
                saveBtn.disabled = false;
            });
        };
    }
}


initReactionGame();
window.onload = initReactionGame;
