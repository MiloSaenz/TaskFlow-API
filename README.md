# TaskFlow API

API REST construida con FastAPI para practicar estructuras de datos en memoria:

- Lista enlazada (`backlog`)
- Pila (`undo`)
- Cola (`queue`)

## Requisitos

- Python 3.10+
- PowerShell (Windows)

## Instalación

```powershell
cd D:\Documentos\taskflow-api
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Ejecutar la API

```powershell
cd D:\Documentos\taskflow-api
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

Servidor local:

- API: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Endpoints

### 1) Backlog (Lista Enlazada)

#### Crear tarea

```bash
curl -X POST http://127.0.0.1:8000/backlog/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Terminar reporte"}'
```

#### Listar tareas

```bash
curl http://127.0.0.1:8000/backlog/tasks
```

#### Obtener tarea por ID

```bash
curl http://127.0.0.1:8000/backlog/tasks/{task_id}
```

#### Eliminar tarea por ID

```bash
curl -X DELETE http://127.0.0.1:8000/backlog/tasks/{task_id}
```

### 2) Undo (Pila)

#### Registrar acción

```bash
curl -X POST http://127.0.0.1:8000/undo \
  -H "Content-Type: application/json" \
  -d '{"description":"Editar tarea #1"}'
```

#### Ver última acción (peek)

```bash
curl http://127.0.0.1:8000/undo/peek
```

#### Deshacer última acción (pop)

```bash
curl -X DELETE http://127.0.0.1:8000/undo
```

### 3) Queue (Cola)

#### Encolar tarea

```bash
curl -X POST http://127.0.0.1:8000/queue \
  -H "Content-Type: application/json" \
  -d '{"task":"Procesar archivo A"}'
```

#### Ver siguiente tarea (peek)

```bash
curl http://127.0.0.1:8000/queue/next
```

#### Desencolar tarea (dequeue)

```bash
curl -X DELETE http://127.0.0.1:8000/queue
```

## Notas

- La información se guarda en memoria. Si reinicias el servidor, los datos se pierden.
- Si recibes errores `400`, revisa que envíes el JSON requerido.
- Si recibes `404` en `undo` o `queue`, probablemente estén vacías.
