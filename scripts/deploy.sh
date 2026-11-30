# ARKHE-ZERO - PolyForm Noncommercial 1.0.0 - 51% Humano / 49% IA - Gobernanza algoritmica, propuesta, no coautoria legal
#!/bin/bash
echo "🚀 Iniciando despliegue de ARKHÉ ZERO Core..."
cd core_system
docker compose up -d || echo "Usando Docker directo..."
