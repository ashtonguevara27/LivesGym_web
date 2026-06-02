// Esperar a que cargue el HTML

document.addEventListener(
"DOMContentLoaded",

function(){

    const navbar =
    document.querySelector("nav");

    const menuBtn =
    document.querySelector(".menu-btn");

    const navLinks =
    document.querySelector(".nav-links");


    // Efecto scroll navbar

    window.addEventListener(
    "scroll",

    function(){

        if(window.scrollY > 50){

            navbar.classList.add(
            "nav-scroll"
            );

        }

        else{

            navbar.classList.remove(
            "nav-scroll"
            );

        }

    });


    // Menú hamburguesa

    menuBtn.addEventListener(
    "click",

    function(){

        navLinks.classList.toggle(
        "active"
        );

    });

});