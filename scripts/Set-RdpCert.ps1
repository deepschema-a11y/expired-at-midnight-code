# Set-RdpCert.ps1
# Points the Remote Desktop listener at a certificate in the machine store.
param([Parameter(Mandatory)] [string] $Thumbprint)
$cert = Get-Item "Cert:\LocalMachine\My\$Thumbprint"
if (-not $cert.HasPrivateKey) { throw "No private key for $Thumbprint" }
$setting = Get-CimInstance -Namespace root\cimv2\TerminalServices `
  -ClassName Win32_TSGeneralSetting -Filter "TerminalName='RDP-Tcp'"
Set-CimInstance -InputObject $setting `
  -Property @{ SSLCertificateSHA1Hash = $cert.Thumbprint }
