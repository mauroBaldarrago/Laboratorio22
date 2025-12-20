function cargarEquipos() {
    fetch("/equipos")
        .then(response => {
            if (!response.ok) {
                throw new Error("Error al obtener equipos");
            }
            return response.json();
        })
        .then(data => {
            const lista = document.getElementById("lista");
            lista.innerHTML = "";

            data.forEach(e => {
                const li = document.createElement("li");
                li.textContent = `#${e.id} ${e.nombre} (${e.ciudad}) - Ataque: ${e.nivelAtaque}, Defensa: ${e.nivelDefensa}`;
                lista.appendChild(li);
            });
        })
        .catch(error => {
            alert(error.message);
        });
}
