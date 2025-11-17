from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':

        try:
            nota1 = float(request.form['nota1'])
            nota2 = float(request.form['nota2'])
            nota3 = float(request.form['nota3'])
            asistencia = float(request.form['asistencia'])
        except ValueError:
            return render_template('ejercicio1.html', error="Error todos los campos deben ser numeros.")

        promedio = (nota1 + nota2 + nota3) / 3

        if promedio >= 40 and asistencia >= 75:
            estado = "APROBADISIMO"
        else:
            estado = "REPROBADO :("

        return render_template('ejercicio1.html',
                               resultado_promedio=f"{promedio:.1f}",
                               resultado_estado=estado,
                               nota1=nota1, nota2=nota2, nota3=nota3, asistencia=asistencia)

    return render_template('ejercicio1.html')


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']

        nombres_con_longitud = [
            (len(nombre1), nombre1),
            (len(nombre2), nombre2),
            (len(nombre3), nombre3)
        ]

        max_longitud, nombre_largo = max(nombres_con_longitud, key=lambda item: item[0])

        return render_template('ejercicio2.html',
                               nombre_largo=nombre_largo,
                               cantidad_caracteres=max_longitud,
                               nombre1=nombre1, nombre2=nombre2, nombre3=nombre3)

    return render_template('ejercicio2.html')
if __name__ == '__main__':
    app.run(debug=True)