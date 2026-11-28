from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1')
def form_ej1():
    return render_template('ejercicio1.html')

@app.route('/resultado1', methods=['POST'])
def resultado1():
    nombre = request.form['nombre']
    edad = int(request.form['edad'])
    tarros = int(request.form['tarros'])

    PRECIO = 9000
    total_sin_desc = tarros * PRECIO

    if 18 <= edad <= 30:
        pct = 15
    elif edad > 30:
        pct = 25
    else:
        pct = 0

    descuento = total_sin_desc * (pct / 100)
    total_final = total_sin_desc - descuento

    return render_template('resultado1.html',
                           nombre=nombre, edad=edad, tarros=tarros,
                           total_sin_desc=total_sin_desc,
                           pct=pct, descuento=descuento,
                           total_final=total_final)

USUARIOS = {
    'juan': {'clave': 'admin', 'rol': 'administrador'},
    'pepe': {'clave': 'user',  'rol': 'usuario'}
}

@app.route('/ejercicio2')
def form_ej2():
    return render_template('ejercicio2.html')

@app.route('/resultado2', methods=['POST'])
def resultado2():
    usuario = request.form['usuario']
    clave = request.form['clave']

    if usuario in USUARIOS and USUARIOS[usuario]['clave'] == clave:
        rol = USUARIOS[usuario]['rol']
        mensaje = f"Bienvenido {rol} {usuario}"
    else:
        mensaje = "Usuario o contraseña incorrectos"

    return render_template('resultado2.html', mensaje=mensaje)

if __name__ == '__main__':
    app.run(debug=True)