# ApplyLedger

En desarrollo · archivo

Importa correo mediante Gmail de solo lectura o MBOX, con SQLite local e informes Excel.

## Problema
Las respuestas se pierden entre hilos y cuentas de correo.

## Solución
Clasificación por reglas y eliminación de duplicados generan un informe Excel, sin base de correo en la nube.

## Verificación
7 pruebas originales superadas; exportación Excel sintética correcta. Gmail y Windows sin verificar.

## Guía local
Instala las dependencias y ejecuta la demo sintética, sin correo real.

`python -m pip install -r requirements.txt`

`python tracker.py demo`

## Límites y hoja de ruta
Recuperar la revisión local nueva y validar OAuth, Windows y clasificación. Sin afirmar preparación para producción.
