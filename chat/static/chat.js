send.addEventListener('click', async function(e) {
    const data = {
        text: text.value,
        sign: sign.value,
        when: ""
    };
    const response = await fetch('/messages', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
    });
    if (response.ok) {
        const messages = await response.json();
        fillProtocol(messages);
        text.value = "";
    } else {
        protocol.innerHTML = "Помилка.  " + response.status + " | " + response.statusText ;
    }
});

function fillProtocol(messages) {
    let html = "";
    messages.reverse();
    messages.forEach(m => {
        html += `
        <div>
            ${m.text}
            <div>
                ${m.sign}
                <span>${m.when}</span>
            </div>
        </div>` 
    });
    protocol.innerHTML = html;
}