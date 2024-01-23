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
        var botonModoTexto = document.getElementById('ModoTextoBtn');
        var botonModoVoz = document.getElementById('ModoVozBtn');

        // Cambia el fondo y el texto del enlace dependiendo del estado actual
        if (cuerpo.style.backgroundColor === "white") {
            // Modo oscuro
            cuerpo.style.backgroundColor = "black";
            enlaceModo.innerText = "Modo claro";
            // Ajusta el color del texto de los botones al modo oscuro
            botonModoTexto.style.color = "white";
            botonModoVoz.style.color = "white";
        } else {
            // Modo claro
            cuerpo.style.backgroundColor = "white";
            enlaceModo.innerText = "Modo oscuro";
            // Ajusta el color del texto de los botones al modo claro
            botonModoTexto.style.color = "black";
            botonModoVoz.style.color = "black";
        }
    }


    function ModoTexto() {
        var orb = document.getElementById('orb');
        var chatbox = document.getElementById('chatbox');
        var enter = document.getElementById('EnterBtn');
        var modoText = document.querySelector('.ModoText');
        var modoVoice = document.querySelector('.ModoVoice');
        var menuBtn = document.querySelector('.MenuBtn');

        var chatboxVisible = chatbox.style.display === 'block';

        if (chatboxVisible) {
            // Ocultar el chatbox y el botón de enviar
            chatbox.style.display = 'none';
            enter.style.display = 'none';
            modoVoice.style.display = 'block';

            // Remover la clase para la distancia de los botones con el orb y la clase 'active'
            modoText.classList.remove('distanciaBotones', 'active');

            // Simular la desactivación del orb
            orb.classList.remove('active', 'escritura');

            // Remover la clase 'active' del contenedor de modo
            document.querySelector('.modo-container').classList.remove('active');

            // Remover la clase 'escritura' y 'hover' de los botones ModoText y ModoVoice
            modoText.classList.remove('escritura');
            modoVoice.classList.remove('escritura');

            modoText.innerText = "Modo Texto"
        } else {
            // Mostrar el chatbox y el botón de enviar
            chatbox.style.display = 'block';
            enter.style.display = 'block';
            modoVoice.style.display = 'none';

            // Añadir la clase para la distancia de los botones con el orb y la clase 'active'
            modoText.classList.add('distanciaBotones', 'active');

            // Simular la activación del orb y agregar la clase 'escritura'
            orb.classList.add('active', 'escritura');

            // Añadir la clase 'active' al contenedor de modo
            document.querySelector('.modo-container').classList.add('active');

            // Añadir la clase 'escritura' y 'hover' a los botones ModoText y ModoVoice
            modoText.classList.add('escritura');
            modoVoice.classList.add('escritura');

            modoText.innerText = "SALIR Modo Texto"
        }
    }

    function ModoVoice() {
        var orb = document.getElementById('orb');
        var modoText = document.querySelector('.ModoText');
        var modoVoice = document.querySelector('.ModoVoice');
        var menuBtn = document.querySelector('.MenuBtn');
        var escuchar = document.querySelector('.escucha-container')

        // Verificar si el modo voz está activo
        var modoVoiceActivo = modoVoice.classList.contains('voz');

        if (!modoVoiceActivo) {
            // Ocultar el orb y el botón de modo texto
            orb.style.display = 'none';
            modoText.style.display = 'none';

            // Mostrar el contenedor de escucha
            escuchar.style.display='flex';

            // Añadir la clase 'active' al contenedor de modo
            document.querySelector('.modo-container').classList.add('active');

            // Añadir la clase 'voz' y 'hover' al botón de modo voz
            modoVoice.classList.add('voz');

            // Cambiar el texto del botón a "Salir Modo Voz"
            modoVoice.innerText = "SALIR Modo Voz";
        } else {
            // Mostrar el orb y el botón de modo texto
            orb.style.display = 'block';
            modoText.style.display = 'block';

            // Ocultar el contenedor de escucha
            escuchar.style.display='none';

            // Remover la clase 'active' del contenedor de modo
            document.querySelector('.modo-container').classList.remove('active');

            // Remover la clase 'voz' y 'hover' del botón de modo voz
            modoVoice.classList.remove('voz');

            // Cambiar el texto del botón a "Modo Voz"
            modoVoice.innerText = "Modo Voz";
        }
    }






