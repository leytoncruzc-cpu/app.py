from flask import Flask, request, render_template, redirect, url_for

app = Flask(__name__)

registros = []


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/lista')
def lista():
    return render_template('lista.html', registros=registros)


@app.route('/agregar', methods=['GET', 'POST'])
def agregar():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        edad = request.form['edad']

        nuevo_registro = {
            'nombre': nombre,
            'email': email,
            'edad': edad
        }

        registros.append(nuevo_registro)
        return redirect(url_for('lista'))

    return render_template('formulario.html')


@app.route('/eliminar/<int:indice>')
def eliminar(indice):
    if 0 <= indice < len(registros):
        registros.pop(indice)
    return redirect(url_for('lista'))


if __name__ == '__main__':
    app.run(debug=True)