<#
.SYNOPSIS
  LM3.1 — Collect a reproducible hardware profile for Twin IA / local LLM baseline (Windows).

.DESCRIPTION
  Prints CPU, memory, OS, and GPU information. When NVIDIA drivers are present, runs nvidia-smi.
  Save output for the model matrix and benchmark gate docs: e.g.
    pwsh -File .\Profile-TwinHostHardware.ps1 | Tee-Object -FilePath ..\docs\examples\hw-profile-sample.txt

.NOTES
  EvolveChat — deployment; no secrets; read-only queries.
#>

$ErrorActionPreference = "Continue"
Write-Host "=== EvolveChat — Host hardware profile (LM3.1) ===" -ForegroundColor Cyan
Write-Host "Timestamp (UTC): $([DateTime]::UtcNow.ToString('o'))"
Write-Host ""

Write-Host "--- OS ---" -ForegroundColor Yellow
Get-CimInstance Win32_OperatingSystem |
  Select-Object Caption, Version, OSArchitecture, @{N='TotalRAM_GB';E={[math]::Round($_.TotalVisibleMemorySize/1MB,2)}}, @{N='FreeRAM_GB';E={[math]::Round($_.FreePhysicalMemory/1MB,2)}} |
  Format-List

Write-Host "--- CPU ---" -ForegroundColor Yellow
Get-CimInstance Win32_Processor |
  Select-Object Name, Manufacturer, NumberOfCores, NumberOfLogicalProcessors, MaxClockSpeed |
  Format-List

Write-Host "--- Display adapters (Win32) ---" -ForegroundColor Yellow
Get-CimInstance Win32_VideoController |
  Select-Object Name, DriverVersion, @{N='AdapterRAM_MB';E={ if ($_.AdapterRAM -and $_.AdapterRAM -gt 0) { [math]::Round($_.AdapterRAM/1MB,0) } else { $null } }} |
  Format-Table -AutoSize

Write-Host "--- NVIDIA (nvidia-smi) ---" -ForegroundColor Yellow
if (Get-Command nvidia-smi -ErrorAction SilentlyContinue) {
  nvidia-smi --query-gpu=index,name,driver_version,memory.total,memory.free --format=csv
  Write-Host ""
  nvidia-smi -L
} else {
  Write-Host "nvidia-smi not found (no NVIDIA CLI or not on PATH). Skip GPU details or install drivers."
}

Write-Host ""
Write-Host "=== End profile ===" -ForegroundColor Cyan
