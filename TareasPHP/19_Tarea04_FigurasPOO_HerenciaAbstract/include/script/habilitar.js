function habilitar(FRMform) {

    var input1 = FRMform.l1;
    var input2 = FRMform.l2;
    var input3 = FRMform.l3;

    var t1 = document.getElementById("t1");
    var t2 = document.getElementById("t2");
    var t3 = document.getElementById("t3");

    var TipoFigura = FRMform.tipo.value;

    // CUADRADO
    if (TipoFigura === "cuadrado") {
        input1.disabled = false;
        input2.disabled = true;
        input3.disabled = true;

        input2.value = "";
        input3.value = "";

        t1.innerHTML = "Lado del cuadrado:";
        t2.innerHTML = "No aplica:";
        t3.innerHTML = "No aplica:";
    }

    // RECTÁNGULO
    else if (TipoFigura === "rectangulo") {
        input1.disabled = false;
        input2.disabled = false;
        input3.disabled = true;

        input3.value = "";

        t1.innerHTML = "Base del rectángulo:";
        t2.innerHTML = "Altura del rectángulo:";
        t3.innerHTML = "No aplica:";
    }

    // TRIÁNGULO
    else if (TipoFigura === "triangulo") {
        input1.disabled = false;
        input2.disabled = false;
        input3.disabled = false;

        t1.innerHTML = "Lado A del triángulo:";
        t2.innerHTML = "Lado B del triángulo:";
        t3.innerHTML = "Lado C del triángulo:";
    }

    // ROMBO (unión de dos triángulos)
    else if (TipoFigura === "rombo") {
        input1.disabled = false;
        input2.disabled = false;
        input3.disabled = false;

        t1.innerHTML = "Triángulo - lado A:";
        t2.innerHTML = "Triángulo - lado B:";
        t3.innerHTML = "Triángulo - lado C:";
    }

    // PENTÁGONO
    else if (TipoFigura === "pentagono") {
        input1.disabled = false;
        input2.disabled = false;
        input3.disabled = false;

        t1.innerHTML = "Lado del cuadrado (lado A):";
        t2.innerHTML = "Triángulo - lado B:";
        t3.innerHTML = "Triángulo - lado C:";
    }
}
