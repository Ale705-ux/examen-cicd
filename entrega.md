# Entrega examen CI/CD - Alejandro Padilla Acedo (2º ASIR)

- **Repositorio:** https://github.com/Ale705-ux/examen-cicd
- **Copia en Drive:** https://drive.google.com/drive/folders/1Q8cNl43ewmbOUU0ExhT7r6SLptyNjIc3?usp=sharing
- **Última ejecución en verde:** https://github.com/Ale705-ux/examen-cicd/actions?query=is%3Asuccess+branch%3Amain (la primera de la lista)
- **Ejecución del cambio de la profesora (verde):** https://github.com/Ale705-ux/examen-cicd/actions/runs/48775588361
- **Imagen GHCR (SHA):** ghcr.io/ale705-ux/examen-cicd:0556a0c743e4b66a3ee859c7f0c3b6ddb1fbc17b
- **Paquete GHCR:** https://github.com/users/Ale705-ux/packages/container/package/examen-cicd
- **Aplicación:** https://app.ereborsystems.com  ·  https://app.ereborsystems.com/health

## 1. Despliegue manual (sauro, docker compose)
![Despliegue manual con docker compose](docs/capturas/01-compose-up.png)
![/health responde 200](docs/capturas/02-health.png)

## 2. Pipeline en verde (lint → test → build → scan → deploy)
![Pipeline en verde](docs/capturas/03-pipeline-verde.png)

Ejecución de pull request: deploy no se ejecuta.
![PR con deploy sin ejecutar](docs/capturas/04-pr-deploy-skipped.png)

## 3. Prueba de despliegue (cambio de la profesora)
![Antes del cambio](docs/capturas/05-antes.png)
![Después del cambio](docs/capturas/06-despues.png)

## 4. El pipeline frena
Añado un `import os` sin usar: Ruff falla y el resto de etapas no se ejecuta.
![Ejecución en rojo, deploy sin ejecutar](docs/capturas/07-rojo.png)

Lo quito y vuelve a verde.
![Arreglo en verde](docs/capturas/08-arreglo-verde.png)
