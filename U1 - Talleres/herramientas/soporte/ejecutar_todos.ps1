param([switch]$Notebooks)
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$pythonTalleres = Join-Path $projectRoot '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $pythonTalleres)) {
    throw 'Falta el entorno .venv. Consulta README.md para instalar las dependencias.'
}
$env:PYTHONIOENCODING = 'utf-8'
Push-Location -LiteralPath $projectRoot
try {
    $talleres = @('01_Vision_por_Computadora', '02_Logica_Difusa', '03_Algoritmos_Evolutivos', '04_Procesamiento_de_Lenguaje_Natural', '05_Redes_Neuronales')
    foreach ($taller in $talleres) {
        Write-Host "Ejecutando $taller"
        $resultados = Join-Path $taller 'resultados'
        New-Item -ItemType Directory -Force -Path $resultados | Out-Null
        & $pythonTalleres (Join-Path $taller 'taller.py') 2>&1 | Tee-Object -FilePath (Join-Path $resultados 'ejecucion.log')
        if ($LASTEXITCODE -ne 0) { throw "Falló $taller" }
    }
    if ($Notebooks) {
        $cuadernos = $talleres | ForEach-Object { Join-Path $_ 'taller_resuelto.ipynb' }
        & $pythonTalleres 'herramientas\ejecutar_notebooks.py' @cuadernos
        if ($LASTEXITCODE -ne 0) { throw 'Falló la ejecución de cuadernos.' }
    }
    & $pythonTalleres 'herramientas\verificar_entrega.py'
    if ($LASTEXITCODE -ne 0) { throw 'Falló la verificación de la entrega.' }
} finally {
    Pop-Location
}
