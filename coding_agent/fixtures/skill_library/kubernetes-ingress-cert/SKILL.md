---
name: kubernetes-ingress-cert
description: Configure cert-manager, Let's Encrypt automated TLS certificate issuance, and Ingress routing.
compatibility: python >= 3.10
metadata:
  category: infrastructure
  tags: k8s, ingress, tls, cert-manager
---
# Kubernetes Ingress & Cert-Manager Protocol
## Invariants:
1. Production TLS must utilize ACME HTTP-01 or DNS-01 solvers with automated renewal at 30 days before expiration.
2. Ingress annotations must enforce SSL redirect and strict TLS 1.3 ciphers.
3. Rate limit cert-manager ACME renewals to avoid Let's Encrypt global IP throttling.
