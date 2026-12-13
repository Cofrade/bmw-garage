# BMW Garage

Aplicación web para guardar y consultar una colección de coches. Cada usuario tiene su cuenta y solo ve los suyos.

Es mi proyecto final de [CS50x](https://cs50.harvard.edu/x/), el curso de informática de Harvard. [Ver la demostración en vídeo](https://youtu.be/DrwpKDSxlGg).

![Estadísticas de la colección](docs/estadisticas.jpg)

## Qué hace

- Registro e inicio de sesión. Las contraseñas se guardan cifradas con hash.
- Añadir, ver y eliminar coches, con foto y descripción opcionales.
- Estadísticas de la colección: potencia media, el más potente, el más nuevo y el más antiguo.

## Tecnologías

Python, Flask, SQLite, Jinja2, Bootstrap 5 y CSS.

## Cómo probarlo

```bash
git clone https://github.com/Cofrade/bmw-garage.git
cd bmw-garage
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
sqlite3 garage.db < schema.sql
flask run --port 5001
```

Abre http://127.0.0.1:5001 y crea una cuenta.

## Cómo está organizado

| Archivo | Contenido |
|---|---|
| `app.py` | Las páginas y la lógica |
| `helpers.py` | Comprobación de sesión y página de error |
| `schema.sql` | Las tablas `users` y `cars` |
| `templates/` | Las plantillas HTML |
| `static/` | Los estilos |

Las consultas usan parámetros y filtran siempre por el usuario que ha iniciado sesión.
