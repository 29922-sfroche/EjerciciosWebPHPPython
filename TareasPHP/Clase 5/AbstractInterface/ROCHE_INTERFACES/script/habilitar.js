function habilitar(FRMform) {

    var input1 = FRMform.lado_1;
    var input2 = FRMform.lado_2;
    var input3 = FRMform.lado_3;

    var t1 = document.getElementById("t1");
    var t2 = document.getElementById("t2");
    var t3 = document.getElementById("t3");

    var TipoFigura = FRMform.tipo.value;

    // CUADRADO
    if (TipoFigura == "cuadrado") {
        input1.disabled = false;
        input2.disabled = true;
        input3.disabled = true;

        t1.innerHTML = "Lado del cuadrado:";
        t2.innerHTML = "Lado 2:";
        t3.innerHTML = "Lado 3:";
    }

    // RECTÁNGULO
    else if (TipoFigura == "rectangulo") {
        input1.disabled = false;
        input2.disabled = false;
        input3.disabled = true;

        t1.innerHTML = "Lado 1 del rectángulo:";
        t2.innerHTML = "Lado 2 del rectángulo:";
        t3.innerHTML = "Lado 3:";
    }

    // TRIÁNGULO
    else if (TipoFigura == "triangulo") {
        input1.disabled = false;
        input2.disabled = false;
        input3.disabled = false;

        t1.innerHTML = "Lado A del triángulo:";
        t2.innerHTML = "Lado B del triángulo:";
        t3.innerHTML = "Lado C del triángulo:";
    }

    // ROMBO (2 triángulos)
    else if (TipoFigura == "rombo") {
        input1.disabled = false;
        input2.disabled = false;
        input3.disabled = false;

        t1.innerHTML = "Lado 1 (triángulo A):";
        t2.innerHTML = "Lado 2 (triángulo B):";
        t3.innerHTML = "Lado 3 (triángulo C):";
    }

    // PENTÁGONO (cuadrado + triángulo)
    else if (TipoFigura == "pentagono") {
        input1.disabled = false;
        input2.disabled = false;
        input3.disabled = false;

        t1.innerHTML = "Lado del cuadrado:";
        t2.innerHTML = "Triángulo - lado A:";
        t3.innerHTML = "Triángulo - lado B:";
    }

    // SIN SELECCIÓN
    else if (TipoFigura == "sel") {
        input1.disabled = true;
        input2.disabled = true;
        input3.disabled = true;

        t1.innerHTML = "Lado 1:";
        t2.innerHTML = "Lado 2:";
        t3.innerHTML = "Lado 3:";
    }
}
