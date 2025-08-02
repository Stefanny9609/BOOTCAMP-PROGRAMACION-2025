async function cargarElemento() {
    try{
        const respuesta = await fetch ('http://127.0.0.1:5000/listaElementos');
        const datos = await respuesta.json();
        const cuerpoTabla = document.getElementById("tabla");
        cuerpoTabla.innerHTML="";
        
        datos.forEach((codigo,item) => {
            const fila = document.createElement('tr');
            fila.innerHTML = `
                <td>${item.Codigo}</td>
                <td>${item.Material}</td>
                <td>${item.Cantidad}</td>
                <td>${item.Precio_U}</td>
                <td>${item.Precio_T}</td>                         
            `;
            
            cuerpoTabla.appendChild(fila);
        });
    }catch(error){
        console.log("El error fue: "+error)
    }                
  }