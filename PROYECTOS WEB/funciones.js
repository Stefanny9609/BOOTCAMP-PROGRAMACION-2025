 const accediSubtitulo = document.querySelector(".subtitulo");  

  function changeColor(){
    accediSubtitulo.style.color="#fff200";
  }
 function sumar(){
    let numero1= document.getElementById("num1").value;
    let numero2= document.getElementById("num2").value;
   

    let resultado = parseInt (numero1)+parseInt (numero2);
    
    
    const seccionRespuesta =document.getElementById("resultado");
    seccionRespuesta.innerHTML = resultado;
   
 }