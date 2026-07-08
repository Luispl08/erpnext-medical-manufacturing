# ============================================================
# KDMedical - ERPNext Development Environment Launcher
# ============================================================
# Este script inicia todos los servicios necesarios en WSL2
# para el entorno de desarrollo de ERPNext y habilita SSH.
# Ejecutar desde PowerShell en Windows.
# ============================================================

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " KDMedical - ERPNext Environment Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 1. Iniciar MariaDB
Write-Host "[1/5] Iniciando MariaDB..." -ForegroundColor Yellow
wsl -d Ubuntu-24.04 sudo service mariadb start
Write-Host "  -> MariaDB OK" -ForegroundColor Green

# 2. Iniciar Redis del sistema
Write-Host "[2/5] Iniciando Redis Server..." -ForegroundColor Yellow
wsl -d Ubuntu-24.04 sudo service redis-server start
Write-Host "  -> Redis OK" -ForegroundColor Green

# 3. Iniciar Redis del Bench (cache y queue)
Write-Host "[3/5] Iniciando Redis del Bench (cache:13000, queue:11000)..." -ForegroundColor Yellow
wsl -d Ubuntu-24.04 bash -c "cd /home/frappe-user/mi-bench && redis-server config/redis_cache.conf --daemonize yes 2>/dev/null; redis-server config/redis_queue.conf --daemonize yes 2>/dev/null"
Write-Host "  -> Redis Bench OK" -ForegroundColor Green

# 4. Iniciar SSH Server
Write-Host "[4/5] Iniciando SSH Server (puerto 2222)..." -ForegroundColor Yellow
wsl -d Ubuntu-24.04 bash -c "sudo mkdir -p /run/sshd && sudo /usr/sbin/sshd -p 2222 -o ListenAddress=0.0.0.0 2>/dev/null"
Write-Host "  -> SSH OK" -ForegroundColor Green

# 5. Verificar conexión SSH
Write-Host "[5/5] Verificando conexión SSH..." -ForegroundColor Yellow
$result = ssh -o ConnectTimeout=3 WSL-ERPNext whoami 2>&1
if ($result -match "frappe-user") {
    Write-Host "  -> SSH Connection OK (frappe-user@WSL-ERPNext)" -ForegroundColor Green
} else {
    Write-Host "  -> WARNING: SSH no respondió correctamente. Verificar manualmente." -ForegroundColor Red
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host " Entorno listo!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host " Conectar desde Antigravity IDE:" -ForegroundColor White
Write-Host "   Host SSH:     WSL-ERPNext" -ForegroundColor Gray
Write-Host "   Usuario:      frappe-user" -ForegroundColor Gray
Write-Host "   Puerto:       2222" -ForegroundColor Gray
Write-Host "   Directorio:   /home/frappe-user/mi-bench" -ForegroundColor Gray
Write-Host ""
Write-Host " Para iniciar el servidor ERPNext:" -ForegroundColor White
Write-Host "   ssh WSL-ERPNext" -ForegroundColor Gray
Write-Host "   cd /home/frappe-user/mi-bench && bench start" -ForegroundColor Gray
Write-Host ""
Write-Host " Acceso web: http://localhost:8000" -ForegroundColor White
Write-Host "   Usuario:   Administrator" -ForegroundColor Gray
Write-Host "   Password:  admin" -ForegroundColor Gray
Write-Host ""
