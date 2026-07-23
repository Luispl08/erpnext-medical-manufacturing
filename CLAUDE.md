# Contrato de Comportamiento (CLAUDE.md)

## Reglas de Arquitectura y Desarrollo

1. **Stack Tecnológico:**
   - Framework base: Frappe Framework (Python).
   - Base de Datos: MariaDB.
   - Entorno: ERPNext V15.
   - Dominio: Manufactura de Insumos Médicos (ISO 13485 / FDA 21 CFR Part 11).

2. **Convenciones de Código (Python):**
   - Seguir PEP 8 para estilo de código.
   - Usar type hints cuando sea posible.
   - Las validaciones críticas (ej. DHR, CAPA) deben ocurrir en los métodos `validate` o `on_submit` de los controladores de los DocTypes.
   - Loguear todos los eventos de calidad y validaciones (Auditoría).

3. **Arquitectura y Estructura (Frappe):**
   - App personalizada: `medical_manufacturing`.
   - Evitar modificaciones al core de ERPNext; utilizar Custom Scripts, Client Scripts o Server Scripts, y overrides en `hooks.py`.
   - Las firmas electrónicas deben requerir validación de contraseña/PIN antes del `on_submit`.

4. **Flujos de Trabajo CI/CD y Pruebas:**
   - Escribir pruebas unitarias en `test_doctype.py`.
   - Usar `setup_test_data.py` y `create_test_users.py` para levantar entornos de prueba reproducibles.

5. **Comandos Frecuentes:**
   - Instalar app: `bench --site erp.localhost install-app medical_manufacturing`
   - Migrar base de datos: `bench --site erp.localhost migrate`
   - Iniciar servicios local: `./start_erpnext_services.ps1`
   - Exportar fixtures: `bench --site erp.localhost export-fixtures`

6. **Restricciones de Entorno (IA):**
   - Nunca inyectar contraseñas reales ni tokens en código; usar `frappe.conf` o variables de entorno.
   - Mantener respuestas directas y proporcionar scripts ejecutables.
