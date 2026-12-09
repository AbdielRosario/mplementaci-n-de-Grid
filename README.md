# mplementaci-n-de-Grid

# Formulario de registro de usuarios

Aplicación de escritorio hecha con Python y Tkinter para practicar la creación de formularios interactivos. La interfaz se distribuye con el administrador de geometría `.grid()`; no se utilizan `pack()` ni `place()`.

Es una demostración de interfaz: los datos no se guardan en una base de datos ni en un archivo.

## Requisitos

- Python 3
- Tkinter (incluido normalmente con Python)

## Cómo ejecutar

Desde la carpeta del proyecto, ejecuta:

```powershell
python registro_usuarios.py
```

## Uso del formulario

1. En el **Paso 1**, escribe el nombre completo, correo y nombre de usuario; luego selecciona el tipo de usuario en el `Combobox`.
2. Pulsa **Siguiente**. Se validan los datos personales antes de avanzar.
3. En el **Paso 2**, selecciona una o varias áreas en el `Listbox` (mantén Ctrl para elegir elementos separados), elige el contacto con los `Radiobutton` y acepta los términos con el `Checkbutton`. La suscripción a novedades es opcional.
4. Pulsa **Crear cuenta** para revisar el resumen y confirmar. Al aceptar, aparece una ventana con un check animado.
5. **Atrás** permite volver a editar los datos; **Limpiar** restablece todos los campos y vuelve al primer paso.

Esta práctica es una demostración de interfaz: no guarda los datos de forma permanente.

## Widgets y organización

- **Checkbutton:** permite aceptar los términos y elegir opcionalmente si se desean novedades.
- **Combobox:** permite escoger el tipo de usuario de una lista predeterminada.
- **Listbox:** muestra áreas de interés y permite seleccionar más de una.
- **Radiobutton:** permite elegir un solo medio de contacto preferido.
- **Messagebox:** presenta advertencias de validación, solicita confirmación y comunica el registro exitoso.
- **Confirmación animada:** dibuja progresivamente un check en una ventana de éxito mediante `after()`, sin bloquear el bucle de eventos de Tkinter.
- **Registro por pasos:** separa los datos personales y las preferencias; muestra el paso actual y una barra de progreso.

Cada widget visual se posiciona mediante `.grid()`, combinando filas, columnas, `sticky`, `padx` y `pady`. Las funciones `validate_personal_data` y `validate_registration` centralizan las reglas de validación para que también puedan comprobarse sin abrir una ventana gráfica.
