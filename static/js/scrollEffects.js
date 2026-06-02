document.addEventListener(

"DOMContentLoaded",

function(){

    const reveals =
    document.querySelectorAll(
    ".reveal"
    );

    function revealOnScroll(){

        reveals.forEach(section => {

            const windowHeight =
            window.innerHeight;

            const revealTop =
            section.getBoundingClientRect()
            .top;

            if(revealTop < windowHeight - 100){

                section.classList.add(
                "active"
                );

            }

        });

    }

    window.addEventListener(
    "scroll",
    revealOnScroll
    );

    revealOnScroll();

});