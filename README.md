# mplementaci-n-de-Grid

Abdiel Rosario - LR 2025-04460

# Formulario de registro de usuarios

Aplicación de escritorio hecha con Python y Tkinter para practicar la creación de formularios interactivos. La interfaz se distribuye con el administrador de geometría `.grid()`; no se utilizan `pack()` ni `place()`.

Es una demostración de interfaz: los datos no se guardan en una base de datos ni en un archivo.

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
- **Messagebox:** presenta advertencias de validación y solicita confirmación; la ventana animada muestra el éxito.
- **Confirmación animada:** dibuja progresivamente un check en una ventana de éxito mediante `after()`, sin bloquear el bucle de eventos de Tkinter.
- **Registro por pasos:** separa los datos personales y las preferencias; muestra el paso actual y una barra de progreso.

## Variables principales

- `role_var` (`StringVar`): guarda el tipo de usuario seleccionado en el `Combobox`.
- `contact_var` (`StringVar`): guarda el medio de contacto elegido con los `Radiobutton`; inicia con «Correo electrónico».
- `terms_var` y `newsletter_var` (`BooleanVar`): almacenan, respectivamente, la aceptación de los términos y la preferencia de recibir novedades.
- `current_step` (`int`): indica el paso visible del formulario: `1` para datos personales y `2` para preferencias.
- `name_entry`, `email_entry` y `username_entry`: widgets `Entry` que contienen los datos personales. `role_combo` y `interests_listbox` contienen la selección de tipo de usuario y áreas de interés.

Los valores se consultan con `.get()` en las variables y entradas, y con `.curselection()` en el `Listbox`. El formulario solo mantiene los datos en memoria mientras la aplicación está abierta.

## Funciones y eventos

- `validate_personal_data(...)` comprueba que los datos personales estén completos, que el correo tenga un formato válido y que se haya seleccionado un tipo de usuario. `validate_registration(...)` añade la comprobación de áreas de interés y aceptación de términos. Ambas devuelven un mensaje de error o `None`.
- `_build_interface()` crea las páginas y controles. Los widgets se organizan con `.grid()`. `_add_entry(...)` crea cada etiqueta y campo de texto.
- En el primer paso, el botón **Siguiente** ejecuta `submit_form()`, que delega en `show_preferences_step()`. Si los datos personales son válidos, cambia al segundo paso; si no, presenta una advertencia con `messagebox`.
- El botón **Atrás** ejecuta `show_personal_step()` y regresa al primer paso. `_update_step_controls()` actualiza el indicador de progreso, el texto de los botones y la acción del botón principal según el paso actual.
- En el segundo paso, **Crear cuenta** ejecuta `submit_form()`: recupera las selecciones, valida el formulario completo, muestra el resumen con `messagebox.askyesno()` y, si se confirma, abre la confirmación animada.
- **Limpiar** ejecuta `clear_form()`, que vacía los campos, restablece las selecciones y vuelve al primer paso.
- `show_animated_confirmation()` crea la ventana de éxito y programa `animate_check()` con `after()` para dibujar el check gradualmente sin detener la interfaz.
- `main()` crea la ventana raíz, instancia `UserRegistrationApp` e inicia el ciclo de eventos de Tkinter.
