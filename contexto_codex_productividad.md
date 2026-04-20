# Sistema de Productividad Personal – Julio César (Documento de Contexto para Codex)

## 1. Objetivo

Desarrollar una aplicación en Python (usando Streamlit) que permita:

- Gestionar tareas planificadas y no planificadas
- Priorizar el trabajo diario
- Visualizar pendientes de forma clara
- Reducir la sobrecarga de trabajo reactivo
- Enfocar el trabajo en tareas clave (máximo 3 por día)

---

## 2. Contexto del usuario

El usuario trabaja en el sector público (MINCETUR) y:

- Recibe múltiples solicitudes diarias (MEF, DG, VMCE)
- Maneja proyectos grandes (RCR, PERX, RMCR)
- Tiene interrupciones constantes
- Necesita claridad inmediata sobre qué hacer

El sistema debe priorizar la simplicidad, claridad y velocidad de decisión.

---

## 3. Fuente de datos

Archivo Excel ubicado en:

G:\Mi unidad\Sistema_Productividad_JC_PRO.xlsx

(Nota: inicialmente puede colocarse en la raíz del repositorio)

---

## 4. Estructura del Excel

### Hoja: Planificación
Contiene proyectos principales

Columnas:
- ID_Proyecto
- Proyecto
- Tipo
- Estado
- Prioridad
- Avance %
- Fecha límite
- Comentario

---

### Hoja: Detalle_Tareas
Contiene tareas operativas

Columnas:
- ID_Tarea
- ID_Proyecto
- Proyecto
- Tarea
- Estado
- Prioridad
- Avance %
- Fecha límite
- Próxima acción
- Bloqueado

---

### Hoja: Inbox_Diario
Contiene tareas no planificadas

Columnas:
- Fecha
- Hora
- Entrada
- Tipo
- Urgencia
- Origen
- Acción rápida
- ¿Pasa a planificación?
- Estado

---

## 5. Arquitectura

- Lenguaje: Python
- Librerías: pandas, streamlit, openpyxl
- Entrada: archivo Excel
- Salida: dashboard web local
- No usar base de datos

---

## 6. Diseño de interfaz (UI)

Pantalla única con las siguientes secciones:

### 6.1 🎯 MIS 3 PRIORIDADES
- Lista de 3 tareas seleccionadas manualmente
- Mostrar:
  - Tarea
  - Proyecto
  - Próxima acción

---

### 6.2 🔴 URGENTE / CRÍTICO
Filtrar:
- Prioridad = Alta OR
- Fecha límite vencida

---

### 6.3 🚧 BLOQUEADOS
Filtrar:
- Bloqueado = "Sí"

---

### 6.4 ⏰ POR VENCER
Filtrar:
- Fecha límite ≤ 3 días desde hoy

---

### 6.5 📥 INBOX DEL DÍA
Mostrar:
- Todas las tareas con Estado = Pendiente

---

## 7. Funcionalidades MVP

- Lectura de Excel
- Visualización de las 5 secciones
- Filtros por:
  - Proyecto
  - Prioridad
- Conversión de fechas
- Manejo de valores nulos

---

## 8. Reglas de negocio

- Máximo 3 tareas prioritarias por día
- Toda tarea debe tener "Próxima acción"
- Las tareas nuevas se registran en Inbox
- Solo tareas relevantes pasan a planificación

---

## 9. Requisitos técnicos

- Código simple
- Modular
- Fácil de mantener
- No usar frameworks complejos

---

## 10. Ejecución

Instalar dependencias:

pip install -r requirements.txt

Ejecutar:

streamlit run app.py

---

## 11. Criterio de éxito

El sistema es exitoso si:

- Permite decidir rápidamente qué hacer
- Reduce la sensación de carga
- Se usa diariamente
- Mejora el avance en proyectos clave

---

## 12. Futuras mejoras (NO implementar ahora)

- Edición directa desde UI
- Alertas automáticas
- Integración con Power BI
- Migración a base de datos

