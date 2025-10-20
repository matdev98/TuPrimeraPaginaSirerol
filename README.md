# Mi Primer Blog con Django

Este es un proyecto de blog simple desarrollado con Django

## Instalación y Puesta en Marcha

1.  Clonar el repositorio:

    - git clone https://github.com/matdev98/TuPrimeraPaginaSirerol.git


2.  Crea un entorno virtual:

    - python -m venv venv
    - .\venv\Scripts\activate


3.  Aplica las migraciones:

    - python manage.py migrate


4.  Ejecutar el servidor

    - python manage.py runserver


## Funcionalidades y Orden de Prueba


1.  **Página de Inicio (`/`)**
    - Ubicación:** [http://127.0.0.1:8000/]
    - Descripción:** Página de bienvenida del blog

2.  **Crear Autores y Categorías**
    - Ubicación: `/crear-autor/` y `/crear-categoria/`
    - Prueba: Página para crear autores y categorias

3.  **Crear un Post**
    - Ubicación: `/crear-post/`
    - Prueba: Página para crear un post. Luego de rellenar el título y el contenido, click en "Guardar" y el nuevo post aparecerá en la lista de "Posts recientes".

4.  **Buscar un Post**
    - Ubicación: `/buscar-post/`
    - Prueba: Usar el formulario de búsqueda para encontrar un post por su título. Escribir una palabra que recuerdes del título de un post que creaste y haz clic en "Buscar". Los resultados aparecerán debajo.

 