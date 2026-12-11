# Entrega examen CI/CD - Alejandro Padilla Acedo (2º ASIR)

- **Repositorio:** https://github.com/Ale705-ux/examen-cicd
- **Copia en Drive:** ENLACE_DRIVE
- **Última ejecución en verde:** https://github.com/Ale705-ux/examen-cicd/actions
- **Imagen GHCR (SHA):** ghcr.io/ale705-ux/examen-cicd:SHA
- **Aplicación:** https://app.ereborsystems.com  ·  https://app.ereborsystems.com/health

## 1. Despliegue manual
![Despliegue manual con docker compose](docs/capturas/01-compose-up.png)
![/health responde 200](docs/capturas/02-health.png)

## 2. Pipeline en verde (5 etapas)
![Pipeline en verde](docs/capturas/03-pipeline-verde.png)
![Ejecución de PR con deploy sin ejecutar](docs/capturas/04-pr-deploy-skipped.png)

## 3. Prueba de despliegue (cambio de la profesora)
![Antes del cambio](docs/capturas/05-antes.png)
![Después del cambio](docs/capturas/06-despues.png)

## 4. El pipeline frena
![Ejecución en rojo, deploy sin ejecutar](docs/capturas/07-rojo.png)
![Arreglo en verde](docs/capturas/08-arreglo-verde.png)
