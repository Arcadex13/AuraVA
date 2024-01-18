function toggleMic() {
        var micBtn = document.getElementById('MicBtn');
        var orb = document.getElementById('orb');
        var chatbox = document.getElementById('chatbox');

        micBtn.classList.toggle('active');
        orb.classList.toggle('active');
        chatbox.classList.toggle('active');

        // Verificar si el micrófono está activado
        if (micBtn.classList.contains('active')) {
            // Deshabilitar el input y mostrar mensaje
            chatbox.disabled = true;
            chatbox.placeholder = "Estoy silenciada. No puedo escucharte ni leerte.";
        } else {
            // Habilitar el input y restablecer mensaje
            chatbox.disabled = false;
            chatbox.placeholder = "Preguntame lo que quieras...";
        }
    }

    function almacenarYLimpiarTexto() {
            // Obtener el valor del chatbox
            var texto = document.getElementById('chatbox').value;

            // Limpiar el contenido del chatbox
            document.getElementById('chatbox').value = '';

            // Enviar la variable al servidor usando fetch
            fetch('/procesar', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ texto: texto }),
            });
        }