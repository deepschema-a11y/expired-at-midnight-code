# Test-ServedCert.ps1
# Compares the certificate served on a port with an expected thumbprint.
param([string] $HostName, [int] $Port = 443, [string] $Expected)
$tcp = [System.Net.Sockets.TcpClient]::new($HostName, $Port)
$accept = [System.Net.Security.RemoteCertificateValidationCallback] { $true }
$ssl = [System.Net.Security.SslStream]::new($tcp.GetStream(), $false, $accept)
try {
  $ssl.AuthenticateAsClient($HostName)
  $served = [System.Security.Cryptography.X509Certificates.X509Certificate2]::new($ssl.RemoteCertificate)
  if ($served.Thumbprint -ne $Expected) { throw "Serving $($served.Thumbprint)" }
  "OK: $($served.NotAfter)"
} finally { $ssl.Dispose(); $tcp.Dispose() }
