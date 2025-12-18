function cargarEquipos() {
    fetch('/equipos')
        .then(response => response.json())
        .then(data => {
            const lista = document.getElementById('lista-equipos');
            lista.innerHTML = '';
            data.forEach(equipo => {
                const li = document.createElement('li');
                li.innerHTML = `<strong>${equipo.nombre}</strong> (${equipo.ciudad}) - Ataque: ${equipo.nivelAtaque} | Defensa: ${equipo.nivelDefensa}`;
                lista.appendChild(li);
            });
        })
        .catch(error => console.error('Error:', error));
}
