# Set-SiteCert.ps1
# Binds the newest valid certificate for a host name to an IIS site.
param(
  [Parameter(Mandatory)] [string] $HostName,
  [Parameter(Mandatory)] [string] $SiteName
)
Import-Module WebAdministration
$cert = Get-ChildItem Cert:\LocalMachine\My |
  Where-Object { $_.DnsNameList.Unicode -contains $HostName -and
                 $_.NotAfter -gt (Get-Date) -and $_.HasPrivateKey } |
  Sort-Object NotAfter -Descending | Select-Object -First 1
if (-not $cert) { throw "No usable certificate for $HostName" }

$binding = Get-WebBinding -Name $SiteName -Protocol https -HostHeader $HostName
if (-not $binding) { throw "No https binding for $HostName on $SiteName" }
$binding.AddSslCertificate($cert.Thumbprint, "My")
Write-Output "Bound $($cert.Thumbprint), expires $($cert.NotAfter)"
