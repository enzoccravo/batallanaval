* Este repositório foi feito com a única intenção de compartilhar no meu perfil. Portanto, possui somente a versão final do projeto.

# 🚢 TP: Batalla Naval - Introducción a la Programación

## 📚 Contexto del Proyecto

Este proyecto es el Trabajo Práctico de **Programación Imperativa** para la asignatura **Introducción a la Programación** (Segundo cuatrimestre de 2025) de la Facultad de Ciencias Exactas y Naturales (UBA).

El objetivo principal es aplicar los conceptos de programación imperativa vistos en la materia para **implementar el famoso juego Batalla Naval**.

## 👥 Integrantes del Grupo

Enzo Correa Cravo,
Sacha Bronstein,
Tadeo Raffaeli.

---

## 💻 Estructura de Archivos

Este proyecto utiliza varios archivos provistos por la cátedra. La lógica del juego debe implementarse en el archivo principal.

| Archivo | Descripción | **Acción Requerida** |
| :--- | :--- | :--- |
| **`batallaNaval.py`** | Contendrá toda la lógica del juego (funciones y procedimientos). | **IMPLEMENTAR**. No modificar nombres de funciones provistas. Agregar auxiliares. **DEBE SER ESTE NOMBRE EXACTO**. |
| **`interfaz_batallaNaval.py`** | Contiene la lógica para manejar la interfaz gráfica. | **NO MODIFICAR** (salvo alguna prueba básica). |
| **`biblioteca.py`** | Contiene tipos, funciones y procedimientos ya implementados. | **NO MODIFICAR**. |
| **`tests_materia.py`** | Ejemplos de casos de test en formato `unittest`. | Utilizar para validar. |

---

## Pautas de Entrega

La entrega debe cumplir con los siguientes puntos para ser considerada válida:

### Contenido y Pruebas
* El archivo principal debe llamarse **`batallaNaval.py`**.
* **Tipado obligatorio** de variables, funciones y parámetros.
* No está permitido usar técnicas no vistas en clase (ej: usar solo lo listado en el campus).
* **Testing:** Se deben implementar casos de test propios para **todos** los ejercicios pedidos.
* El código debe pasar: los tests de la materia (`tests_materia.py`), los tests propios y los tests "secretos".
* **Cobertura Mínima:** El archivo `batallaNaval.py` debe alcanzar una cobertura de al menos **95% de líneas de código** y al menos **95% de cobertura de ramas**.


## ✅ Criterios de Evaluación

EN el TP se evaluarán las siguientes características del código:

* **Correctitud:** Todos los ejercicios deben respetar su espcificación.
* **Declaratividad:** Nombres de variables, funciones y parámetros apropiados. Evitar `break` o múltiples `returns`.
* **Modularización:** Evitar repetir código. Usar procedimientos/funciones adecuadamente. **Evitar a toda costa más de un nivel de anidamiento en el código**.
* **Documentación:** Uso obligatorio de **docstrings** para los 5 problemas principales (describiendo parámetros, retorno y qué hace la función, y precondiciones). Los comentarios (`#`) no son documentación.
* **Testing:** Los tests deben cubrir distintos escenarios de uso.
