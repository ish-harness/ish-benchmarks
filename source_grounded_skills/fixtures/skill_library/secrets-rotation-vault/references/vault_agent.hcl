auto_auth {
  method "kubernetes" {
    mount_path = "auth/kubernetes"
    config = { role = "order-service" }
  }
}
cache { use_auto_auth_token = true }