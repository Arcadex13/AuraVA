var waves = new SineWaves({
    el: document.getElementById('waves'),

    speed: 5,

    ease: 'SineInOut',

    wavesWidth: '75%',

    waves: [
        // ... Resto de tu configuración de ondas ...
    ],

    // Called on window resize
    resizeEvent: function() {
        var gradient = this.ctx.createLinearGradient(0, 0, this.width, 0);
        gradient.addColorStop(0,"rgba(25, 255, 255, 0)");
        gradient.addColorStop(0.5,"rgba(255, 25, 255, 0.75)");
        gradient.addColorStop(1,"rgba(255, 255, 25, 0");

        var index = -1;
        var length = this.waves.length;
        while(++index < length){
            this.waves[index].strokeStyle = gradient;
        }

        // Clean Up
        index = void 0;
        length = void 0;
        gradient = void 0;
    }
});
