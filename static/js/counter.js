// Esperar a que cargue todo el HTML

document.addEventListener(
    "DOMContentLoaded",
    () => {

    // Buscar todos los contadores

    const counters =
    document.querySelectorAll(".counter");

    counters.forEach(counter => {

        const target =
        Number(counter.dataset.target);

        let count = 0;

        function updateCounter(){

            const increment =
            target / 60;

            count += increment;

            if(count < target){

                counter.innerText =
                Math.ceil(count);

                setTimeout(
                    updateCounter,
                    20
                );

            }

            else{

                counter.innerText =
                target + "+";

            }

        }

        updateCounter();

    });

});