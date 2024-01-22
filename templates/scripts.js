    function toggleMic() {
        var micBtn = document.getElementById('MicBtn');
        var orb = document.getElementById('orb');
        var chatbox = document.getElementById('chatbox');
        var enter = document.getElementById('EnterBtn');

        micBtn.classList.toggle('active');
        orb.classList.toggle('active');
        chatbox.classList.toggle('active');
        enter.classList.toggle('active');

        // Verificar si el micrófono está activado
        if (micBtn.classList.contains('active')) {
            // Deshabilitar el input y cambiar texto a "Desilenciar"
            chatbox.disabled = true;
            chatbox.placeholder = "Estoy silenciada. Para poder escucharte ves a Menu >> Desilenciar.";
            micBtn.innerText = "Desilenciar";
        } else {
            // Habilitar el input y cambiar texto a "Silenciar"
            chatbox.disabled = false;
            chatbox.placeholder = "Preguntame lo que quieras...";
            micBtn.innerText = "Silenciar";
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
    document.getElementById('chatbox').addEventListener('keypress', function (event) {
    // Verifica si la tecla presionada es "Enter"
    if (event.key === 'Enter') {
        // Llama a la función almacenarYLimpiarTexto
        almacenarYLimpiarTexto();
    }
    });


    function cambiarModo() {
    // Obtén el cuerpo de la página
    var cuerpo = document.body;
    var enlaceModo = document.getElementById('ModoBtn');

    // Cambia el fondo y el texto del enlace dependiendo del estado actual
    if (cuerpo.style.backgroundColor === "white") {
      cuerpo.style.backgroundColor = "black";
      enlaceModo.innerText = "Modo claro";
    } else {
      cuerpo.style.backgroundColor = "white";
      enlaceModo.innerText = "Modo oscuro";
    }
  }


    function recibirtexto(){


    }