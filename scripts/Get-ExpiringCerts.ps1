# Get-ExpiringCerts.ps1
# Lists machine certificates with private keys that expire within N days.
param([int] $Days = 30)
$limit = (Get-Date).AddDays($Days)
Get-ChildItem Cert:\LocalMachine\My |
  Where-Object { $_.HasPrivateKey -and $_.NotAfter -lt $limit } |
  Select-Object Thumbprint, Subject, NotAfter,
    @{n = 'Names'; e = { $_.DnsNameList.Unicode -join ' ' } } |
  Sort-Object NotAfter
