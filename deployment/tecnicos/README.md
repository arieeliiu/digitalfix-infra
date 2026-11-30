# Selector de técnicos registrados

La asignación sustituye los campos libres de identificador/correo por un selector de técnicos activos registrados en Oracle. Al seleccionar un nombre se completa el identificador y el correo de solo lectura; el envío usa los datos del registro cargado. Los casos de error, carga o lista vacía impiden asignar y ofrecen reintentar cuando falla la consulta.

Catalog publica GET /api/catalog/technicians y BFF lo permite a Admin/Operador con scope access_as_user. El contrato de asignación de Workorders se conserva. Las órdenes existentes no cambian y los contactos de órdenes ya asignadas mantienen su funcionamiento anterior.

Tres registros de demostración, dirigidos al buzón académico: Técnico demo 01/02/03, identificadores tecnico-01/02/03 y correos tecnico01/02/03@example.test.

Cuando termine la prueba actual:

1. Copiar add-technicians.py al directorio deployment de Apps y ejecutarlo con su venv. Crea la tabla solo si falta e inserta únicamente los registros ausentes; no sobrescribe técnicos ni órdenes.
2. Construir las nuevas imágenes de Catalog/BFF y Angular desde estos cambios locales. No basta volver a clonar GitHub: estos cambios todavía no están publicados.
3. Recrear únicamente Catalog y BFF con el Compose desplegado, conservando las demás aplicaciones y los volúmenes. Mantener ddl-auto=validate.
4. Ejecutar node register-technicians-route.cjs API_ID para añadir la ruta GET /api/catalog/technicians con el autorizador existente.
5. Recrear el frontend con la nueva imagen y comprobar el selector con una orden de prueba nueva.

La migración es aditiva y debe aplicarse antes de iniciar la nueva versión de Catalog con ddl-auto=validate.

